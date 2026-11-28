"""Past scattering bootstrap from an outward-enclosed entry for all four received rays."""
import argparse
import json
from pathlib import Path
from flint import arb as A,ctx
ctx.prec=160
U=A(11)/5
L=A(9)/8


def cap(m,M,beta):
    # Bound |d-v_em x|/D using the time-averaged axial source speed.
    c=(1-(M*M-1)*beta*beta).sqrt()-(M-m)/(m-1)
    assert c>0 and beta<1/M
    # x is negative for the younger root and positive for the older one.
    return (2*M+1)/c


def weighted_integral(r,b,D,c):
    return (r/D+b/c)/(2*c*D)


def radial_impulse(r,b,D,c,m,M):
    beta=b/c
    assert r/D<beta
    jac=(1-(M*M-1)*beta*beta).sqrt()-(M-m)/(m-1)
    assert jac>0
    return ((M+1)**2+M*M)/jac*weighted_integral(r,b,D,c)


def controls():
    m=A(3);r=A(1);D=A(4);A2=m*m-1;disc=(D*D-A2*r*r).sqrt()
    ages=[(m*D-disc)/A2,(m*D+disc)/A2]
    known=sum(1/(d*disc) for d in ages)
    assert known.overlaps(2*m*D/(disc*(D*D+r*r)))
    assert cap(m,m,r/D)/D**2>known
    assert weighted_integral(A(2),A(3),A(5),A(2)).overlaps(A(19)/200)
    print('The analytical two-ray affine magnitude, its strict cap and exact radial integral passed.')


def run(data):
    entry=data['records']['-65536']
    def ball(z):
        lo,hi=map(lambda x:A(str(x)),z)
        return lo.union(hi)+A(0,A('1e-8'))
    H,h,D,p,r,b,*_=map(ball,entry['state'])
    actual_trans=(b*b+L*L/(r*r)).sqrt()
    m,M=A('3.02'),A('3.031')
    # Leading-pair invariant fixes both remote speeds, and B slows in forward time.
    f=lambda d:1/(1+d*d).sqrt()
    h0=A(15)/4
    s=(2*(f(h0/(U+1))-f(h0/(U-1)))).sqrt()
    assert U+s<M and U-h>m and H>50000 and D>8000 and r<600
    assert U-h-p-M>A('.115') and actual_trans<A('.0085')
    g=A('.1');bmax=A('.022');beta=bmax/g
    boundB=cap(m,M,beta)/(D*g)
    boundA=cap(U,U,beta)/((D+H)*(g+m-U))
    total=boundB+boundA
    assert U-h-p-M-total>g and actual_trans+total<bmax
    # The first bootstrap proved the axial speed gap independently of the
    # transverse refinement. Use it to narrow the angular cap.
    c=A('.107');bnew=A('.010')
    assert U-h-p-M-total>c
    transverse_B=radial_impulse(r,bnew,D,c,m,M)
    transverse_A=radial_impulse(r,bnew,D+H,c+m-U,U,U)
    dt=transverse_A+transverse_B
    lower=actual_trans-dt;upper=actual_trans+dt
    assert lower>0 and upper<bnew
    lo_angle=(lower/(U-h-p+total)).atan()*180/A.pi()
    hi_angle=(upper/(U-h-p-total)).atan()*180/A.pi()
    return dict(time=-65536,H=str(H),D=str(D),rho=str(r),axial_speed=str(U-h-p),transverse_speed=str(actual_trans),
                B_speed_limit=str(U+s),B_impulse_upper=str(boundB.upper()),A_impulse_upper=str(boundA.upper()),
                total_impulse_upper=str(total.upper()),asymptotic_relative_speed_lower=str((U-h-p-M-total).lower()),
                transverse_impulse_upper=str(dt.upper()),asymptotic_transverse_speed_lower=str(lower.lower()),
                asymptotic_transverse_speed_upper=str(upper.upper()),incoming_axis_angle_deg=[str(lo_angle.lower()),str(hi_angle.upper())])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--input',type=Path);p.add_argument('--out',type=Path);a=p.parse_args()
    if a.controls:controls()
    else:
        rec=run(json.loads(a.input.read_text()))
        with a.out.open('x') as f:json.dump(rec,f,indent=2)
        print(json.dumps(rec))
