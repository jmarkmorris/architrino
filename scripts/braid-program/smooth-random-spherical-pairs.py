"""Screen independent sphere sites/tangents and certify three distinct free winding pairs."""
import argparse
from itertools import permutations
import json
from pathlib import Path
import runpy
import numpy as np

HELP=runpy.run_path(str(Path(__file__).with_name('smooth-cloud-confinement.py')))

def discrete_ball(rng,n):
    # Uniform on integer vectors in a ball; normalization approximates an
    # isotropic direction. Exact vectors, radii and speeds enter the witness.
    rows=[]
    while n:
        a=rng.integers(-2048,2049,size=(2*n+64,3))
        norm=(a*a).sum(axis=1);valid=a[(norm>0)&(norm<=2048**2)][:n]
        rows.append(valid);n-=len(valid)
    return np.concatenate(rows)

def normalize(a):
    return a/np.linalg.norm(a,axis=-1,keepdims=True)

def real_sites(raw,R):
    normals=np.asarray([a['normal'] for a in raw]);axis=np.asarray([a['axis'] for a in raw])
    x=R*normalize(normals);v=normalize(np.cross(normals,axis))*np.asarray([a['speed'] for a in raw])[:,None]
    return x,v

def pair_pool(rng,radius,draws):
    records=[]
    for start in range(0,draws,8192):
        n=min(8192,draws-start)
        normals=discrete_ball(rng,2*n).reshape(n,2,3)
        axes=discrete_ball(rng,2*n).reshape(n,2,3)
        degenerate = np.all(np.cross(normals, axes) == 0, axis=2)
        while np.any(degenerate):
            axes[degenerate] = discrete_ball(rng, int(degenerate.sum()))
            degenerate = np.all(np.cross(normals, axes) == 0, axis=2)
        speeds=rng.integers(155,174,(n,2))/64
        p=radius*normalize(normals);v=normalize(np.cross(normals,axes))*speeds[:,:,None]
        for i,j in [(0,1),(1,0)]:
            e=v[:,i]/speeds[:,i,None];d=p[:,j]-p[:,i];D=-(d*e).sum(axis=1);lat=d+D[:,None]*e
            A=speeds[:,i]**2-1;disc=D**2-A*(lat*lat).sum(axis=1)
            h=np.sqrt(np.maximum(disc,0));old=(speeds[:,i]*D+h)/A;young=(speeds[:,i]*D-h)/A
            E=.5*((v[:,j]-v[:,i])**2).sum(axis=1)+1/np.hypot(1,old)-1/np.hypot(1,young)
            for k in np.flatnonzero((disc>0)&(D>0)&(E<-.085)):
                geometry=HELP['energy_data'](p[k],v[k],i,j)
                if geometry is None:continue
                raw=[dict(normal=normals[k,b].tolist(),axis=axes[k,b].tolist(),speed=float(speeds[k,b])) for b in range(2)]
                records.append(dict(draw=start+int(k),raw=raw,geometry=geometry))
    return records

def groups(pool,index,radius):
    selected=[pool[i] for i in index];sites=sum((r['raw'] for r in selected),[])
    p,v=real_sites(sites,radius);pairs=[]
    for i,row in enumerate(selected):
        g=row['geometry'].copy();g['leader']+=2*i;g['trailer']+=2*i;pairs.append(g)
    directions=HELP['separators'](p,v,pairs)
    if directions is None:return None
    record=dict(sphere=dict(radius=radius,sites=sites),polarities=[1,-1,1,-1,1,-1],
                x=p.tolist(),v=v.tolist(),source_draws=[r['draw'] for r in selected],pairs=pairs,separators=directions)
    record['certificate']=HELP['verify'](record)
    return record

def controls():
    HELP['controls']()
    s=[dict(normal=[0,0,5],axis=[1,0,0],speed=2.5),dict(normal=[0,3,4],axis=[1,0,0],speed=2.5)]
    x,v=real_sites(s,5)
    assert np.array_equal(x,[[0,0,5],[0,3,4]]) and np.array_equal(v,[[0,2.5,0],[0,2,-1.5]])
    assert np.max(abs((v*x).sum(axis=1)))==0
    print('Both known spherical sites and their exact tangent velocities passed.',flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--draws',type=int,default=262144);p.add_argument('--combinations',type=int,default=100000)
    p.add_argument('--radius',type=int,default=24);p.add_argument('--seed',type=int,default=100275);p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:controls()
    else:
        rng=np.random.default_rng(a.seed);pool=pair_pool(rng,a.radius,a.draws)
        print(len(pool),'passing pair conditions among',a.draws,'independent pairs',flush=True)
        successes=0;witness=None;checks=0;seen=set()
        if len(pool)>=3:
            for _ in range(a.combinations):
                ids=tuple(sorted(map(int,rng.choice(len(pool),3,replace=False))))
                if ids in seen:continue
                seen.add(ids);checks+=1
                candidate=groups(pool,ids,a.radius)
                if candidate is not None:
                    successes+=1
                    if witness is None:witness=candidate
                    if successes==5:break
        result=dict(seed=a.seed,radius=a.radius,independent_pair_draws=a.draws,passing_pair_controls=len(pool),
                    distinct_conditioned_triplets=checks,interval_verified_triplets=successes,witness=witness)
        a.out.write_text(json.dumps(result,indent=2)+'\n')
        print(checks,'conditioned combinations,',successes,'all-time 3-pair certificates',flush=True)
