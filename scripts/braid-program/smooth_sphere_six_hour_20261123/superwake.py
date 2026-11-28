"""Random tangent great-circle launches above wake speed. Independently census all launch roots."""
import argparse
import concurrent.futures
import itertools
import json
import math
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from prepare import DATA,CHARGES,draw,history
from eom_runs import run_paths


def roots(c,m,w,same=False):
    # y=d/R. Each zero of F'' is explicit. These partitions first isolate F'
    # and then F, so closely spaced pairs need not change sign across a grid cell.
    F=lambda y:.5*y*y-1+c*np.cos(w*y)-m*np.sin(w*y)
    dF=lambda y:y-w*(c*np.sin(w*y)+m*np.cos(w*y))
    amplitude=np.hypot(c,m);inflex=[0.,2.]
    if w*w*amplitude>=1:
        phi=np.arctan2(m,c);alpha=np.arccos(1/(w*w*amplitude))
        for k in range(-3,4):
            for sign in [-1,1]:
                y=(2*np.pi*k+sign*alpha-phi)/w
                if 0<y<2:inflex.append(y)
    def on_monotone(f,part):
        result=[]
        for a,b in zip(part[:-1],part[1:]):
            fa,fb=f(a),f(b)
            if abs(fa)<2e-14:result.append(a)
            if fa*fb<0:result.append(brentq(f,a,b,xtol=1e-14))
        if abs(f(part[-1]))<2e-14:result.append(part[-1])
        return sorted(set(result))
    critical=sorted(set([0.,2.,*on_monotone(dF,sorted(set(inflex)))]))
    ys=on_monotone(F,critical)
    return [y for y in ys if y>1e-8 or not same]


def launch(x,v,q,r):
    net=np.zeros_like(x);counts=np.zeros((len(q),len(q)),int);jacs=[]
    for i,j in itertools.product(range(len(q)),repeat=2):
        w=np.linalg.norm(v[j]);a=x[j]/r;e=v[j]/w;u=x[i]/r
        same=i==j
        for y in roots(1. if same else u@a,0. if same else u@e,w,same):
            cs,sn=np.cos(w*y),np.sin(w*y)
            ch=r*(u-a*cs+e*sn);pv=w*(a*sn+e*cs)
            J=1-ch@pv/(r*y)
            net[i]+=q[i]*q[j]*ch/((1+(r*y)**2)**1.5*abs(J))
            counts[i,j]+=1;jacs.append(abs(J))
    return net,counts,jacs


def paths_for(x,v,q,r,phase,depth_factor=7):
    speed=max(np.linalg.norm(v,axis=1));depth=depth_factor*r
    times=np.linspace(-depth,0,int(np.ceil(depth*speed/(r*phase)))+1)
    xx,vv=history(times,x,v,r)
    res=[]
    for i,sign in enumerate(q):
        pieces=[]
        for k,h in enumerate(np.diff(times)):
            diff=xx[k+1,i]-xx[k,i]
            coeff=np.column_stack((xx[k,i],vv[k,i],3*diff/h**2-(2*vv[k,i]+vv[k+1,i])/h,
                                   -2*diff/h**3+(vv[k,i]+vv[k+1,i])/h**2))
            pieces.append(dict(start=str(times[k]),end=str(times[k+1]),coefficients=coeff.astype(str).tolist(),
                               positionErrors=[str(max(1e-12,r*phase**4/384))]*3,
                               velocityErrors=[str(max(1e-12,speed*phase**3))]*3))
        res.append(dict(pathId=f'p{i}',charge=str(sign),history=dict(kind='cubic',segments=pieces)))
    return res


def controls():
    # Each speed-two circle has exactly one strictly past self hit, with d/(2R)=sin(d/R).
    root=brentq(lambda y:y-2*np.sin(y),1,2)
    assert len(roots(1,0,2,True))==1 and abs(roots(1,0,2,True)[0]-root)<5e-13
    # A subwake antipodal emitter has exactly one root and its independently known age solves y=2cos(w*y/2).
    a=brentq(lambda y:y-2*np.cos(.2*y/2),1,2)
    assert np.max(abs(np.array(roots(-1,0,.2))-[a]))<3e-13
    x,v,q=draw('one',1,2,1)
    n,counts,js=launch(x,v,q,1)
    p=paths_for(x,v,q,1,.035)
    out,_,_,acc,_=run_paths('superwake-launch-control',1,p,False,.01,.01)
    assert out['status']=='completed' and counts[0,0]==1 and np.max(abs(acc[0]-n))<2e-7
    print('Known nonzero superwake self age, unique subwake antipodal age, and EOM full single self row passed.')


