"""Validated right-half-plane root count for the stationary triple's midpoint-moving sectors."""
import argparse
import json

import mpmath as mp

from search import OUT

iv=mp.iv
iv.dps=45


def polynomial(coefficients,z):
    result=iv.mpc(0)
    for coefficient in reversed(coefficients):
        result=result*z+coefficient
    return result


def midpoint_moving_sector(direction):
    r=iv.sqrt((2**(iv.mpf(2)/3)-1)/(4-2**(iv.mpf(2)/3)))
    L=2*r
    weights=[(1+d*d)**(-iv.mpf(3)/2) for d in [r,L]]
    if direction=='axial':
        h1,h2=[w*(1-3*d*d/(1+d*d)) for w,d in zip(weights,[r,L])]
        b1,b2=[w*d for w,d in zip(weights,[r,L])]
    else:
        h1,h2=weights
        b1=b2=iv.mpf(0)
    A=h1-h2;U=2*h1
    P=[A*U,0,A+U,0,1]
    Q=[h2*U-2*h1*h1, -b2*U+4*h1*b1, h2-2*b1*b1,-b2]
    # (P+Q)/z after exact cancellation of the translational constant.
    S=[Q[1],P[2]+Q[2],Q[3],1]
    def evaluate(z):
        if float(abs(z).b)<.6:
            # (exp(-L z)-1)/z = -L times the integral from s=0 to 1
            # of exp(-L z s); its real and imaginary integrals lie in the
            # respective component intervals of this continuous integrand.
            quotient=-L*iv.exp(-L*z*iv.mpf([0,1]))
            return polynomial(S,z)+quotient*polynomial(Q,z)
        return (polynomial(P,z)+iv.exp(-L*z)*polynomial(Q,z))/z
    return evaluate


def cover(fn,a,b,depth=0):
    real=iv.mpf([min(a.real,b.real),max(a.real,b.real)])
    imag=iv.mpf([min(a.imag,b.imag),max(a.imag,b.imag)])
    if depth==0 and real.a<=0<=real.b and imag.a<=0<=imag.b and float(abs(iv.mpc(real,imag)).b)>=.6:
        # A large segment through the removable origin is split before division.
        value=None
    else:
        value=fn(iv.mpc(real,imag))
    if value is not None:
        # Each label is an open half-plane containing the full image of the edge.
        for label,coordinate in enumerate([value.real,value.imag,-value.real,-value.imag]):
            if coordinate.a>0:
                return [label]
    if depth>=32:
        raise ValueError(['uncertified boundary segment',a,b])
    mid=(a+b)/2
    return cover(fn,a,mid,depth+1)+cover(fn,mid,b,depth+1)


def winding(fn,vertices):
    labels=[]
    for a,b in zip(vertices,vertices[1:]+vertices[:1]):
        labels+=cover(fn,a,b)
    signed=0
    for a,b in zip(labels,labels[1:]+labels[:1]):
        jump=(b-a)%4
        if jump==2:
            raise ValueError('Successive enclosing half-planes cannot be disjoint.')
        signed+=-1 if jump==3 else jump
    assert signed%4==0
    return dict(count=signed//4,certified_segments=len(labels))


def rectangle(left,right,height):
    return [complex(left,-height),complex(right,-height),complex(right,height),complex(left,height)]


def controls():
    box=rectangle(0,6,6)
    plus=winding(lambda z:(z-1)*(z-2-1j)*(z-2+1j)*(z+2),box)
    minus=winding(lambda z:(z+1)**2,box)
    reversed_count=winding(lambda z:z-3,list(reversed(box)))
    assert plus['count']==3 and minus['count']==0 and reversed_count['count']==-1
    print(json.dumps(dict(controls='pass',three_roots=plus,zero_roots=minus,clockwise_root=reversed_count)),flush=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['controls','certify'])
    args=p.parse_args()
    controls()
    if args.mode=='controls':return
    result={}
    for axis,root in [('axial',.2425568944+.7610676961j),
                      ('transverse',.2125122675+1.3326514062j)]:
        f=midpoint_moving_sector(axis)
        full=winding(f,rectangle(0,10,10))
        near=rectangle(root.real-1e-6,root.real+1e-6,1e-6)
        local=winding(f,[v+root.imag*1j for v in near])
        zero=f(iv.mpc(0))
        assert local['count']==1 and zero.real.a>0 and 0 in zero.imag
        result[axis]=dict(full=full,positive_imaginary_box=local,
                          centre=[root.real,root.imag],half_width=1e-6,removed_zero_derivative=str(zero.real))
    (OUT/'mirror-full-spectrum.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result),flush=True)


if __name__=='__main__':
    main()
