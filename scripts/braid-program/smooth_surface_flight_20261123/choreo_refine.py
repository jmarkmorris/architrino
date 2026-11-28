"""Harmonic continuation, phase-shifted acceleration audit and geometric classification."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor,as_completed
import numpy as np
from scipy.optimize import least_squares
from choreo import OUT,PI,Problem,analyse,convert,unpack,basis,lim,controls as base_controls


def profile_geometry(H,p):
    c,w,D=unpack(H,p);t=np.linspace(0,2*PI,2049)
    b,db,_=basis(H,t);x=np.einsum("nk,dk->nd",b,c);v=np.einsum("nk,dk->nd",db,c);a=c[0,1]
    B=np.column_stack([2*x[:,0],np.ones(len(t))])
    major,constant=np.linalg.lstsq(B,np.sum(x*x,axis=1),rcond=None)[0]
    tube2=major**2+constant
    tube=np.sqrt(tube2) if tube2>0 else 0
    proper=bool(0<tube<major)
    angle=np.unwrap(np.arctan2(x[:,1],x[:,0]-major))
    distances=np.hypot(x[:,0]-major,x[:,1])
    local_angle=np.unwrap(np.arctan2(x[:,1]-c[1,0],x[:,0]-c[0,0]))
    bare_s=np.linalg.norm(x,axis=1)
    ab=np.linalg.lstsq(x*x,np.ones(len(x)),rcond=None)[0]
    oblate=None
    if min(ab)>0 and ab[1]>ab[0]:
        radii=1/np.sqrt(ab);err=np.max(abs(np.sqrt(np.sum(x*x*ab,axis=1))-1))
        oblate=dict(equator=radii[0],pole=radii[1],fraction=float(err))
    return dict(major=float(major),tube=float(tube),proper_torus=proper,
                meridional_windings=int(round((angle[-1]-angle[0])/(2*PI))),
                local_windings=int(round((local_angle[-1]-local_angle[0])/(2*PI))),
                max_tube_error_over_excursion=float(max(abs(distances-tube))/a),
                max_tube_fraction=float(max(abs(distances/tube-1))) if proper else None,
                spherical_best_radius=float(np.mean(bare_s)),max_sphere_fraction=float(max(abs(bare_s/np.mean(bare_s)-1))),
                oblate=oblate,angular_speed_positive=bool(np.min(np.linalg.norm(v,axis=1))>.01*a))


def first_candidates():
    selected={}
    for source in sorted(OUT.glob('choreo-search-2-*.jsonl')):
        for l in source.open():
            run=json.loads(l)
            for s in run['best']:
                if s['projected_max']>2e-7 or s['boundary_distance']<1e-7:continue
                p=s['pars'];key=(s['m'],s['twist'],round(p[0],3),round(abs(p[1]),3),round(p[2],3))
                if key not in selected or selected[key]['rms_relative']>s['rms_relative']:selected[key]=s
    return sorted(selected.values(),key=lambda s:(s['m'],s['twist'],s['pars'][0]))


def refine(index,s,degrees):
    p=np.array(s['pars']);previous=s['H'];m,twist=s['m'],s['twist'];records=[]
    for H in degrees:
        p=convert(p,H)
        problem=Problem(m,twist,H,points=4*H+15,shift=.091)
        lo,hi=lim(H);lo[2]=np.log(.002);hi[0]=25;lo[1]=-7.;hi[1]=7.
        sol=least_squares(lambda x:problem.evaluate(x)[0],p,jac=lambda x:problem.evaluate(x)[1],
              bounds=(lo,hi),ftol=4e-13,xtol=4e-13,gtol=4e-13,max_nfev=100,x_scale='jac')
        p=sol.x;previous=H
        data=analyse(m,twist,H,p,max(193,8*H+23))
        if data is None:break
        data['projected_max']=float(np.max(abs(sol.fun)))
        data['jac_min']=float(np.linalg.svd(sol.jac,compute_uv=False)[-1])
        data['geometry']=profile_geometry(H,p)
        records.append(data)
        if data['projected_max']>5e-4 or data['area_ratio']<.055:break
    return dict(index=index,start=s,refinements=records)


def controls():
    base_controls()
    # Known open-tube circle, with radius 0.3 about major radius 2.1.
    H=2;p=np.r_[2.1,0.,np.log(.3),np.log(1.1),0.,0.,0.,1.,0.,0.]
    g=profile_geometry(H,p)
    assert abs(g['major']-2.1)<1e-12 and abs(g['tube']-.3)<1e-12
    assert g['meridional_windings']==1 and g['local_windings']==1
    q=convert(p,7);r=profile_geometry(7,q)
    assert abs(r['tube']-g['tube'])<1e-12
    print(json.dumps(dict(controls='pass',circle_major=g['major'],circle_tube=g['tube'],
                          circle_winding=g['meridional_windings'])),flush=True)


def main():
    pa=argparse.ArgumentParser();pa.add_argument('mode',choices=['controls','continue','higher','final'])
    pa.add_argument('--workers',type=int,default=6);args=pa.parse_args();controls()
    if args.mode=='controls':return
    if args.mode=='continue':
        seeds=[(i,s,[3,4,6,8]) for i,s in enumerate(first_candidates())]
    elif args.mode=='final':
        runs=[json.loads(l) for l in (OUT/'choreo-higher.jsonl').open()]
        seeds=[(r['index'],r['refinements'][-1],[48,64,96]) for r in runs if r['refinements'][-1]['H']==32 and r['refinements'][-1]['rms_relative']<3e-6]
    else:
        runs=[json.loads(l) for l in (OUT/'choreo-continue.jsonl').open()]
        seeds=[(r['index'],r['refinements'][-1],[12,16,24,32]) for r in runs if r['refinements'] and r['refinements'][-1]['rms_relative']<.002]
    with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'choreo-{args.mode}.jsonl').open('w',buffering=1) as dest:
        fs=[ex.submit(refine,*j) for j in seeds]
        for i,f in enumerate(as_completed(fs)):
            r=f.result();dest.write(json.dumps(r)+'\n')
            print(i+1,len(fs),r['index'],[(b['H'],round(b['rms_relative'],8)) for b in r['refinements']],flush=True)


if __name__=='__main__':main()
