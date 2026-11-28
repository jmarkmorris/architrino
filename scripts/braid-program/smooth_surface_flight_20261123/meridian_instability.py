"""Real Floquet sign changes for the true periodic reflected-meridian histories."""
import argparse
import json
from pathlib import Path
from flint import acb_mat,ctx
from meridian_certificate import R,Z,tables,controls,top,lower
from meridian_nonlinear import nonlinear

def sign(a):
    if a>0:return 1
    if a<0:return -1
    raise ValueError('indeterminate real determinant')
def kinetic(k,w,lam):
    D=-R(1)/(k*k) if k else R(1)
    return (Z(lam,w*k)**2)*D/(w*w)
def endpoint(rec,z,data,K,Q,lam,upper,section,chi,rad):
    w=R(rec['w']);m=rec['m'];P,_,edges,real,gap,alias,omit,_=data
    # The analytical strip bound in the position proof dominates the spatial
    # operator coefficients. The exponential and lambda W add a factor below 10.
    assert upper<R('.15') and (upper*(2*real[0]+1)).exp()*2<10
    alias*=10;omit*=100;pad=Z(R(0,alias.abs_upper()),R(0,alias.abs_upper()))
    n=2*K+1;dim=2*n;extra=min(100,Q//2-K-1);Mat=acb_mat(dim,dim);Tail=acb_mat(4*extra,dim);rest=R(0)
    signs=[chi**j*section**s for j in range(m//2+1) for s in range(2) if j or s]
    for i in range(2):
        for h in range(2):
            local=[sum(e[1][j][0][i][h] for e in edges) for j in range(Q)]
            packed=[]
            for e,sg in zip(edges,signs):
                expo=[sg*(-lam*r[5]).exp() for r in e[1]]
                packed.append((e[0],[(r[1][i][h]-lam*r[2][i][h])*v for r,v in zip(e[1],expo)],[r[2][i][h]*v for r,v in zip(e[1],expo)]))
            for k in range(-K,K+1):
                fac=R(1) if k==0 else -R(1)/(k*k);iwk=Z(0,w*k);col=h*n+k+K
                v=[-u*p**k for u,p in zip(local,P)]
                for E,H,W in packed:
                    v=[b+p**k*(u-iwk*y) for b,p,u,y in zip(v,E,H,W)]
                D=[a/Q for a in Z.dft([a*fac/w**2 for a in v])]
                for j in range(-K,K+1):
                    Mat[i*n+j+K,col]=D[j%Q]+pad+(kinetic(k,w,lam) if i==h and j==k else 0)
                for j in list(range(-K-extra,-K))+list(range(K+1,K+extra+1)):
                    ix=j+K+extra if j<0 else extra+j-K-1
                    Tail[2*i*extra+ix,col]=D[j%Q]+pad
                rest+=omit+sum((abs(D[j]).abs_upper()+alias)**2 for j in range(K+extra+1,Q-K-extra) if j!=Q//2)
    det=Mat.det();assert det.imag.contains(0);sg=sign(det.real)
    B=Mat.inv();fn=lambda A:sum(abs(A[i,j]).abs_upper()**2 for i in range(A.nrows()) for j in range(A.ncols())).sqrt()
    b=fn(B);leak=fn(Tail*B)+rest.sqrt()*b
    q=w*real[1];D=1/(1-q);Hr=4*D+5*q*D**2+(q*q+R('.39')*w*w*real[2])*D**3
    Wr=R('.39')*D**2;k=K+1;comp=((1+q)/(1-q)).sqrt()
    t=2*upper/(w*k)+upper**2/(w*k)**2+(2*m-1)*(Hr*(1+comp)/(w*k)**2+Wr*comp*(1/(w*k)+upper/(w*k)**2))
    den=1-t*(1+leak);assert den>0,(top(leak),top(t))
    inv=b+(1+b*t)*(1+leak)/den
    # Bound the uniform change from represented to actual history across the entire interval.
    def c(k):return R(z[k])*(1+R('1e-12'))
    da=c('d_delay');ds=c('d_phase');C=c('composition');H=c('H0');W=c('W0')
    dH=c('dH_lipschitz');dW=c('dW_lipschitz');ww=w+R(rad)
    dF=4*dH+H*(2*ds+2*upper*da)+2*(ww+upper)*dW+W*(2+ww*C*ds+2*upper*ds+2*(ww+upper)*upper*da)
    delta=R(rad)*(2*upper+2*upper**2+(2*m-1)*(dF+2*(4*H+2*(ww+upper)*W)))
    assert t+delta<1 and inv*delta<1,(top(delta),top(inv),top(t))
    return dict(rate=top(lam),finite_sign=sg,finite_inverse=top(b),high_leak_after_inverse=top(leak),high_operator=top(t),inverse=top(inv),exact_state_operator_change=top(delta),transfer=top(inv*delta))
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['control','certificate']);p.add_argument('--wave',type=Path);p.add_argument('--cert',type=Path);p.add_argument('--radius');p.add_argument('--lo');p.add_argument('--hi');p.add_argument('--sheet',type=int,default=1);p.add_argument('--plane',type=int,default=1);p.add_argument('--out',type=Path);p.add_argument('--K',type=int);p.add_argument('--Q',type=int);a=p.parse_args()
    controls();assert kinetic(0,R(2),R(1)).contains(R('.25')) and kinetic(1,R(2),R(1)).contains(Z(R('.75'),-1))
    print('Complex kinetic symbol controls passed.',flush=True)
    if a.mode=='certificate':
        rec=json.loads(a.wave.read_text(),parse_float=str);c0=json.loads(a.cert.read_text());z=nonlinear(c0,a.radius);K=a.K or c0['K'];Q=a.Q or c0['Q'];ctx.prec=c0.get('precision_bits',128)
        data=tables(rec,K,Q,R(c0['strip']));hi=R(a.hi);bounds=[endpoint(rec,z,data,K,Q,R(lam),hi,a.sheet,a.plane,a.radius) for lam in [a.lo,a.hi]]
        assert bounds[0]['finite_sign']*bounds[1]['finite_sign']==-1,bounds
        out=dict(K=K,Q=Q,sheet=a.sheet,plane=a.plane,bracket=[a.lo,a.hi],bounds=bounds)
        print(json.dumps(out),flush=True)
        if a.out:a.out.write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
