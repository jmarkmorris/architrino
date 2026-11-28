"""Computer-assisted asymptotic incoming direction of a separated reflection capture."""
import argparse
from fractions import Fraction
import importlib.util
import json
from pathlib import Path
from flint import arb as A,ctx

path=Path(__file__).with_name('smooth-reflection-ancient-tail.py')
spec=importlib.util.spec_from_file_location('ancient',path)
old=importlib.util.module_from_spec(spec);spec.loader.exec_module(old)
ctx.prec=160


def exact(token):
    x=Fraction(token)
    return A(x.numerator)/x.denominator


def interval(pair):
    return A(str(pair[0])).union(A(str(pair[1])))+A(0,A('1e-10'))


def ratio_cap(m,M,beta):
    # At d*=M D/(M²−1), 0≤x=(vbar d*−D)≤D/(M²−1).
    # Thus r²+x²<d*² throughout the larger open cone below. The older
    # root has x>0 and D/d≤M. The younger always has D/d≤M+1.
    assert m*M>M*M-1 and (M*M-1)*beta*beta<1
    j=(1-(M*M-1)*beta*beta).sqrt()-(M-m)/(m-1)
    assert j>0
    return j


def run(data,R):
    prm=data.get('launch',dict(U='11/5',H='15/4',L='9/8'))
    U,H0,L=[exact(prm[k]) for k in ('U','H','L')]
    H,h,D,p,r,b,*_=map(interval,data['records'][str(-R)]['state'])
    g=lambda d:1/(1+d*d).sqrt()
    s=(2*(g(H0/(U+1))-g(H0/(U-1)))).sqrt()
    M=(U+s).upper()
    m=(U-h).lower()
    v=U-h-p;vperp=(b*b+L*L/(r*r)).sqrt()
    assert H>H0 and h<0 and m>U
    # First establish a strict pair of uniform bounds by continuation.
    c=A('.9')*(v-M).lower()
    ca=c+m-U
    for fraction in ('1.12','1.18','1.35','1.6','2','2.5','3','3.4'):
        B=max(A(fraction)*vperp.upper(),A('1.03')*c*r.upper()/D.lower())
        beta=B/c
        betA=max(r.upper()/(H+D).lower(),B/ca)
        if not ((M*M-1)*beta*beta<1 and (U*U-1)*betA*betA<1):continue
        deltaB=(2*M+1)/(ratio_cap(m,M,beta)*D*c)
        deltaA=(2*U+1)/(ratio_cap(U,U,betA)*(H+D)*ca)
        total=deltaB+deltaA
        if v-M-total>c and vperp+total<B:break
    else:raise ArithmeticError('The remote entrance has insufficient direction margin')
    def radial(D,c,m,M,bet):
        return ((M+1)**2+M*M)/ratio_cap(m,M,bet)*old.weighted_integral(r,B,D,c)
    dt=radial(D,c,m,M,beta)+radial(H+D,ca,U,U,betA)
    lo=(vperp-dt)/(v+total);hi=(vperp+dt)/(v-total)
    assert lo>0 and v-M-total>0
    return dict(time=-R,launch=prm,impulse=str(total.upper()),transverse_impulse=str(dt.upper()),incoming_excess=str((v-M-total).lower()),
                metric_deg=[float((lo.atan()*180/A.pi()).lower())-1.e-10,float((hi.atan()*180/A.pi()).upper())+1.e-10],
                B_ratio=str(beta.upper()),A_ratio=str(betA.upper()),transverse_speed=[str((vperp-dt).lower()),str((vperp+dt).upper())])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--input',type=Path);p.add_argument('--entry',type=int,default=8192);p.add_argument('--out',type=Path);a=p.parse_args()
    if a.controls:
        old.controls()
        # Independent two-positive-x affine example just inside the Mach cone.
        m=A(2);beta=A(11)/20
        disc=(1-3*beta*beta).sqrt()
        ages=[(2-disc)/3,(2+disc)/3]
        assert beta>1/m and all(2*d-1>0 for d in ages)
        assert ratio_cap(m,m,beta).overlaps(disc)
        assert sum(1/(d*disc) for d in ages)<5/ratio_cap(m,m,beta)
        # This exact affine example checks the distant direction formula:
        z=A(1)/A(3).sqrt();assert (z.atan()*180/A.pi()).overlaps(A(30))
        print('Known direction 30 degrees recovered.')
    else:
        ans=run(json.loads(a.input.read_text()),a.entry)
        with a.out.open('x') as f:json.dump(ans,f,indent=2)
        print(json.dumps(ans))
