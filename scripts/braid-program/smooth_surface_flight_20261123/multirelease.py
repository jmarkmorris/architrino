"""Free releases and independent all-member verification for non-equatorial rotors."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import hashlib
import json
import numpy as np
from scipy.spatial.distance import pdist
from modes import ledger
from release import run, controls as release_controls
from search import OUT


def cases():
    unique={}
    for p in sorted(OUT.glob('multiple-[0-9]*-[0-9]*.jsonl')):
        for line in p.open():
            rec=json.loads(line);family=rec['family']
            if family[0]=='nested':continue
            for sol in rec['roots']:
                c=np.array(sol['cyl']);q=np.array(sol['signs']);w=sol['w'];rs=max(c[:,0])
                shapes=sol['shapes'].copy()
                if max(abs(c[:,2]))<.07*rs:continue
                if 'torus' in shapes:
                    major,tube=shapes['torus']
                    if not .05<tube/major<.97:shapes.pop('torus')
                if 'oblate' in shapes:
                    a,b=shapes['oblate']
                    if not .12<b/a<.98 or a>6*rs:shapes.pop('oblate')
                if not shapes:continue
                xyz=np.column_stack([c[:,0]*np.cos(c[:,1]),c[:,0]*np.sin(c[:,1]),c[:,2]])
                distances=np.linalg.norm(xyz[:,None]-xyz[None,:],axis=2)
                signed=(q[:,None]*q[None,:]*distances)[np.triu_indices(len(q),1)]
                key=','.join(map(str,[len(q),round(w,5),*np.round(np.sort(signed),4)]))
                short=hashlib.sha256(key.encode()).hexdigest()[:12]
                if short not in unique or sol['defect']<unique[short][1]['defect']:
                    unique[short]=(family,sol,shapes)
    return unique


def track_shapes(x,shapes):
    rho=np.linalg.norm(x[:,:,:2],axis=2);z=x[:,:,2];out={}
    if 'sphere' in shapes:
        radius=shapes['sphere'];out['sphere']=np.max(abs(np.hypot(rho,z)/radius-1),axis=1)
    if 'oblate' in shapes:
        a,c=shapes['oblate'];out['oblate']=np.max(abs(np.hypot(rho/a,z/c)-1),axis=1)
    if 'torus' in shapes:
        major,tube=shapes['torus'];out['torus']=np.max(abs(np.hypot(rho-major,z)/tube-1),axis=1)
    return out


def metrics(t,v):
    crossings={}
    for thresh in [.0001,.001,.01,.05,.1,.25,1.]:
        idx=np.flatnonzero(v>=thresh)
        if len(idx):
            k=int(idx[0]);crossings[str(thresh)]=0. if k==0 else float(np.interp(thresh,v[k-1:k+1],t[k-1:k+1]))
    return dict(final=float(v[-1]),maximum=float(max(v)),crossings=crossings)


def execute(key,case,eps,div,seed,periods,save):
    family,sol,shapes=case;c=np.array(sol['cyl']);q=np.array(sol['signs']);w=sol['w']
    rs=max(c[:,0]);period=2*np.pi/w;n=len(q)
    data=[ledger(c,q,w,i) for i in range(n)]
    required=np.column_stack([-w*w*c[:,0],np.zeros((n,2))])
    discrepancy=np.array([a for a,row in data])-required
    initial_residual=float(np.max(np.linalg.norm(discrepancy,axis=1))/(w*w*rs))
    rng=np.random.default_rng(seed)
    kick=rng.normal(size=(n,3));kick-=np.mean(kick,axis=0)
    kick*=eps*rs/np.max(np.linalg.norm(kick,axis=1))
    # Resolve the initial nearest-member distance even on the most widely spaced rotors.
    div=max(div,int(np.ceil(15*period/sol['diagnostics'][3])))
    status,t,y,a0,diag=run(c,q,w,kick,.3,period/div,round(periods*div),max(1,div//160))
    if not len(t):raise RuntimeError('invalid prehistory')
    x=y[:,:,:3];measure=track_shapes(x,shapes)
    xyz=np.column_stack([c[:,0]*np.cos(c[:,1]),c[:,0]*np.sin(c[:,1]),c[:,2]])
    distances=pdist(xyz)
    measure['shape']=np.array([np.max(abs(pdist(z)-distances))/rs for z in x])
    tag=f'{key}-{eps}-{div}-{seed}'
    if save:np.savez_compressed(OUT/f'multi-{tag}.npz',t=t,x=x,v=y[:,:,3:],**measure)
    return dict(key=key,tag=tag,family=family,pars=sol['pars'],n=n,net=int(sum(q)),shapes=shapes,
                relative_balance_independent=initial_residual,absolute_component_defects=np.max(abs(discrepancy),axis=0).tolist(),
                eps=eps,seed=seed,div=div,period=period,final_t=t[-1],status=status,
                Dmin=diag[2],max_root_defect=diag[3],speed_bound=diag[4],min_delay=diag[5],rows=int(diag[6]),
                generated_rows=int(diag[7]),metrics={k:metrics(t,v) for k,v in measure.items()})


def controls():
    release_controls()
    x=np.array([[[5.,0,0],[3.,0,2.4]],[[5.05,0.,0.],[3.,0,2.4]]])
    s=track_shapes(x,{'oblate':[5,3],'torus':[2.56,2.44]})
    assert np.max(abs(s['oblate']-[0,.01]))<1e-14
    assert np.max(abs(s['torus']-[0,.05/2.44]))<1e-14
    print(json.dumps(dict(controls='pass',known_oblate_fraction=s['oblate'].tolist(),
                     known_torus_fraction=s['torus'].tolist())),flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','screen','refine','guard'])
    p.add_argument('--workers',type=int,default=7);args=p.parse_args();controls()
    if args.mode=='controls':return
    cc=cases();jobs=[]
    if args.mode=='screen':
        jobs=[(k,v,1e-5,500,123,3,False) for k,v in cc.items()]
    elif args.mode=='guard':
        recs=[json.loads(l) for l in (OUT/'multirelease-screen.jsonl').open()]
        for r in recs:
            if any('0.01' not in r['metrics'][k]['crossings'] for k in r['shapes']):
                for seed in [123,23,491]:
                    for eps,div in [(1e-5,1000),(1e-5,2000),(1e-6,2000),(1e-4,2000)]:
                        jobs.append((r['key'],cc[r['key']],eps,div,seed,2,True))
    else:
        recs=[json.loads(l) for l in (OUT/'multirelease-screen.jsonl').open()]
        # Longest observed surface residence plus all moderate 3D systems with 6, 8 or 12 members.
        good=sorted(recs,key=lambda r:min(z['crossings'].get('0.01',r['final_t'])/r['period'] for k,z in r['metrics'].items() if k!='shape'),reverse=True)
        chosen={r['key'] for r in good[:6]}
        chosen.update(r['key'] for r in recs if r['n']<=12 and ('oblate' in r['shapes'] or 'torus' in r['shapes']))
        for k in sorted(chosen):
            for div,eps,seed in [(800,0,123),(800,1e-5,123),(1600,1e-5,123),(1600,1e-5,631),(1600,1e-6,123)]:
                jobs.append((k,cc[k],eps,div,seed,4,True))
    with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'multirelease-{args.mode}.jsonl').open('w',buffering=1) as f:
        fs=[ex.submit(execute,*j) for j in jobs]
        for i,z in enumerate(as_completed(fs)):
            rec=z.result();f.write(json.dumps(rec)+'\n');print(i+1,len(jobs),rec['tag'],rec['status'],flush=True)


if __name__=='__main__':
    main()
