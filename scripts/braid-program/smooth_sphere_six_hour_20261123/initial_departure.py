"""Check the narrow-band exit time predicted by the initial six radial accelerations."""
import json
import numpy as np
from prepare import DATA,draw
from research import integrate
from scipy.optimize import brentq


def support_max(x,v,q,r):
    normal=x/r;speeds=np.linalg.norm(v,axis=1);directions=v/speeds[:,None]
    field=np.zeros_like(x)
    for i in range(len(q)):
        for j in range(len(q)):
            if i==j:continue
            def emitter(age):
                theta=age*speeds[j]/r
                return x[j]*np.cos(theta)-r*directions[j]*np.sin(theta),v[j]*np.cos(theta)+speeds[j]*normal[j]*np.sin(theta)
            age=brentq(lambda tau:tau-np.linalg.norm(x[i]-emitter(tau)[0]),0,2*r+1e-13)
            source,sv=emitter(age);chord=x[i]-source
            field[i]+=q[i]*q[j]*chord/((1+age*age)**1.5*(1-chord@sv/age))
    return max(abs(speeds*speeds/r+np.sum(normal*field,axis=1)))


def release(kind,r,w,seed,delta):
    x,v,q=draw(kind,r,w,seed);S=support_max(x,v,q,r)
    predicted=np.sqrt(2*delta*r/S);h=predicted/640
    t,xx,*_=integrate(x,v,q,r,False,h,2.5*predicted,free_band=delta)
    dev=np.max(abs(np.linalg.norm(xx,axis=2)/r-1),axis=1)
    first=np.flatnonzero(dev>=delta)[0]
    t_exit=t[first-1]+(delta-dev[first-1])/(dev[first]-dev[first-1])*(t[first]-t[first-1])
    return dict(kind=kind,r=r,w=w,seed=seed,delta=delta,predicted=predicted,measured=t_exit,ratio=t_exit/predicted)


def main():
    for delta in [1e-6,1e-8]:
        row=release('one',1.,.3,1,delta)
        exact=np.sqrt(delta*(2+delta))/.3
        assert abs(row['measured']/exact-1)<2e-7
    print('First-exit interpolation agrees with analytic lone tangent line.',flush=True)
    rows=[release('random',r,.3,s,d)for r in [.5,2,8]for s in range(17001,17009)for d in [1e-4,1e-6,1e-8]]
    (DATA/'initial-exit-scaling.json').write_text(json.dumps(rows,indent=1))
    for d in [1e-4,1e-6,1e-8]:
        print(d,max(abs(a['ratio']-1) for a in rows if a['delta']==d))
if __name__=='__main__':main()
