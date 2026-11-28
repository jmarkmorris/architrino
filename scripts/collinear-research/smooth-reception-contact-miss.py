"""Affine transverse misses of two oppositely directed superwake histories."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from scipy.integrate import quad_vec


def collinear(u, w, horizon):
    V=u+w
    far=V*horizon/(w-1)
    near=V*horizon/(w+1)
    return np.array([(1/np.hypot(1,far)-1/np.hypot(1,near))/V,0.])


def impulse(u, w, impact, horizon, reference=False):
    if impact==0:
        return collinear(u,w,horizon)
    V=u+w; a=w*w-1
    onset=impact*np.sqrt(a)/V
    if horizon<=onset:
        return np.zeros(2)
    # Direct receiver-time quadrature removes its endpoint singularity by
    # t=t_fold+z^2. Source-rapidity integration is independently derived.
    if reference:
        def in_time(z):
            t=onset+z*z
            disc=z*np.sqrt(V*(2*V*onset+V*z*z))
            total=np.zeros(2)
            for sign in (-1,1):
                d=(w*V*t+sign*disc)/a
                chord=np.array([V*t-w*d,impact])
                total+=d*chord/np.hypot(1,d)**3
            return 2*total/np.sqrt(V*(2*V*onset+V*z*z))
        return quad_vec(in_time,0,np.sqrt(horizon-onset),epsabs=1e-17,epsrel=1e-12)[0]

    def in_rapidity(z):
        t=onset*np.cosh(z)
        root=V*onset*np.sinh(z)
        total=np.zeros(2)
        for sign in (-1,1):
            d=(w*V*t+sign*root)/a
            chord=np.array([V*t-w*d,impact])
            total+=d*chord/np.hypot(1,d)**3
        return total/V
    return quad_vec(in_rapidity,0,np.arccosh(horizon/onset),epsabs=1e-17,epsrel=1e-12)[0]


def controls():
    u,w,T=2.,3.,.25
    direct=quad_vec(lambda t:np.array([t*(u+w)/(w+1)**2/np.hypot(1,t*(u+w)/(w+1))**3-
        t*(u+w)/(w-1)**2/np.hypot(1,t*(u+w)/(w-1))**3,0]),0,T)[0]
    assert np.max(np.abs(direct-collinear(u,w,T)))<2e-15
    assert np.all(impulse(2,3,1,.1)==0)
    for impact in (.125,.001):
        np.testing.assert_allclose(impulse(u,w,impact,T),impulse(u,w,impact,T,True),rtol=3e-11,atol=1e-16)
    with TemporaryDirectory(dir=".tmp") as temporary:
        root=Path(temporary); t=np.arange(0.,13.125,.125)
        data=np.zeros((len(t),4,6))
        pos=np.array([-2.,-.125,.125,2.]);vel=np.array([1.9,-1.95,1.95,-1.9])
        data[:,:,0]=pos+t[:,None]*vel;data[:,:,3]=vel
        for label,eta in (("zero",0.),("a",.001),("b",.0001)):
            data[:,:,1]=eta*np.array([1,2,3,4])
            np.savetxt(root/f"quartet-spatial-10-{label}.csv",np.c_[t,data.reshape((len(t),-1))],delimiter=",",header="control")
        for row in compare(root,10):
            eta=row["eta"];np.testing.assert_allclose(row["estimated_transverse_misses"],[eta,eta,3*eta],atol=1e-15)
            assert row["max_velocity_difference"]==0 and abs(row["max_position_difference"]-4*eta)<1e-15
    print("Collinear antiderivative, absent cone, independent time quadrature and manufactured three-miss trace passed")


def full_trace(path):
    table=np.loadtxt(path,delimiter=',',skiprows=1)
    if table[-1,0]!=13 or table.shape[1]!=25:
        raise ValueError(f"incomplete spatial run {path}")
    return table[:,0],table[:,1:].reshape((-1,4,6))


def measure():
    rows=[]
    for u,w in ((7/6,25/24),(7/4,7/4)):
        for b in [1e-2,1e-3,1e-4,1e-5,1e-6]:
            fixed=impulse(u,w,b,.05);shrinking=impulse(u,w,b,3*b)
            rows.append(dict(receiver=u,emitter=w,impact=b,fold=b*np.sqrt(w*w-1)/(u+w),
                fixed_error=float(np.linalg.norm(fixed-collinear(u,w,.05))),
                fixed_transverse=float(fixed[1]),shrinking_impulse_over_b2=float(np.linalg.norm(shrinking)/b**2)))
    return rows


def compare(folder,mesh):
    t,base=full_trace(folder/f"quartet-spatial-{mesh}-zero.csv")
    out=[]
    for label,eta in (("a",.001),("b",.0001)):
        t1,state=full_trace(folder/f"quartet-spatial-{mesh}-{label}.csv")
        if not np.array_equal(t,t1):
            raise ValueError("trace clocks differ")
        misses=[]
        for i,j in ((0,1),(2,3),(0,3)):
            gap=state[:,i,:3]-state[:,j,:3]
            crossing=np.flatnonzero(gap[:-1,0]*gap[1:,0]<0)
            if len(crossing)!=1:raise ValueError("unexpected axial-projection encounters")
            k=crossing[0]; f=-gap[k,0]/(gap[k+1,0]-gap[k,0])
            transverse=(1-f)*gap[k,1:]+f*gap[k+1,1:]
            misses.append(float(np.linalg.norm(transverse)))
        delta=state-base
        out.append(dict(mesh=mesh,eta=eta,estimated_transverse_misses=misses,
            max_position_difference=float(np.linalg.norm(delta[:,:,:3],axis=2).max()),
            max_velocity_difference=float(np.linalg.norm(delta[:,:,3:],axis=2).max()),
            final_pair_gaps=[float(np.linalg.norm(state[-1,i,:3]-state[-1,j,:3])) for i,j in ((0,2),(1,3))]))
    return out


if __name__=="__main__":
    p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group(required=True)
    g.add_argument("--controls",action="store_true");g.add_argument("--affine",action="store_true")
    g.add_argument("--traces",type=Path)
    opt=p.parse_args()
    if opt.controls:controls()
    elif opt.affine:print(json.dumps(measure(),indent=2))
    else:print(json.dumps(compare(opt.traces,1024)+compare(opt.traces,4096),indent=2))
