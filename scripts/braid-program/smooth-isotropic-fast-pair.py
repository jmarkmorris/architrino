"""Exact fraction of an equal-speed isotropic launch ensemble entering the one-way bound sector."""
import argparse
import json
from pathlib import Path
from flint import arb as A,ctx
import numpy as np
from scipy.integrate import quad, solve_ivp

U=3
B=U*U-1
gaps=[.0625,.125,.25,.5,1.,2.,4.,8.,16.,32.,64.]

def exact(R):
    R=A(R)
    def primitive(d):
        return -R*R*(1+d*d).sqrt()/d-B*d.asinh()
    return (primitive(R/(U-1))-primitive(R/(U+1)))/(4*U**3*R)


def peak():
    def derivative_sign(r):
        lo,hi=A(U-1),A(U+1)
        delta=1/(r*r+lo*lo).sqrt()-1/(r*r+hi*hi).sqrt()
        return B*((r/lo).asinh()-(r/hi).asinh())-r*(r*r+B)*delta
    left,right=A(3),A(5)
    assert derivative_sign(left)>0 and derivative_sign(right)<0
    for _ in range(120):
        mid=(left+right)/2
        if derivative_sign(mid)>0:left=mid
        elif derivative_sign(mid)<0:right=mid
        else:break
    return left.union(right)

def potential(R,mu):
    h=np.sqrt(np.maximum(U**2*mu**2-B,0.))
    dl=R*(U*mu+h)/B; ds=R/(U*mu+h)
    return 1/np.hypot(1,dl)-1/np.hypot(1,ds)

def controls():
    ctx.prec=192
    assert np.isclose(potential(4,1.),1/np.sqrt(5)-1/np.sqrt(2))
    for r in (.0625,1.,4.,32.):
        direct=quad(lambda mu:-potential(r,mu),np.sqrt(B)/U,1,epsabs=2e-15)[0]/(2*U**2)
        assert abs(float(exact(r))-direct)<2e-14
    c=float(exact(.0001))/1e-8
    assert abs(c-1/(3*U**3*B**2))<1e-10
    first=controls_geometry()
    assert first==[True,False,False]
    # Closed-form circular relative orbit supplies an independent one-turn control.
    ratio=1.8;k=B/(2*U);b=(U*U+1)/(2*U);d=k*(1+ratio)
    Q=ratio*(b*ratio-k)/(k*ratio-b)
    ts=np.sqrt((Q**(2/3)-1)/(ratio**2-Q**(2/3)))
    rho=ts*np.sqrt(B*ratio-d*d);lag=ts*d
    omega=np.sqrt(2*U/(B*(b*ratio-k)*(1+ts*ts)**1.5))
    circ=path(dict(q=[-lag,rho,0],leader=[3,0,0],trailer=[3,0,rho*omega]),2*np.pi/omega)
    assert abs(circ['turns']-1)<1e-9 and np.ptp(circ['range'])<1e-8
    t0=.1
    initial=[2+np.cos(t0),0,0,-np.sin(t0),0,0]
    def oscillator(t,state):
        return np.r_[state[3:6],2-state[0],0,0]
    check=solve_ivp(oscillator,(t0,6.4),initial,events=(pericenter,apocenter),
                    rtol=2e-12,atol=1e-14,method='DOP853')
    assert all(len(v)==1 for v in check.t_events)
    assert abs(check.t_events[0][0]-np.pi)<2e-10 and abs(check.t_events[1][0]-2*np.pi)<2e-10
    print('Circular signed-angle control and analytic distances at both oscillator turning events passed.')
    print('Axial two-ray potential, independent angular quadratures, near-gap limit and three Cartesian classifications passed.')

def controls_geometry():
    gap=np.array([[-4,0,0],[4,0,0],[-4,0,0]])
    a=np.array([[3,0,0]]*3);b=np.array([[3,0,0],[3,0,0],[0,3,0]])
    return nominated(gap,a,b,4).tolist()

def nominated(rhat,a,b,R):
    mu=-(a*rhat).sum(axis=-1)/(np.linalg.norm(rhat,axis=-1)*U)
    cone=mu>np.sqrt(B)/U
    energy=(np.sum((a-b)**2,axis=-1)/2)
    out=np.zeros(len(mu),bool)
    out[cone]=energy[cone]<-potential(R,mu[cone])
    return out