def simulate(case):
    r,w,seed,constrained,factor,phase,*depth=case
    depth_factor=depth[0] if depth else 7.
    folder=DATA/'superwake'
    tag=f'R{r:g}-U{w:g}-s{seed}-m{int(constrained)}-h{factor:g}-p{phase:g}'
    if depth:tag+=f'-D{depth_factor:g}'
    dest=folder/(tag+'.json')
    if dest.exists():return
    x,v,q=draw('random',r,w,seed)
    net,counts,jacs=launch(x,v,q,r)
    paths=paths_for(x,v,q,r,phase,depth_factor)
    h=r*factor;T=1.5*r
    out,xx,vv,aa,secs=run_paths(tag,r,paths,constrained,T,h)
    ex=out['publishedExtensions']
    t=np.array([0]+[float(s['end'])for s in ex[0]['segments']])
    row=dict(r=r,w=w,seed=seed,surface=constrained,depth_factor=depth_factor,step=h,relative_h=factor,phase_step=phase,
             status=out['status'],halt=out['halt']['code'],last=t[-1],horizon=T,seconds=secs,
             build=out['resolvedModel']['build'],initial_counts=counts.tolist(),initial_min_J=min(jacs),
             initial_roots=len(jacs),initial_self=int(np.trace(counts)),initial_multi=int(np.sum(counts>1)))
    if len(xx):
        normal=x/r
        support=-(w*w/r+np.sum(net*normal,axis=1))
        row['max_initial_support']=float(np.max(abs(support)))
        if constrained:
            ds=out['surfaceDiagnostics'][:6]
            eom_a=np.array([d['netInteraction']for d in ds],float).mean(axis=-1)
            applied=np.array([d['support']for d in ds],float).mean(axis=-1)
            row['support_error']=float(np.max(abs(applied-support[:,None]*normal)))
        else:eom_a=aa[0]
        row['field_error']=float(np.max(abs(eom_a-net)))
        norms=np.linalg.norm(xx,axis=-1);dev=np.max(abs(norms/r-1),axis=1)
        ex1=np.flatnonzero(dev>=.01);stop=int(ex1[0])if len(ex1)else len(t)-1
        rad=xx/norms[:,:,None];rad=rad[:stop+1]
        travel=2*np.arcsin(np.minimum(1,np.linalg.norm(np.diff(rad,axis=0),axis=-1)/2)).sum(axis=0)/(2*np.pi)
        row.update(exit1=float(t[stop]) if len(ex1)else None,peak_deviation=float(dev.max()),
                   min_arc_at_exit_or_stop=float(travel.min()),peak_speed=float(np.linalg.norm(vv,axis=2).max()),
                   past_margin=float(np.min(t+depth_factor*r-r-norms.max(axis=1))))
        # Convex-hull bound on the entire represented cubic, using the start time
        # in each slab to bound the age of the oldest omitted spherical source.
        hseg=np.diff(t)[:,None,None]
        cubic=np.array([[s['coefficients']for s in e['segments']]for e in ex],float).transpose(1,0,2,3)
        bezier=np.stack([xx[:-1],xx[:-1]+hseg*cubic[:,:,:,1]/3,
                         xx[:-1]+2*hseg*cubic[:,:,:,1]/3+hseg**2*cubic[:,:,:,2]/3,xx[1:]])
        bounds=np.linalg.norm(bezier,axis=-1).max(axis=(0,2))
        row['whole_slab_past_margin']=float(np.min(t[:-1]+depth_factor*r-r-bounds))
        from ensemble_summary import analyse
        row.update(organisation=analyse(t,xx,r))
        np.savez_compressed(dest.with_suffix('.npz'),t=t,x=xx,v=vv)
        if seed==27401 or (seed==27402 and w==2.6 and r==2):
            import gzip
            with gzip.open(folder/(tag+'-paths.json.gz'),'wt')as g:
                json.dump(dict(preparation=paths,extensions=ex),g,separators=(',',':'))
    dest.write_text(json.dumps(row,separators=(',',':')))
    return row['status']


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','survey','refine','depth']);a=p.parse_args()
    if a.mode=='controls':return controls()
    (DATA/'superwake').mkdir(exist_ok=True)
    if a.mode=='depth':
        cases=[]
        for f in (DATA/'superwake').glob('*.json'):
            if '-census' in f.name:continue
            d=json.loads(f.read_text())
            # A per-slab statistics bound (independent of the sampling cadence) is applied below.
            if d.get('past_margin',1)>d['r'] or '-D' in f.name:continue
            cases.append((d['r'],d['w'],d['seed'],d['surface'],d['relative_h'],d['phase_step'],28.))
        with concurrent.futures.ProcessPoolExecutor(2)as pool:list(pool.map(simulate,cases))
        return
    seeds=range(27401,27409)if a.mode=='survey'else [27401,27402]
    meshes=[(.0125,.10)]if a.mode=='survey'else [(.00625,.05),(.003125,.025)]
    jobs=[(r,w,s,m,h,phase)for r,w,s,m,(h,phase) in itertools.product([.5,2.,8.],[1.1,1.6,2.6],seeds,[False,True],meshes)]
    with concurrent.futures.ProcessPoolExecutor(3)as pool:
        for i,_ in enumerate(pool.map(simulate,jobs),1):
            if i%12==0 or i==len(jobs):print(i,len(jobs),flush=True)
if __name__=='__main__':main()
