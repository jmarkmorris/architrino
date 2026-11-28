"""Enumerate and track compact, externally isolated same-member groups in free periodic traces."""
import argparse
import itertools
import json
import re
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
from scipy.signal import find_peaks
from scipy.spatial import cKDTree

# Diameter cutoff, exterior-distance floor, exterior-to-diameter ratio.
CUTS = {'primary': (.75,.90,1.50), 'strict': (.60,1.00,1.80), 'relaxed': (.95,.80,1.25)}
OUT = Path('.local-data/smooth-six-hour/periodic-cube-many/groups')


def thresholds(a):
    if a>=1:
        return {**CUTS,'local':(1.25/a,1.5/a,1.5)}
    return CUTS


def delta(x, length):
    return x-length*np.rint(x/length)


def internal(x, length):
    """Choose the nearest images to a common member and use distances on that single lift."""
    lift=delta(x-x[0],length)
    dm=np.linalg.norm(lift[:,None]-lift[None,:],axis=2)
    spread=np.sqrt(np.mean(np.sum((lift-lift.mean(axis=0))**2,axis=1)))
    return dm,spread


def frame(x,p,L,paired=False):
    n=len(p); a=L/np.cbrt(n)
    wrapped=np.mod(x,L)
    wrapped[wrapped>=L]=0
    tree=cKDTree(wrapped,boxsize=L)
    cuts={'paired':(1.5,1.,1.25)} if paired else thresholds(a)
    max_d=max(row[0] for row in cuts.values())
    min_e=min(row[1] for row in cuts.values())
    min_ratio=min(row[2] for row in cuts.values())
    # Counts include self. One further point gives the distance to the closest outsider.
    max_size=min(4,n-1) if paired else min(n-1,int(np.max(tree.query_ball_point(wrapped,max_d*a,return_length=True))))
    frames={name:{} for name in cuts}
    if max_size<3: return frames
    distance,index=tree.query(wrapped,k=max_size+1)
    for size in range(4 if paired else 3,max_size+1):
        ids=index[:,:size]
        # A valid subset appears among the size nearest entries to its smallest ID.
        keep=(ids.min(axis=1)==np.arange(n))&(distance[:,size-1]<=max_d*a)&(distance[:,size]>=min_e*a)&(distance[:,size]>=min_ratio*distance[:,size-1])
        subset=ids[keep]
        if not len(subset):continue
        nearest_out=distance[subset,size].min(axis=1)
        outer=nearest_out>=min_e*a
        for group,ext in zip(subset[outer],nearest_out[outer]):
            members=tuple(sorted(group.tolist()))
            dm,r=internal(x[list(members)],L)
            d=dm.max()
            # If the (size+1)-th distance at every member exceeds this diameter,
            # the first 'size' members at each site are precisely this group.
            # Thus the minimum of those next distances is the exact exterior gap.
            if ext<min_ratio*d or d>max_d*a:continue
            partition=None
            if size==4:
                for i,j,k,l in ((0,1,2,3),(0,2,1,3),(0,3,1,2)):
                    if p[members[i]]==p[members[j]] or p[members[k]]==p[members[l]]:continue
                    inner=max(dm[i,j],dm[k,l]);cross=min(dm[i,k],dm[i,l],dm[j,k],dm[j,l])
                    if inner<=.6*cross and cross>0:
                        partition=(members[i],members[j],members[k],members[l]);break
            if paired and partition is None:continue
            for name,(cap,floor,ratio) in cuts.items():
                if d<=cap*a and ext>=max(floor*a,ratio*d):
                    frames[name][members]=(d/a,ext/a,r/a,partition)
    return frames


def launch_geometry(x,ids,L):
    n=len(x);a=L/np.cbrt(n);inside=np.array(ids);outside=np.setdiff1d(np.arange(n),inside)
    d=internal(x[inside],L)[0].max()
    e=np.linalg.norm(delta(x[inside,None,:]-x[None,outside,:],L),axis=2).min()
    return float(d/a),float(e/a)