def run(count,seed):
    ctx.prec=192
    rng=np.random.default_rng(seed);totals=np.zeros(len(gaps),dtype=np.int64)
    examples={};unit=np.array([1.,0.,0.])
    # Rotational invariance fixes the separation direction without conditioning the velocities.
    for start in range(0,count,262144):
        nn=min(262144,count-start)
        velocity=rng.normal(size=(2,nn,3))
        velocity*=U/np.linalg.norm(velocity,axis=2)[:,:,None]
        a,b=velocity
        kinetic=np.sum((a-b)**2,axis=1)/2
        for leader,trailer,mu,side in ((a,b,-a[:,0]/U,1),(b,a,b[:,0]/U,-1)):
            candidates=np.flatnonzero(mu>np.sqrt(B)/U)
            for j,R in enumerate(gaps):
                hits=candidates[kinetic[candidates]<-potential(R,mu[candidates])]
                totals[j]+=len(hits)
                if len(hits) and R not in examples:
                    i=hits[0]
                    examples[R]=dict(R=R,index=int(start+i),leader=leader[i].tolist(),trailer=trailer[i].tolist(),
                               q=(side*R*unit).tolist(),angle_deg=float(np.rad2deg(np.arccos(leader[i]@trailer[i]/U**2))),
                               energy=float(kinetic[i]+potential(R,mu[i])))
    best=peak()
    rec=dict(speed=U,ensemble=count,seed=seed,gaps=gaps,counts=totals.tolist(),exact=[float(exact(r)) for r in gaps],
             peak_spacing=str(best),peak_fraction=str(exact(best)),examples=examples)
    return rec

def pericenter(t,z):
    return np.dot(z[:3],z[3:6])


def apocenter(t,z):
    return np.dot(z[:3],z[3:6])


pericenter.direction=1
apocenter.direction=-1


def path(ex,cycles,measure_extrema=False,samples=None):
    q0=np.array(ex['q']);W=np.array(ex['leader']);u=np.array(ex['trailer'])-W
    Lhat=W/np.linalg.norm(W)
    cone_parameter=W@W-1
    def rhs(t,z):
        q,v=z[:3],z[3:6];b=-W@q;h=np.sqrt(b*b-cone_parameter*(q@q));acc=np.zeros(3)
        for d in [(q@q)/(b+h),(b+h)/cone_parameter]:
            chord=q+d*W
            acc-=chord/((1+d*d)**1.5*abs(1-W@chord/d))
        radial=q-(q@Lhat)*Lhat
        return np.r_[v,acc,np.dot(Lhat,np.cross(q,v))/np.dot(radial,radial)]
    sol=solve_ivp(rhs,(0,cycles),np.r_[q0,u,0.],rtol=4e-11,atol=7e-14,
                  t_eval=np.linspace(0,cycles,50001),method='DOP853',
                  events=(pericenter,apocenter) if measure_extrema else None)
    assert sol.success
    q=sol.y[:3].T;gap=np.linalg.norm(q,axis=1)
    at=sol.y[6]/(2*np.pi)
    if samples is not None:
        np.savez_compressed(samples,time=sol.t,relative=q,leader_axis=Lhat,turns=at,
                            leader=W,trailer=np.asarray(ex['trailer']))
    result=dict(end=cycles,range=[float(min(gap)),float(max(gap))],turns=float(at[-1]-at[0]))
    if measure_extrema:
        for name,times,states in zip(('pericenters','apocenters'),sol.t_events,sol.y_events):
            result[name]=[[float(t),float(np.linalg.norm(state[:3]))] for t,state in zip(times,states)]
    return result

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--count',type=int,default=16777216)
    p.add_argument('--seed',type=int,default=881724);p.add_argument('--trace',type=Path);p.add_argument('--gap',type=float,default=4);p.add_argument('--end',type=float,default=1024);p.add_argument('--out',type=Path)
    args=p.parse_args()
    if args.controls:controls()
    else:
        out=path(json.loads(args.trace.read_text())['examples'][str(args.gap)],args.end) if args.trace else run(args.count,args.seed)
        args.out.write_text(json.dumps(out,indent=2)+'\n')
        print(out if args.trace else {k:v for k,v in out.items() if k!='examples'})
