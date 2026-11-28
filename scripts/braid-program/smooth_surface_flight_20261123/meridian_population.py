"""Targeted population continuation from the measured near-torus meridian orbit."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
import numpy as np
from scipy.optimize import least_squares
from choreo import OUT,Problem,analyse,lim,unpack,convert
from choreo_refine import profile_geometry,controls,refine
def shrink(p,H):
    old=(len(p)-2)//4;c,w,_=unpack(old,p);c=c[:,:2*H+1];a=c[0,1]
    return np.r_[c[:,0],np.log(a),np.log(w),c[0,3:]/a,c[1,1:]/a]
def solve(m,twist,pold,base):
    H=3;seed=shrink(pold,H);lo,hi=lim(H);lo[:4]=[.35,-18,np.log(.00015),np.log(.8)];hi[:4]=[55,18,np.log(.4),np.log(2.15)]
    pro=Problem(m,twist,H,points=35);best=[];n=0
    # Vary the nearest ring-neighbor chord separately from the meridional pair size.
    for scale in [.8,1.,np.sin(np.pi/base)/np.sin(np.pi/m),1.25*np.sin(np.pi/base)/np.sin(np.pi/m)]:
        for amp in [.5,1,3]:
            p=seed.copy();p[0]*=scale;p[1]*=scale;p[2]+=np.log(amp);p=np.clip(p,lo+1e-8,hi-1e-8)
            sol=least_squares(lambda x:pro.evaluate(x)[0],p,jac=lambda x:pro.evaluate(x)[1],bounds=(lo,hi),ftol=1e-12,gtol=1e-12,xtol=1e-12,x_scale='jac',max_nfev=120)
            n+=1;err=float(np.max(abs(sol.fun)));p=sol.x
            if err>1e-5 or p[2]<lo[2]+.01 or p[0]>hi[0]-.01:continue
            a=analyse(m,twist,H,p);a['geometry']=profile_geometry(H,p);a['projected_max']=err
            if a['area_ratio']<.04 or a['min_gap']<.025*np.exp(p[2]) or a['minimum_r']<.2:continue
            if not any(np.linalg.norm(np.r_[p[:2],p[2:4]]-np.array(v['pars'])[:4])<.02 for v in best):best.append(a)
    return dict(m=m,twist=twist,source=base,starts=n,best=best)
def continue_one(index,seed,degrees):
    m,tw=seed['m'],seed['twist'];p=np.array(seed['pars']);last=seed['H'];out=[]
    for H in degrees:
        p=convert(p,H);pro=Problem(m,tw,H,points=4*H+21);lo,hi=lim(H);lo[:4]=[.30,-24,np.log(.00008),np.log(.7)];hi[:4]=[70,24,np.log(.6),np.log(2.3)]
        if np.any(p<=lo) or np.any(p>=hi):break
        sol=least_squares(lambda x:pro.evaluate(x)[0],p,jac=lambda x:pro.evaluate(x)[1],bounds=(lo,hi),ftol=3e-13,gtol=3e-13,xtol=3e-13,x_scale='jac',max_nfev=60)
        p=sol.x;r=analyse(m,tw,H,p,max(193,8*H+23))
        if r is None:break
        r.update(geometry=profile_geometry(H,p),projected_max=float(max(abs(sol.fun))),jac_min=float(np.linalg.svd(sol.jac,compute_uv=False)[-1]));out.append(r)
        if r['projected_max']>.0001 or r['area_ratio']<.035:break
    return dict(index=index,start=seed,refinements=out)
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['control','screen','continue','high']);p.add_argument('--workers',type=int,default=5);a=p.parse_args();controls()
    if a.mode=='control':return
    if a.mode=='screen':
        init=next(json.loads(l) for l in (OUT/'choreo-final.jsonl').open() if json.loads(l)['index']==19)['refinements'][-1]
        jobs=[(m,tw,np.array(init['pars']),8) for m in [4,6,10,12,14,16,18,20,24,28,32] for tw in [-1,1]]
    elif a.mode=='continue':
        proposals=[s for l in (OUT/'meridian-population-screen.jsonl').open() for s in json.loads(l)['best']]
        proposals.sort(key=lambda s:(s['projected_max'],s['rms_relative']))
        jobs=[(j,s,[5,8,12,16]) for j,s in enumerate(proposals) if s['geometry']['proper_torus']]
    else:
        jobs=[(r['index'],r['refinements'][-1],[24,32,48,64]) for r in [json.loads(l) for l in (OUT/'meridian-population-continue.jsonl').open()] if r['refinements'] and r['refinements'][-1]['H']==16 and r['refinements'][-1]['rms_relative']<.01]
    with ProcessPoolExecutor(max_workers=a.workers) as ex,(OUT/f'meridian-population-{a.mode}.jsonl').open('w',buffering=1) as f:
        fs=[ex.submit(solve if a.mode=='screen' else continue_one,*j) for j in jobs]
        for j,ft in enumerate(as_completed(fs)):
            r=ft.result();f.write(json.dumps(r)+'\n');print(j+1,len(fs),r.get('m',r.get('index')),len(r.get('best',r.get('refinements',[]))),flush=True)
if __name__=='__main__':main()
