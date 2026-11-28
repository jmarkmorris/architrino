"""Check delayed vector rows of an octahedron using direct source-time inversion of prescribed motions."""
import argparse
import itertools
import json
import numpy as np
from scipy.optimize import brentq
from scipy.spatial.transform import Rotation
from prepare import DATA

SIGNS=np.array([1,1,1,-1,-1,-1])
BASIS=np.r_[np.eye(3),-np.eye(3)]


def normalized(v):return np.asarray(v)/np.linalg.norm(v)


def motion(r,q,seed):
    rng=np.random.default_rng(seed)
    a,b=normalized(rng.normal(size=3)),normalized(rng.normal(size=3))
    O0=Rotation.random(random_state=rng).as_matrix();phase=rng.uniform(-np.pi,np.pi)
    rate=q/(r*(.7+.55+.2*np.sqrt(1.09)))
    def at(t):
        u=rate*t+phase
        O1=Rotation.from_rotvec(.7*u*a).as_matrix()
        O2=Rotation.from_rotvec(.55*np.sin(u)*b).as_matrix()
        O=O1@O2@O0
        omega=rate*(.7*a+.55*np.cos(u)*(O1@b))
        center=.2*r*np.array([np.cos(u),np.sin(u),.3*np.sin(u+.2)])
        V=.2*r*rate*np.array([-np.sin(u),np.cos(u),.3*np.cos(u+.2)])
        relative=r*(BASIS@O.T);positions=relative+center
        velocities=np.cross(omega,relative)+V
        return positions,velocities,O,omega
    return at


def state(r,q,seed,t):
    at=motion(r,q,seed);x,v,O,omega=at(t);net=np.zeros((6,3));ages=[];js=[]
    for i,j in itertools.product(range(6),repeat=2):
        if i==j:continue
        d=brentq(lambda h:h-np.linalg.norm(x[i]-at(t-h)[0][j]),0,2.001*r/(1-q),xtol=2e-14)
        e,ve,*_=at(t-d);ch=x[i]-e[j];J=1-ch@ve[j]/d
        net[i]+=SIGNS[i]*SIGNS[j]*ch/((1+d*d)**1.5*J);ages.append(d);js.append(J)
    body=O.T@((net[:3]-net[3:])/(2*r)).T
    actual=(body+body.T)/2
    L=O.T@omega
    kin=np.outer(L,L)-np.eye(3)*(omega@omega)
    f2=(1+4*r*r)**(-1.5);fs=(1+2*r*r)**(-1.5)
    static=-2*(fs*np.ones((3,3))+(f2-fs)*np.eye(3))
    delta=(1+q)**3/(1-q)**2-1
    bound=np.sqrt(3)*(4*np.sqrt(2)*fs+2*f2)*delta
    e=np.linalg.eigvalsh(actual)
    measured=np.linalg.norm(actual-kin,2)
    assert len(ages)==30 and min(js)>1-q-1e-12 and np.linalg.norm(actual-static,2)<=bound+1e-10
    assert measured+1e-11>=3*fs-bound
    return dict(r=r,speed_ceiling=q,seed=seed,t=t,roots=len(js),min_j=min(js),eigenvalues=e.tolist(),
                remainder_per_fs=np.linalg.norm(actual-static,2)/fs,allowed_remainder_per_fs=bound/fs,
                kinematic_mismatch_per_fs=measured/fs,lower_mismatch_per_fs=3-bound/fs)


def diagonal(r,w):
    axis=np.ones(3)/np.sqrt(3);z=BASIS@axis;xy=BASIS-z[:,None]*axis;tang=np.cross(axis,xy)
    # Direct monotone partitions for uniform rigid rotation at angular speed w/R.
    counts=[]; az=[]
    for i in range(6):
        net=0.;n=0
        for j in range(6):
            c=BASIS[i]@xy[j];m=BASIS[i]@tang[j]
            F=lambda y:.5*y*y-1+z[i]*z[j]+c*np.cos(w*y)-m*np.sin(w*y)
            dF=lambda y:y-w*(c*np.sin(w*y)+m*np.cos(w*y))
            a=np.hypot(c,m);p=[0.,2.]
            if w*w*a>1:
                for k in range(-2,3):
                    for sign in [-1,1]:
                        v=(2*np.pi*k+sign*np.arccos(1/(w*w*a))-np.arctan2(m,c))/w
                        if 0<v<2:p.append(v)
            def zeros(f,p):
                p=sorted(set(p));ans=[]
                for l,h in zip(p,p[1:]):
                    if abs(f(l))<1e-12:ans.append(l)
                    if f(l)*f(h)<0:ans.append(brentq(f,l,h,xtol=1e-14))
                if abs(f(p[-1]))<1e-12:ans.append(p[-1])
                return sorted(set(ans))
            ys=zeros(F,[0.,*zeros(dF,p),2.])
            for y in ys:
                if y<1e-7:continue
                J=dF(y)/y
                assert abs(J)>.002
                net+=SIGNS[i]*SIGNS[j]*r*(z[i]-z[j])/((1+(r*y)**2)**1.5*abs(J));n+=1
        counts.append(n);az.append(net)
    assert max(az[:3])<0 and min(az[3:])>0
    return dict(r=r,angular_speed_times_R=w,roots=sum(counts),acceleration_along_axis=az)


def controls():
    s=state(.7,0,4,0)
    assert s['remainder_per_fs']<2e-14 and s['roots']==30
    # At rest each opposing triangle contributes three strictly signed vertical rows.
    d=diagonal(.7,0.)
    fs=(1+2*.7**2)**(-1.5);f2=(1+4*.7**2)**(-1.5)
    assert abs(d['acceleration_along_axis'][0]+2*.7*(2*fs+f2)/np.sqrt(3))<1e-14
    print('Exact stationary per-member spectrum and three opposite plane rows passed.')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');a=p.parse_args()
    if a.controls:controls()
    else:
        runs=[state(r,.04,seed,r*seed)for r,seed in itertools.product([.02,.2,1.,6.,40.],range(7))]
        diagonals=[diagonal(r,w)for r,w in itertools.product([.2,1.,6.],[.25,1.,2.,3.])]
        print(len(runs),'min measured mismatch / fs',min(x['kinematic_mismatch_per_fs']for x in runs),
              'max remainder / fs',max(x['remainder_per_fs']for x in runs))
        print('Diagonal 12 cases with complete root counts',sorted(set(x['roots']for x in diagonals)))
        (DATA/'octahedron.json').write_text(json.dumps(dict(tumbling=runs,diagonal=diagonals),indent=1))
