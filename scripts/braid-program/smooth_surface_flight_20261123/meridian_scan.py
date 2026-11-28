"""Direct free-release search for persistent, nonrigid torus meridian motion."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor,as_completed
import numpy as np
from scipy.stats import qmc
from pathrelease import simulate,controls as path_controls
from search import OUT
PI=np.pi


def test_case(case,level=1,record=False,seed=0,amplitude=0.,threshold=.10,tmax_turns=60):
    R,a,ratio,pattern,sense,psi,d1,d2=case
    if pattern=='sync':phases=np.full(3,psi)
    elif pattern=='twist':phases=psi+np.array([0,2*PI/3,-2*PI/3])
    elif pattern=='reversed-twist':phases=psi+np.array([0,-2*PI/3,2*PI/3])
    else:phases=psi+np.array([0,d1,d2])
    n=2 if pattern=='isolated' else 6
    w=ratio*np.sqrt(2/(1+4*a*a)**1.5);P=2*PI/w
    rows=[]
    for j in range(n//2):
        for k in (0,1):
            rows.append([2*PI*j/3,phases[j]+k*PI,0.,sense if j==2 else 1.,a/R,0,0,0,0,0])
    c=np.array(rows);q=np.tile([1.,-1.],n//2)
    h=min(P/(320*level),.8*a/level)
    stride=max(1,int(P/h/(64*level)))
    kick=np.random.default_rng(seed).normal(size=(n,3));kick-=np.mean(kick,axis=0)
    kick*=amplitude*a/max(np.max(np.linalg.norm(kick,axis=1)),1e-30)
    st,t,y,_,d=simulate(c,q,1,R,w*R,w*a,kick,.3,h,int(np.ceil(tmax_turns*P/h)),stride,6*R+3*P,threshold)
    x=y[:,:,:3]
    rho=np.linalg.norm(x[:,:,:2],axis=2)
    err=np.max(abs(np.hypot(rho-R,x[:,:,2])/a-1),axis=1)
    rel=(x[:,::2]-x[:,1::2])/2
    ep=np.column_stack([np.cos(c[::2,0]),np.sin(c[::2,0]),np.zeros(n//2)])
    rad=np.sum(ep*rel,axis=2)
    theta=np.unwrap(np.arctan2(rel[:,:,2],rad),axis=0)
    nr=(theta-theta[0])/(2*PI)
    shift=np.max(np.linalg.norm((x[:,::2]+x[:,1::2])/2-ep[None,:,:]*R,axis=2),axis=1)/a
    go={}
    for cut in [.01,.03,.05,.1,.2,.25]:
        rows0=np.flatnonzero(err>=cut)
        if len(rows0):
            j=rows0[0];tt=t[j] if j==0 else float(np.interp(cut,err[j-1:j+1],t[j-1:j+1]))
            go[str(cut)]=[tt,min(abs(float(np.interp(tt,t,z))) for z in nr.T)]
    # Conservative interval after which every possible contributing emission is post-release
    # if the present coordinates stay within this fixed tube and the entire source is subwake.
    # For analytic past confined to the unperturbed torus, diameter alone suffices.
    full_after=2*(R+a*(1+threshold+amplitude))
    summary=dict(case=case,period=P,eps=amplitude,seed=seed,threshold=threshold,step=h,stop=st,
                 accepted=int(d[0]),t_end=t[-1],min_turns=float(min(abs(nr[-1]))),
                 tube_end=float(err[-1]),centre_max=float(max(shift)),crossings=go,
                 all_generated_after=full_after,all_generated_span=max(0,float(t[-1]-full_after)),
                 Dmin=d[2],max_root_defect=d[3],maximum_speed_bound=d[4],minimum_delay=d[5],
                 rows=int(d[6]),generated=int(d[7]))
    if record:
        return summary,dict(t=t,x=x,v=y[:,:,3:],tube=err,turns=nr,centre=shift)
    return summary


def controls():
    path_controls()
    # At the outer tube equator a single free tangent has constant vertical speed.
    # Its exact time to fractional tube error e is sqrt((1+e)^2-1)/omega.
    R,a,w,e=2.,.13,.81,.1
    c=np.array([[0,0,0,1,a/R,0,0,0,0,0]],float)
    h=.0008;status,t,y,_,d=simulate(c,[1.],1,R,w*R,w*a,np.zeros((1,3)),0.,h,2000,1,5.,e)
    exact=np.sqrt((1+e)**2-1)/w
    observed=t[-1]
    assert status==6 and 0<observed-exact<=h
    print(json.dumps(dict(controls='pass',single_tangent_crossing=exact,measured_stop=observed,step=h)),flush=True)


def seeds(total,a,batch):
    exponent=int(np.ceil(np.log2(max(1,total/8))))
    nets=[qmc.Sobol(5,scramble=True,seed=73111+1009*batch+97*i).random_base2(exponent) for i in range(8)]
    out=[]
    for j in range(total):
        group=j%8;u=nets[group][j//8]
        pattern=['sync','twist','reversed-twist','general'][group%4]
        sense=1 if group<4 else -1
        # Independent pattern strata retain separate low-discrepancy coordinates.
        R=1.0+15*u[0]
        width=.065 if a>.005 else .040
        ratio=1+width*(2*u[1]-1)
        psi,d1,d2=2*PI*u[2:5]
        out.append((R,a,ratio,pattern,sense,psi,d1,d2))
    return out


def group(jobs):
    return [test_case(c,level=1) for c in jobs]


def scored(rec):
    return rec['crossings'].get('0.1',[rec['t_end'],rec['min_turns']])[1]


def selected(a):
    files=sorted(OUT.glob(f'meridian-search-{a}-*.jsonl'))
    records=[json.loads(l) for p in files for l in p.open()]
    ranks=sorted(records,key=scored,reverse=True)
    seen=[]
    for r in ranks:
        c=r['case']
        if any(c[3:5]==j[3:5] and abs(c[0]-j[0])<.18 and abs(np.sin(.5*(c[5]-j[5])))<.12 for j in seen):continue
        seen.append(c)
        if len(seen)>=10:break
    return seen


def refine_case(task):
    index,c,level,seed,amp,matched=task
    if matched:
        c=list(c);c[3]='isolated'
    rec,data=test_case(c,level,True,seed,amp,.25,90)
    tag=f'meridian-final-{c[1]}-{index}-{level}-{seed}-{amp}-{matched}'
    np.savez_compressed(OUT/(tag+'.npz'),**data)
    return dict(index=index,matched_single_pair=matched,tag=tag,**rec)


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','search','refine'])
    p.add_argument('--tube',type=float,default=.01);p.add_argument('--batch',type=int,default=0)
    p.add_argument('--starts',type=int,default=512);p.add_argument('--workers',type=int,default=6)
    args=p.parse_args();controls()
    if args.mode=='controls':return
    if args.mode=='search':
        cs=seeds(args.starts,args.tube,args.batch)
        jobs=[cs[i:i+16] for i in range(0,len(cs),16)]
        path=OUT/f'meridian-search-{args.tube}-{args.batch}-{args.starts}.jsonl'
        with ProcessPoolExecutor(max_workers=args.workers) as ex,path.open('w',buffering=1) as dest:
            fs=[ex.submit(group,j) for j in jobs];best=0.
            for i,f in enumerate(as_completed(fs)):
                recs=f.result();best=max(best,max(scored(r) for r in recs))
                for r in recs:dest.write(json.dumps(r)+'\n')
                print(i+1,len(jobs),'last-best-turns',best,flush=True)
    else:
        cs=selected(args.tube);jobs=[]
        for i,c in enumerate(cs):
            for level,seed,amp,matched in [(2,0,0.,False),(4,0,0.,False),(4,11,1e-4,False),
                            (4,36,1e-4,False),(4,0,0.,True)]:
                jobs.append((i,c,level,seed,amp,matched))
        with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'meridian-refinement-{args.tube}.jsonl').open('w',buffering=1) as dest:
            fs=[ex.submit(refine_case,j) for j in jobs]
            for i,f in enumerate(as_completed(fs)):
                rec=f.result();dest.write(json.dumps(rec)+'\n');print(i+1,len(jobs),rec['tag'],flush=True)


if __name__=='__main__':main()
