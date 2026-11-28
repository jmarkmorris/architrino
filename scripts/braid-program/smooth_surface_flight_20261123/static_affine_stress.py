"""Exact algebraic exclusions in affine-codimension-one signed equilibria."""
import argparse
import json
import sympy as s
from search import OUT

def group_resultant(m,l,k):
    t,u=s.symbols('t u');S=m*t**3+l;P=m*t+l-k*u
    D=t*t*(t*t+t+1);E=(t+1)*S+k*(t**4+t**3+t*t+t+1)
    eq=k*D*((t+1)*(u+P)+u*u)-(P*(t+1)-t)*u*u*E
    R=s.Poly(s.resultant(k*u**3-S,eq,u),t,domain=s.ZZ);n0=0
    while R.eval(0)==0:R=R.exquo(s.Poly(t,t));n0+=1
    co=R.all_coeffs();assert all(x>0 for x in co) or all(x<0 for x in co)
    return dict(group_sizes=[m,l,k],order_at_zero=n0,degree=R.degree(),coefficient_sign=int(s.sign(co[0])),coefficients=[int(v) for v in co])
def controls():
    x,y=s.symbols('x y')
    assert s.expand(s.resultant(y*y-x,y-2,y)-(4-x))==0
    q,A,B,C,P=s.symbols('q A B C P')
    pol=lambda a:q*(a-a**5)+C*a*a-P
    # Eliminate C directly between the two same-sign equations.
    resultant=s.factor(s.resultant(pol(A),pol(B),C))
    assert s.factor(resultant+(A-B)*((A+B)*P-q*A*B*(1+A*B*(A*A+A*B+B*B))))==0
    print(json.dumps(dict(controls='pass',known_resultant='4-x',unequal_pair_identity='exact symbolic equality')),flush=True)
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['control','certify']);a=p.parse_args();controls()
    if a.mode=='certify':
        ans=[group_resultant(*v) for v in [(1,2,1),(1,3,1),(2,2,1),(1,2,2)]]
        (OUT/'affine-stress-resultants.json').write_text(json.dumps(ans,indent=2)+'\n')
        print(json.dumps([{k:v for k,v in r.items() if k!='coefficients'} for r in ans]),flush=True)
if __name__=='__main__':main()