def episodes(t,x,p,L,paired=False):
    a=L/np.cbrt(len(p))
    cuts={'paired':(1.5,1.,1.25)} if paired else thresholds(a)
    timelines={name:{} for name in cuts}
    for i,points in enumerate(x):
        for name,candidates in frame(points,p,L,paired).items():
            store=timelines[name]
            for ids,row in candidates.items():
                if ids not in store:store[ids]=[]
                store[ids].append((i,*row))
    report={}
    origin={}
    for name,candidates in timelines.items():
        cap,floor,ratio=cuts[name]
        catalog=[]
        for ids,rows in candidates.items():
            inds=np.array([r[0] for r in rows])
            if ids not in origin:origin[ids]=launch_geometry(x[0],ids,L)
            d0,e0=origin[ids]
            initial=inds[0]==0
            split=np.diff(inds)>1
            if paired:
                split|=np.array([u[4]!=v[4] for u,v in zip(rows[:-1],rows[1:])],dtype=bool)
            boundaries=np.r_[0,np.where(split)[0]+1,len(inds)]
            for j,k in zip(boundaries[:-1],boundaries[1:]):
                data=rows[j:k];first,last=data[0][0],data[-1][0]
                w=inds[j:k];ds=np.array([r[1] for r in data]);g=np.array([r[3] for r in data])
                duration=(t[last]-t[first])/a
                prominence=.03/a if name=='local' else .03
                low=find_peaks(-g,prominence=prominence)[0];high=find_peaks(g,prominence=prominence)[0]
                parts=[r[4] for r in data]
                full_binaries=parts[0] if parts[0] and all(s==parts[0] for s in parts) else None
                if initial:
                    formation='inherited' if first==0 else 'reentry'
                else:
                    formation='new'
                catalog.append(dict(ids=list(ids),t=[float(t[first]),float(t[last])],duration=float(duration),duration_time=float(t[last]-t[first]),
                    samples=len(data),formation=formation,initial_diameter=d0,initial_exterior=e0,
                    preexisting_geometry_margin=min(cap-d0,e0-floor,e0-ratio*d0),
                    diameter=[float(ds.min()),float(ds.max())],min_exterior=float(min(r[2] for r in data)),
                    min_isolation_ratio=float(min(r[2]/r[1] if r[1]>0 else np.inf for r in data)),
                    min_gyration=float(g.min()),max_gyration=float(g.max()),gyration_minima=t[w[low]].tolist(),
                    gyration_maxima=t[w[high]].tolist(),binary_partition=full_binaries,
                    end_active=bool(last==len(t)-1)))
        report[name]=catalog
    return report


def summarize(group):
    counts={}
    for name,rows in group.items():
        formed=[r for r in rows if r['formation']=='new']
        unit='duration_time' if name=='local' else 'duration'
        selected=[r for r in formed if r[unit]>=2 and r['samples']>=4]
        counts[name]=dict(new_any=len({tuple(r['ids']) for r in formed}),new_persistent=len({tuple(r['ids']) for r in selected}),
            strong_contraction=len({tuple(r['ids']) for r in selected if r['initial_diameter']>=1.25*r['diameter'][0]}),
            multiple_returns=len({tuple(r['ids']) for r in selected if len(r['gyration_minima'])>=2 and len(r['gyration_maxima'])>=2}),
            paired_quartets=len({tuple(r['ids']) for r in selected if r['binary_partition']}),
            inherited_persistent=len({tuple(r['ids']) for r in rows if r['formation']=='inherited' and r[unit]>=2 and r['samples']>=4}),
            new_one_unit=len({tuple(r['ids']) for r in formed if r[unit]>=1 and r['samples']>=4}),
            longest_new=max([r[unit] for r in formed],default=0))
    return counts


def read(path,n):
    data=np.loadtxt(path,delimiter=',',skiprows=1,usecols=range(9)).reshape(-1,n,9)
    if not np.all(data[:,:,1]==np.arange(n)) or not np.all(data[:,:,2]==data[0,:,2]) or not np.all(data[:,:,0]==data[:,:1,0]):raise ValueError('Incomplete or misidentified frame')
    t=data[:,0,0];p=data[0,:,2];x=data[:,:,3:6];v=data[0,:,6:9]
    if t[0]!=0 or not np.all(np.diff(t)>0) or not np.all(np.isfinite(data)):raise ValueError('Invalid trajectory')
    return t,p,x,v


def permute_tracks(x,p,rng):
    perm=np.arange(len(p))
    for sign in (-1,1):
        idx=np.flatnonzero(p==sign)
        perm[idx]=rng.permutation(idx)
    return x[0]+(x[:,perm]-x[0,perm])


def analyze(spec):
    directory,row,out,ntrans,paired,site_null=spec
    status=json.loads((directory/row['status']).read_text())
    L=row['L'];n=row['N'];seed=row['seed'];t,p,x,v=read(directory/row['trajectory'],n)
    if abs(t[-1]-status['last'])>1e-8:raise ValueError('Truncated trajectory')
    a=L/np.cbrt(n);rng=np.random.default_rng(np.random.SeedSequence([seed,0x475250]))
    result=dict(id=row['id'],n=n,length=L,spacing=a,seed=seed,through=float(t[-1]),status=status['status'],counts={})
    for j in range(0 if site_null else -2,ntrans):
        name='actual' if j==-2 else 'ballistic' if j==-1 else 'translate'+str(j)
        y=x if j==-2 else x[0]+t[:,None,None]*v if j==-1 else x+rng.uniform(0,L,(n,3))[None]
        if site_null:
            name='permutation'+str(j)
            y=permute_tracks(x,p,rng)
        found=episodes(t,y,p,L,paired)
        result['counts'][name]=summarize(found)
        if j<0:
            (out/(row['id']+'-'+name+'.json')).write_text(json.dumps(found,separators=(',',':'))+'\n')
    (out/(row['id']+'-summary.json')).write_text(json.dumps(result,indent=2)+'\n')
    print(row['id'],list(result['counts']),flush=True)


