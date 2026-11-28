"""Bound the asymptotic energy and exclude a circular limit of the separated capture."""
import argparse
import json
from pathlib import Path
import runpy

base = runpy.run_path(str(Path(__file__).with_name('smooth-reflection-capture-future.py')))
A, W, S, L = (base[k] for k in ('A', 'W', 'S', 'L'))
g, f = base['g'], base['f']
CUT = A('-.11')
FLOOR = A('-.164')
AGE_CAP = A(33)
WEIGHT_CAP = A('.93')


def sheets(D, m, w):
    h = (1 - (w*w - 1)*m*m).sqrt()
    ds = D*(1 + m*m)/(w+h)
    dl = D*(w+h)/(w*w - 1)
    ns = (w*m*m-h)/(1+m*m)
    nl = (1+w*h)/(w+h)
    return ds, dl, ns, nl, h


def meridional(D, m, w):
    ds, dl, ns, nl, h = sheets(D, m, w)
    r = D*m
    # |J|=D*h/d for each affine source arrival.
    Ks, Kl = f(ds)*ds/(D*h), f(dl)*dl/(D*h)
    potential = g(dl)-g(ds)+L*L/(2*r*r)
    d_lag = -(Ks*ns+Kl*nl)
    d_r = r*(Ks/ds+Kl/dl)-L*L/r**3
    return potential, d_lag, d_r


def cells(accept):
    dlo,dhi,mlo,mhi = A('1.5'),A(16),A('.045'),A('.92')
    pending = [(dlo,dhi,mlo,mhi,0)]
    count = 0
    while pending:
        a,b,c,d,k = pending.pop()
        D, m = a.union(b), c.union(d)
        if accept(D,m):
            count += 1
        elif k >= 32:
            raise ArithmeticError(('unresolved rectangle',D,m))
        elif (b-a)/(dhi-dlo) > (d-c)/(mhi-mlo):
            mid=(a+b)/2
            pending.extend([(a,mid,c,d,k+1),(mid,b,c,d,k+1)])
        else:
            mid=(c+d)/2
            pending.extend([(a,b,c,mid,k+1),(a,b,mid,d,k+1)])
    return count


def weight(d):
    turn = A(2).sqrt()
    if d>turn:
        d=d.lower()
    elif d<turn:
        d=d.upper()
    else:
        d=turn
    return d*f(d)


def loss_check(H, D, m):
    speed_hi = base['speed_cap'](H-S*D.upper()/(W-1))
    w = W.union(speed_hi)
    if not (1-(w*w-1)*m*m)>0:
        return False
    ds, dl, ns, nl, h = sheets(D,m,w)
    # The long age decreases with the mean speed (n_l>0, J_l<0).
    dl_max = sheets(D,m,W)[1]
    if g(dl_max)-g(ds)+L*L/(2*(D*m)**2) > CUT:
        return True
    if not (dl_max < AGE_CAP):
        return False
    # The emission velocity exceeds its own ray's mean. Lower-bound both
    # denominators for the only terms capable of negative work (n_x>0).
    jlong = D*h/dl
    nshort = max(A(0), ns.upper())
    jshort = 1-speed_hi*nshort
    if not jshort>0:
        return False
    weights = weight(dl)*nl/jlong+weight(ds)*nshort/jshort
    return weights < WEIGHT_CAP


def no_ring(D,m):
    energy, axial, radial = meridional(D,m,W)
    return energy<FLOOR or energy>CUT or not axial.contains(0) or not radial.contains(0)


def control():
    # Independently differentiate the actual affine retarded potential at w=2.
    # This tests both acceleration components and the angular-momentum potential.
    D,r,w,h = A(4),A(1),A(2),A('1e-7')
    def potential(x,y):
        a=w*w-1
        root=(x*x-a*y*y).sqrt()
        return g((w*x+root)/a)-g((x*x+y*y)/(w*x+root))+L**2/(2*y*y)
    e,dx,dy=meridional(D,r/D,w)
    assert (e-potential(D,r)).contains(0)
    assert abs(dx-(potential(D+h,r)-potential(D-h,r))/(2*h))<A('1e-12')
    assert abs(dy-(potential(D,r+h)-potential(D,r-h))/(2*h))<A('1e-12')
    assert cells(lambda D,m: True)==1
    assert cells(lambda D,m: ((D.upper()-D.lower())<8 or (m.upper()-m.lower())<A('.5')))==2
    print('Independent axial and lateral finite derivatives, centrifugal row, and box controls passed.')


def prove(prefix):
    data = prefix['records']['128']
    H,_,D,p,r,b = map(base['interval'],data['state'][:6])
    ds,dl = map(base['interval'],data['ages_B'])
    E = (p*p+b*b+(L/r)**2)/2+g(dl)-g(ds)
    Ecmp = E+base['phi'](H+D,r)-base['phi'](H,A(0))-base['accelB'](H)*D
    # All bounds on the actual capture from the complete outgoing sector.
    base['proof'](prefix,128,CUT)
    loss_cells = cells(lambda D,m: loss_check(H.lower(),D,m))
    early_H = H-S*AGE_CAP
    base['static_check'](early_H.lower(),A(0),A(0))
    B_loss = WEIGHT_CAP*(base['speed_cap'](early_H)-W)
    # The integral of a(H)-a(H+Dmax) over H is at most Dmax*a(H_T).
    # The second axial term from the changing acceleration of B costs the same.
    rmax=A(16)*A('.92')
    z=A(0).union(1/H)
    lateral = abs(base['lateral_derivative'](z,A(0).union((rmax/H)**2))).upper()
    tide = 32*abs(base['accelB'](H))+lateral*rmax*rmax/(3*H**3)
    lower = Ecmp-B_loss-tide
    assert lower>FLOOR, (lower,Ecmp,B_loss,tide,lateral)
    ring_cells=cells(no_ring)
    return dict(T=128,compensated_energy=str(Ecmp),B_loss=str(B_loss),
                tide_loss=str(tide),lower_bound=str(lower),floor=str(FLOOR),
                upper_bound=str(CUT),work_cells=loss_cells,ring_cells=ring_cells)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--controls',action='store_true')
    parser.add_argument('--prefix',type=Path)
    parser.add_argument('--out',type=Path)
    args=parser.parse_args()
    if args.controls:
        control()
    else:
        result=prove(json.loads(args.prefix.read_text()))
        args.out.write_text(json.dumps(result,indent=2)+'\n')
        print(result)
