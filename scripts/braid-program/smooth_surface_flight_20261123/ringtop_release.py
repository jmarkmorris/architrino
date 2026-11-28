"""Free fixed-ring-torus dwell, counted with simultaneous paired-motion fidelity."""
import argparse,json
from concurrent.futures import ProcessPoolExecutor,as_completed
import numpy as np
from choreo import OUT,PI
from tangent_surface_release import selected,convert,free,controls
from tangent_surface_branch import chart


def paired_energy(x,v):
    # Stable algebraic evaluation of 1 - 1/sqrt(1+d^2) at submillimetric gaps.
    g=np.sum((x[:,::2]-x[:,1::2])**2,axis=2);sq=np.sqrt(1+g)
    return np.sum((v[:,::2]-v[:,1::2])**2,axis=2)/4+g/(sq*(1+sq))


def run(case,horizon,level,epsilon,seed):
    R,aspect,theta,ampfactor,m,tw,k=case
    z=next(z for z in selected(2,4) if z['kind']==2 and z['family']==[4,1,1,1]);u=np.array(z['pars'])
    u[0]=np.log(R);u[1]+=np.log(ampfactor);u[4]=theta;u[-3]=aspect
    angles,R,A,w,s,f,_=chart(2,2,u);c,err=convert(2,angles,R,f);assert err<1e-13
    fam=(m,tw,1,k);P=2*PI/w
    kick=np.random.default_rng(seed).normal(size=(2*m,3));kick-=kick.mean(0);kick*=epsilon*A/max(np.linalg.norm(kick,axis=1))
    st,t,y,acc,d=free(c,w,s,fam,kick,P/(96*level),horizon*96*level,6*level,.3,R,R*f,.01)
    x=y[:,:,:3];v=y[:,:,3:];rho=np.linalg.norm(x[:,:,:2],axis=2)
    err=np.max(abs(np.hypot(rho-R,x[:,:,2])-R*f),axis=1)/A
    E=paired_energy(x,v);ratios=E/E[0];de=np.max(abs(ratios-1),axis=1);t=t/P
    def first(y,limit):
        hits=np.flatnonzero(y>=limit)
        if not len(hits):return None
        j=hits[0];return float(t[0] if j==0 else np.interp(limit,y[j-1:j+1],t[j-1:j+1]))
    def stat(j):return [float(np.min(ratios[j])),float(np.max(ratios[j])),float(err[j])]
    out=dict(case=case,horizon=horizon,epsilon=epsilon,seed=seed,level=level,status=st,turn=t[-1],A=A,P=P,
             first_local_1pct=first(err,.01),first_local_10pct=first(err,.1),first_local_100pct=first(err,1.),
             first_energy_10pct=first(de,.1),first_energy_50pct=first(de,.5),first_tube_1pct=first(err,.01*R*f/A),
             last=stat(-1),max_energy_error=float(de.max()),max_local=float(err.max()),roots=int(d[6]))
    for time in [40,100,300,600,1000]:
        if t[-1]>=time:out['at'+str(time)]=stat(int(np.searchsorted(t,time)))
    return out


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','screen','long','scale','inclined','inclined-long','fixed']);p.add_argument('--workers',type=int,default=2);p.add_argument('--level',type=int,default=1);p.add_argument('--horizon',type=int,default=170);p.add_argument('--seed',type=int,default=123);p.add_argument('--epsilon',type=float,default=1e-5);p.add_argument('--limit',type=int,default=12);p.add_argument('--radius',type=float,default=16.5);p.add_argument('--aspects',type=float,nargs='+',default=[.72,1.]);a=p.parse_args();controls()
    x=np.array([[[1.,0.,0.],[-1.,0.,0.]]]);v=np.array([[[0,.25,0],[0.,-.25,0]]]);assert abs(paired_energy(x,v)[0,0]-(.25**2+1-1/np.sqrt(5)))<1e-15
    print('Known opposite-pair simultaneous potential and signed-speed diagnostic passed.',flush=True)
    if a.mode=='controls':return
    if a.mode=='screen':
        jobs=[(R,asp,1.56779,1.,m,tw,k) for R in np.linspace(6,21,31) for asp in [.72,1.,1.25] for m,tw,k in [(4,1,1),(4,-1,1)]]
    elif a.mode=='fixed':
        jobs=[(a.radius,asp,1.56779,1.,4,1,1) for asp in a.aspects]
    elif a.mode=='inclined':
        jobs=[(R,asp,th,1.,4,tw,1) for R in np.arange(8.,25.,2.) for asp in [.72,1.25] for th in [.45,.80,1.05,1.3,2.0,2.3] for tw in [-1,1]]
    else:
        source='inclined' if a.mode=='inclined-long' else 'screen'
        rows=[json.loads(l) for l in (OUT/f'ringtop-{source}-1-1e-05-123.jsonl').open()]
        rows.sort(key=lambda z:max(z['max_energy_error'],z['max_local']))
        picked=[]
        for z in rows:
            if any((x[4:]==z['case'][4:] and abs(x[0]-z['case'][0])<1.1 and abs(x[1]-z['case'][1])<.2) for x in picked):continue
            picked.append(z['case'])
            if len(picked)>=a.limit:break
        jobs=picked if a.mode in ('long','inclined-long') else [(R,asp,th,am,m,tw,k) for R,asp,th,_,m,tw,k in picked for am in [.7,.85,1.15,1.3]]
    target=OUT/f'ringtop-{a.mode}-{a.level}-{a.epsilon}-{a.seed}.jsonl'
    with ProcessPoolExecutor(max_workers=a.workers) as ex,target.open('w',buffering=1) as out:
        fs=[ex.submit(run,case,a.horizon,a.level,a.epsilon,a.seed) for case in jobs]
        for j,ft in enumerate(as_completed(fs)):
            r=ft.result();out.write(json.dumps(r)+'\n')
            if j%16==0:print(j+1,len(fs),r['case'],r['first_energy_10pct'],r['first_local_1pct'],flush=True)
if __name__=='__main__':main()