def controls():
    L=10.; p=np.array([1,-1,1,-1,1,-1,1,-1]);a=L/np.cbrt(len(p));t=np.arange(21,dtype=float)
    q=np.array([[.1,0,0],[.4,0,0],[.1,.4,0],[5,5,5],[5.1,5,5],[4.9,5,5],[5,4.9,5],[5,5.1,5]])
    x=q[None]+t[:,None,None]*np.array([1.2,.1,.3])
    actual=episodes(t,x,p,L)['primary']
    assert np.max(np.abs(permute_tracks(x,p,np.random.default_rng(14))-x))<1e-14
    tri=next(r for r in actual if r['ids']==[0,1,2]);assert tri['formation']=='inherited' and tri['duration']==4 and abs(tri['diameter'][0]-.1)<1e-14
    # Flash a third member through a close pair, then remove it.
    x[:,2,0]+=4
    x[10,2,0]-=4
    groups=episodes(t,x,p,L)
    tri=[r for r in groups['primary'] if r['ids']==[0,1,2]];assert len(tri)==1 and tri[0]['duration']==0 and tri[0]['formation']=='new'
    chain=q.copy()
    chain[:3]=[[0,0,0],[2.5,0,0],[5.,0,0]]
    assert (0,1,2) not in frame(chain,p,L)['primary']
    # Brute-force powerset comparator, independent enumeration and external distances.
    rng=np.random.default_rng(429)
    for i in range(15):
        points=rng.uniform(0,10,(8,3))
        if i==0:points=q
        got=frame(points,p,L)
        dist=np.linalg.norm(delta(points[:,None]-points[None,:],L),axis=-1)
        for name,(cap,floor,ratio) in thresholds(a).items():
            target=set()
            for k in range(3,8):
                for ids in itertools.combinations(range(8),k):
                    index=list(ids);other=list(set(range(8))-set(ids))
                    local=points[index[0]]+delta(points[index]-points[index[0]],L)
                    d=max(np.linalg.norm(u-v) for u,v in itertools.combinations(local,2))
                    exterior=np.min(dist[np.ix_(index,other)])
                    if d<=cap*a and exterior>=max(floor*a,ratio*d):target.add(ids)
            assert set(got[name])==target
    binary_sites=np.array([[0.,0,0],[.12,0,0],[1.1,0,0],[1.24,0,0],[5,5,5],[5.1,5,5],[4.9,5,5],[5,4.9,5]])
    quartet=frame(binary_sites,p,L,True)['paired']
    assert quartet[(0,1,2,3)][3]==(0,1,2,3)
    print('Passed planted winding group, one-frame passing triad, and 15 independent 8-member subset enumerations.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest',type=Path,nargs='?')
    parser.add_argument('--control',action='store_true')
    parser.add_argument('--out',type=Path,default=OUT)
    parser.add_argument('--workers',type=int,default=3)
    parser.add_argument('--translated',type=int,default=4)
    parser.add_argument('--ids',nargs='*')
    parser.add_argument('--quartets',action='store_true')
    parser.add_argument('--refresh',action='store_true')
    parser.add_argument('--site-null',action='store_true')
    args=parser.parse_args()
    if args.quartets:args.out=args.out/'quartets'
    if args.site_null:args.out=args.out/'site-null'
    args.out.mkdir(parents=True,exist_ok=True)
    if args.control:
        controls();(args.out/'controls.txt').write_text('Planted moving periodic triad; fleeting geometric encounter; independent subset enumeration at three boundaries; pass.\n')
    else:
        if not (args.out/'controls.txt').exists():raise ValueError('Record controls first')
        if args.manifest.is_dir():
            directory=args.manifest
            rows=[]
            for status in sorted(directory.glob('*-a*-N*-s*.json')):
                match=re.fullmatch(r'(?:dilute|stratified)-a[0-9.]+-N[0-9]+-s([0-9]+)(?:-fine)?',status.stem)
                if not match:continue
                case=json.loads(status.read_text())
                rows.append(dict(id=status.stem,L=case['L'],N=case['N'],seed=int(match.group(1)),status=status.name,trajectory=status.with_suffix('.csv').name))
        else:
            directory=args.manifest.parent
            rows=json.loads(args.manifest.read_text())['runs']
        chosen=[r for r in rows if (not args.ids or r['id'] in args.ids) and (directory/r['status']).exists() and (args.refresh or not (args.out/(r['id']+'-summary.json')).exists())]
        with ProcessPoolExecutor(args.workers) as pool:list(pool.map(analyze,((directory,r,args.out,args.translated,args.quartets,args.site_null) for r in chosen)))
