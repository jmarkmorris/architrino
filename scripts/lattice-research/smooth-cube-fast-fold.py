"""Known geometrical controls, reproducible launch, and scalar fold verification."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import subprocess
import numpy as np
import mpmath as mp

ROOT=Path('.local-data/smooth-fast-cube/folds')

def write_sites(path, p, x, v):
    with path.open("w") as f:
        w=csv.writer(f,lineterminator="\n");w.writerow("p x y z vx vy vz".split())
        for q,point,velocity in zip(p,x,v):
            w.writerow([q,*[format(a,'.17g') for a in [*point,*velocity]]])

def control():
    known=[]
    for name,sign,image,coast in [('exit',1,0,.75),('entry',-1,1,.75),('preparation-too-short',1,0,.25)]:
        # At t=1/8 the emitter ray age is 1/2, with n=(1/2,sqrt(3)/2,0).
        # Sliding the receiver vertically through that ray changes its side of the cone.
        src=np.array([0.,0.,0.]);sv=np.array([2.,0.,0.]);rv=sv+np.array([0.,sign,0.])
        rec=np.array([-.75,math.sqrt(3)/4-sign/8,0.])+np.array([10*image,0,0])
        path=ROOT/f'known-{name}.csv';write_sites(path,[1,-1],[src,rec],[sv,rv])
        raw=ROOT/f'known-{name}-hits.csv'
        subprocess.run([ROOT/'search',path,'10',str(coast),'.15',raw],check=True)
        with raw.open() as f: row=list(csv.DictReader(f))[1]
        if coast==.25: assert int(row['fold_count'])==0
        else:
            assert int(row['emitter'])==0 and int(row['kx'])==image and int(row['fold_count'])==1
            np.testing.assert_allclose([float(row[c]) for c in ('t','s','age','discriminant_slope')],
                                      [.125,-.375,.5,-sign*3*math.sqrt(3)/2],rtol=0,atol=1e-14)
        known.append(dict(name=name,**row))
    (ROOT/'controls.json').write_text(json.dumps(known,indent=2)+'\n')
    print("Manufactured transverse entry and exit, translated image, and out-of-coast exclusion passed.")

def launch():
    if not (ROOT/'controls.json').exists():raise RuntimeError('Run the known controls first')
    n=1024; seed=201
    x=.15*np.random.Generator(np.random.PCG64(seed)).random((n,3))
    rng=np.random.Generator(np.random.PCG64(np.random.SeedSequence([seed,0x56454c])))
    u,v,w=rng.random((n,3)).T
    z=2*u-1;phi=2*np.pi*v;speed=1+4*w;rp=speed*np.sqrt(1-z*z)
    velocity=np.column_stack((rp*np.cos(phi),rp*np.sin(phi),speed*z))
    write_sites(ROOT/'launch.csv',(-1)**np.arange(n),x,velocity)

def verify():
    mp.mp.dps=65
    with (ROOT/'launch.csv').open() as f: rows=list(csv.DictReader(f))
    with (ROOT/'first.csv').open() as f: ledger=list(csv.DictReader(f))
    get_vec=lambda row,fields: mp.matrix([mp.mpf(row[c]) for c in fields])
    def certify(row):
        i,j=int(row['receiver']),int(row['emitter']);u=get_vec(rows[j],('vx','vy','vz'))
        v=get_vec(rows[i],('vx','vy','vz')); offset=get_vec(rows[i],'xyz')-get_vec(rows[j],'xyz')-mp.mpf('.15')*get_vec(row,['kx','ky','kz'])
        # Direct light sphere, minimized with respect to the real emission clock.
        # G=0 and G_s=0 provide independent equations for (t,s).
        def h(t,s):
            ray=offset+v*t-u*s;rr=mp.norm(ray)
            return rr-(t-s),1-mp.fdot(ray,u)/rr
        t0=mp.mpf(row['t']);s0=mp.mpf(row['s'])
        t,s=mp.findroot(h,(t0,s0))
        def branches(t):
            ur=u/mp.norm(u);a=mp.norm(u)**2-1
            r=offset+(v-u)*t;z=mp.fdot(r,ur);rho=mp.norm(r-ur*z)
            # Explicit signed minimal distance minus age, with s variable unconstrained.
            # min_d |r+ud|-d occurs at projected tangent of the ray family.
            hmin=(z+mp.sqrt(a)*rho)/mp.norm(u)
            return float(hmin)
        delta=min(t/2,mp.mpf('1e-8'))
        norm=mp.norm(offset+v*t-u*s);normal=(offset+v*t-u*s)/norm
        common=float(2*norm**2/(1+norm**2)**mp.mpf('1.5')/mp.sqrt(abs(mp.mpf(row['discriminant_slope']))))
        return dict(receiver=i,emitter=j,receiver_sign=int(rows[i]['p']),emitter_sign=int(rows[j]['p']),
                    image=[int(row[c]) for c in ['kx','ky','kz']],time=mp.nstr(t,24),emission=mp.nstr(s,24),
                    time_disagreement=float(abs(t-t0)),age=float(norm),n=[float(a) for a in normal],
                    normal_receiver_speed=float(mp.fdot(normal,v)),min_residual_minus=branches(t-delta),
                    min_residual_plus=branches(t+delta),local_time_offset=float(delta),singular_vector_magnitude=common)
    ordered=sorted((r for r in ledger if int(r['emitter'])>=0),key=lambda r:float(r['t']))
    dat=dict(launch_sha256=hashlib.sha256((ROOT/'launch.csv').read_bytes()).hexdigest(),
             receivers=len(ledger),found=len(ordered),total_folds=sum(int(r['fold_count']) for r in ledger),
             first_time_quantiles=np.quantile([float(r['t']) for r in ordered],[0,.25,.5,.75,1]).tolist(),
             direct_sphere_verification=[certify(r) for r in ordered[:8]])
    (ROOT/'verified.json').write_text(json.dumps(dat,indent=2)+'\n');print(json.dumps({k:v for k,v in dat.items() if k!='direct_sphere_verification'}));print(dat['direct_sphere_verification'][0])

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('action',choices=['control','launch','verify']);a=parser.parse_args();ROOT.mkdir(parents=True,exist_ok=True)
    {'control':control,'launch':launch,'verify':verify}[a.action]()
