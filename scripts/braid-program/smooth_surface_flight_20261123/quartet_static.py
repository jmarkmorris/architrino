"""Closed-form stationary-quartet classification checks and delayed characteristic counts."""
import argparse
import json
import numpy as np
import sympy as sp
from scipy.optimize import root
from mirror_full_spectrum import iv,winding,rectangle,controls as winding_controls
from search import OUT

def dot(x,y):return sum(a*b for a,b in zip(x,y))
def minus(x,y):return tuple(a-b for a,b in zip(x,y))
def scale(k,x):return tuple(k*a for a in x)
def det(M):
    if len(M)==1:return M[0][0]
    if len(M)==2:return M[0][0]*M[1][1]-M[0][1]*M[1][0]
    return sum(M[0][a]*(M[1][(a+1)%3]*M[2][(a+2)%3]-M[1][(a+2)%3]*M[2][(a+1)%3]) for a in range(3))
def projection(B,row):
    return sum(dot(b,r) for b,r in zip(B,row))/sum(dot(b,b) for b in B)
def spectrum(pop=3):
    one=iv.mpf(1);zero=iv.mpf(0);sqrt3=iv.sqrt(3);u=3**(2*one/3);s=iv.sqrt((u-1)/(3-u));L=s*sqrt3
    e=[(one,zero,zero),(-one/2,sqrt3/2,zero),(-one/2,-sqrt3/2,zero)]
    t=[(-v[1],v[0],zero) for v in e];z=(zero,zero,one);o=(zero,zero,zero)
    X=[scale(s,v) for v in e]+[o];sg=[1,1,1,-1]
    sets={'radial':([e+[o]],None,1),'azimuthal':([t+[o]],[1],1),
          'vertical axisymmetric':([[z]*3+[o],[o]*3+[z]],[1,1],1),
          'vertical dipole':([[scale(v[0],z) for v in e]+[o]],[1],2),
          'planar dipole':([[scale(v[0],v) for v in e]+[o],[scale(v[1],tt) for v,tt in zip(e,t)]+[o],[o]*3+[(one,zero,zero)]],[1,-1,1],2)}
    if pop==4:
        scale2=8*one/3;u=4**(2*one/3);s=iv.sqrt((u-1)/(scale2-u));L=s*iv.sqrt(scale2)
        e=[tuple(v/sqrt3 for v in row) for row in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
        X=[scale(s,v) for v in e]+[o];sg=[1]*4+[-1];east=(one,zero,zero)
        sets={'radial':([e+[o]],None,1),
              'rotation':([[(zero,-v[2],v[1]) for v in e]+[o]],[1],3),
              'diagonal strain':([[(v[0],-v[1],zero) for v in e]+[o]],None,2),
              'translation and shear':([[east]*4+[o],[o]*4+[east],[(zero,v[2],v[1]) for v in e]+[o]],[1,1,0],3)}
    eq=[[zero]*3 for _ in X];rows=[]
    for i,x in enumerate(X):
        for j,y in enumerate(X):
            if i==j:continue
            d=s if i==pop or j==pop else L
            chord=minus(x,y);g=sg[i]*sg[j]/(1+d*d)**(3*one/2)
            for k in range(3):eq[i][k]+=g*chord[k]
            def mat(A,d=d,g=g,r=chord):
                return [g*(ac-3*v*dot(r,A)/(1+d*d)) for ac,v in zip(A,r)],[g*v*dot(r,A)/d for v in r]
            rows.append((i,j,int(i!=pop and j!=pop),mat))
    assert all(0 in val for x in eq for val in x)
    out={}
    for name,(basis,v0,mult) in sets.items():
        n=len(basis);mats=[[[iv.mpf(0) for _ in range(n)] for _ in range(n)] for _ in range(5)]
        loc,Hs,Hl,Ws,Wl=mats
        for b,B in enumerate(basis):
            vecs=[[[iv.mpf(0) for _ in range(3)] for _ in X] for _ in range(5)]
            for i,j,di,mat in rows:
                h,_=mat(B[i]);p,w=mat(B[j])
                for k in range(3):
                    vecs[0][i][k]+=h[k];vecs[1+di][i][k]+=p[k];vecs[3+di][i][k]+=w[k]
            for a,A in enumerate(basis):
                for ix in range(5):mats[ix][a][b]=projection(A,vecs[ix])
        # Put one symmetry vector in the first column by a real basis change.
        if v0:
            for a in range(n):
                assert 0 in sum((-loc[a][b]+Hs[a][b]+Hl[a][b])*v0[b] for b in range(n))
        def make(mats,v0,n):
            loc,Hs,Hl,Ws,Wl=mats
            def f(z):
                E=[iv.exp(-s*z),iv.exp(-L*z)]
                if v0:
                    if float(abs(z).b)<.6:
                        quo=[-d*iv.exp(-d*z*iv.mpf([0,1])) for d in [s,L]]
                    else:quo=[(a-1)/z for a in E]
                M=[]
                for a in range(n):
                    row=[]
                    for b in range(n):
                        if v0 and b==0:
                            v=z*v0[a]+sum(v0[j]*(Hs[a][j]*quo[0]+Hl[a][j]*quo[1]-Ws[a][j]*E[0]-Wl[a][j]*E[1]) for j in range(n))
                        else:v=(z*z if a==b else 0)-loc[a][b]+E[0]*(Hs[a][b]-z*Ws[a][b])+E[1]*(Hl[a][b]-z*Wl[a][b])
                        row.append(v)
                    M.append(row)
                return det(M)
            return f
        out[name]=(make(mats,v0,n),bool(v0),mult)
    return out
def polynomial():
    x=sp.symbols('x');l=x**5+2*x**4+2*x**3+2*x**2+3*x+3;m=x**7+x**6+x**5+5*x**4+5*x**3+2*x**2+3*x+3
    coeff=[3,12,20,30,57,80,84,111,161,180,171,162,135,81,27]
    h=sp.Poly.from_list(coeff,x).as_expr()
    assert sp.expand(m**3-(x**3+2)**2*l**3+(x+1)*(x**3+3)*(x*x-x+1)*h)==0
def controls():
    winding_controls();A=iv.mpf(2);assert 0 in det([[A,A,A],[A+1,A,A],[A,A+1,A]])-2
    f=lambda t:t/(1+t*t)**(3*iv.mpf(1)/2)
    assert f(2)<2*f(1)
    print('Known matrix determinant and strictly subadditive control passed.',flush=True)
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['control','certify']);p.add_argument('--pop',type=int,choices=[3,4],default=3);a=p.parse_args();controls()
    if a.mode=='control':return
    polynomial();out={}
    known={'radial':.1190892+.461011j,'vertical axisymmetric':.1403633+.9326669j}
    if a.pop==4:known={'radial':.04437692+.04324299j}
    for name,(f,zero,mult) in spectrum(a.pop).items():
        full=winding(f,rectangle(0,6,6))
        atzero=f(iv.mpc(0));assert not (0 in atzero.real and 0 in atzero.imag)
        rec=dict(full=full,symmetry_zero=int(zero),copies=mult)
        if name in known:
            z=known[name];wd=2e-6;box=[v+1j*z.imag for v in rectangle(z.real-wd,z.real+wd,wd)];c=winding(f,box);assert c['count']==1
            rec.update(positive_imaginary_center=[z.real,z.imag],radius=wd,local=c)
        out[name]=rec;print(name,json.dumps(rec),flush=True)
    (OUT/('quartet-static-spectrum.json' if a.pop==3 else 'tetrahedron-static-spectrum.json')).write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
