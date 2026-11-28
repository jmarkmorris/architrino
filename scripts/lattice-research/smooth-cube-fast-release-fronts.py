"""Event-split ordinary dynamics on the five independently enclosed seed-203 channels."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import k1


def load_neighbor(name):
    path=Path(__file__).with_name(name+'.py');spec=importlib.util.spec_from_file_location('prefix',path)
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod


class StationaryField:
    def __init__(self,x,p,L):
        m=np.array([(i,j,k) for i in range(-3,4) for j in range(-3,4) for k in range(-3,4) if (i,j,k)>(0,0,0)])
        self.k=2*np.pi/L*m;kn=np.linalg.norm(self.k,axis=1)
        self.c=(8*np.pi/L**3*k1(kn)/kn)[:,None]*self.k
        self.z=np.einsum('ik,i->k',np.exp(-1j*np.einsum('ia,ka->ik',x,self.k)),p)
    def field(self,x):
        return np.einsum('k,ka->a',np.imag(np.exp(1j*np.einsum('a,ka->k',x,self.k))*self.z),self.c)
    def source(self,x,v,p):
        base=np.exp(1j*np.einsum('a,ka->k',x,self.k))*self.z
        omega=np.einsum('a,ka->k',v,self.k)
        def state(t):
            z=t*omega
            # Integral moments for a straight argument, with a Taylor series
            # near zero. The field feedback omitted here is < L_F B t^3/6 in v.
            a=1j*z
            c1=np.ones_like(a);c2=np.full_like(a,.5);term=np.ones_like(a)
            for n in range(1,15):
                term=term*a/n;c1+=term/(n+1);c2+=term/((n+1)*(n+2))
            dv=p*t*np.einsum('k,ka->a',np.imag(c1*base),self.c)
            dx=p*t*t*np.einsum('k,ka->a',np.imag(c2*base),self.c)
            return dx,dv
        return state


def moving(t,q,v,source):
    # q is receiver minus the continued affine source at reception, including
    # the receiver's displacement from its own launch line.
    A=np.dot(v,v)-1;b=np.dot(q,v);disc=b*b-A*np.dot(q,q)
    if disc<=0:raise RuntimeError('lost ordinary preparation branch')
    age=(-b-np.sqrt(disc))/A
    for k in range(4):
        xerr,verr=source(t-age)
        chord=q+age*v-xerr;length=np.linalg.norm(chord);Js=1-np.dot(chord,v+verr)/length
        if Js<=.017:raise RuntimeError('source sign or independently enclosed lower bound failed')
        delta=(age-length)/Js
        if abs(delta)<1e-16:break
        age-=delta
    if abs(age-length)>5e-16:raise RuntimeError('root residual')
    return chord/((1+length**2)**1.5*abs(Js)),age,Js


def control():
    v=np.array([2.,0.,0.]);q=np.array([.25,0.,0.])-.3*v
    off=lambda t:(np.zeros(3),np.zeros(3))
    acc,age,J=moving(.3,q,v,off)
    assert abs(age-(.6-.25)/3)<2e-15 and abs(J-3)<1e-14
    assert abs(acc[0]+age/(3*(1+age**2)**1.5))<1e-15
    return dict(affinePositiveRoot=age,J=J,row=acc.tolist())


def run(out,substeps):
    pref=load_neighbor('smooth-cube-fast-release-prefix')
    w=np.loadtxt(out/'start-s203.csv',delimiter=',',skiprows=1);x=w[:,1:4];v=w[:,4:];p=w[:,0]
    cert=json.loads((out/'prefix-s203-r2e-14.json').read_text())
    events=json.loads((out/'affine-events-s203.json').read_text())
    stop=cert['time'][0]
    seq=[r for r in events if r['kind']=='launch_front' and r['time']<stop]
    times,dv,dx,acceleration=pref.trace(x,v,p,stop,5)
    af=StationaryField(x,p,.15);reports=[]
    for i,j in cert['regularReceiverSources']:
        d=x[i]-x[j];d-=.15*np.rint(d/.15)
        source=af.source(x[j],v[j],p[j])
        boundaries=[a['time'] for a in seq if a['receiver']==i]
        start=0.;y=np.zeros(6);path=[];active=False;cross=[]
        for tick,target in enumerate(boundaries+[stop]):
            def rhs(t,y):
                acceleration=p[i]*af.field(x[i]+t*v[i]+y[:3])
                if active:
                    old=d+t*v[i]+y[:3];q=old-t*v[j]
                    row,_,_=moving(t,q,v[j],source)
                    acceleration+=p[i]*p[j]*(row-old/(1+np.dot(old,old))**1.5)
                return np.r_[y[3:],acceleration]
            def hit(t,y):
                old=d+t*v[i]+y[:3]
                return np.dot(old,old)-t*t
            hit.direction=1 if active else -1;hit.terminal=True
            final=tick==len(boundaries)
            end=target if final else target+1.5e-8
            sol=solve_ivp(rhs,(start,end),y,method='DOP853',rtol=1e-11,atol=np.array([1e-25]*3+[1e-21]*3),
                          max_step=stop/substeps,events=None if final else hit,dense_output=True)
            if not sol.success or (not final and len(sol.t_events[0])!=1):raise RuntimeError(sol.message)
            path.append((float(sol.t[-1]),active,sol.sol));start=sol.t[-1];y=sol.y[:,-1]
            if not final:
                cross.append(float(start));active=not active
        max_a=0;min_j=10;min_age=10
        for k,t in enumerate(times):
            _,on,f=next(row for row in path if t<=row[0]+1e-18)
            state=f(t);dx[k,i]=state[:3];dv[k,i]=state[3:]
            acceleration[k,i]=p[i]*af.field(x[i]+t*v[i]+state[:3])
            if on:
                old=d+t*v[i]+state[:3];a,_,_=moving(t,old-t*v[j],v[j],source)
                acceleration[k,i]+=p[i]*p[j]*(a-old/(1+np.dot(old,old))**1.5)
        for t in np.linspace(0,stop,321):
            _,on,f=next(row for row in path if t<=row[0]+1e-18)
            if on:
                old=d+t*v[i]+f(t)[:3];a,age,J=moving(t,old-t*v[j],v[j],source)
                min_age=min(min_age,age);min_j=min(min_j,J);max_a=max(max_a,np.linalg.norm(a-old/(1+np.dot(old,old))**1.5))
        reports.append(dict(receiver=i,source=j,frontTimes=cross,minimumSampledJ=min_j,maximumSampledCorrection=max_a,
                            minSampledAge=min_age,endDeltaVelocity=y[3:].tolist(),endDeltaPosition=y[:3].tolist()))
    np.savez_compressed(out/f'prefix-s203-fronts-{substeps}.npz',t=times,p=p,x0=x,v0=v,deltaVelocity=dv,deltaPosition=dx,acceleration=acceleration)
    norm=np.linalg.norm(dv[-1],axis=1)
    r=dict(fronts=reports,stepsPerWindow=substeps,stop=stop,largestVelocityChange=float(max(norm)),
           rmsVelocityChange=float(np.sqrt(np.mean(norm**2))),largestPositionChange=float(np.linalg.norm(dx[-1],axis=1).max()),
           changingMembersOver1eMinus12=int(np.sum(norm>1e-12)))
    (out/f'prefix-s203-fronts-{substeps}.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r))


def main():
    a=argparse.ArgumentParser();a.add_argument('--control',action='store_true');a.add_argument('--out',type=Path);a.add_argument('--substeps',type=int,default=16)
    x=a.parse_args()
    if x.control:print(json.dumps(control()));return
    run(x.out,x.substeps)
if __name__=='__main__':main()
