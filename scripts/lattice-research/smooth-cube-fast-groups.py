"""Relative motion, group residence and mode observables on weak superwake trial histories."""
import argparse
import json
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.spatial import cKDTree

ROOT=Path('.local-data/smooth-fast-cube')
OUT=ROOT/'groups'
TOOLS=Path(__file__).parent
groups=run_path(str(TOOLS/'smooth-periodic-cube-groups.py'))
phase_test=run_path(str(TOOLS/'smooth-periodic-cube-group-results.py'))['phase']


def size(x):return np.linalg.norm(x,axis=-1)


def rms(x):return float(np.sqrt(np.mean(x*x)))


def spatial(x,p,L):
    wrap=np.mod(x,L)
    wrap[wrap>=L]=0
    d,ids=cKDTree(wrap,boxsize=L).query(wrap,k=3)
    neighbor=ids[:,1].copy()
    neighbor[d[:,2]-d[:,1]<=32*np.finfo(float).eps*L]=-1
    valid=neighbor>=0
    ids=np.arange(len(p))
    mutual=valid&(neighbor[np.maximum(neighbor,0)]==ids)
    wave=np.exp(2j*np.pi*x/L)
    def power(weight):
        return float(np.mean(np.abs(np.sum(weight[:,None]*wave,axis=0))**2)/len(p))
    return dict(nn=neighbor,mutual=mutual,distance=float(np.mean(d[:,1])),
        opposite=float(np.mean(p[valid]!=p[neighbor[valid]])) if np.any(valid) else None,
        signed_power=power(p),density_power=power(np.ones(len(p))))


def matched(t,p,x,v,L):
    n=len(p);a=L/np.cbrt(n);v0=v[0];speed0=size(v0);rows=[];oldnn=None
    seen_subwake=np.zeros(n,dtype=bool)
    for step,(time,xx,vv) in enumerate(zip(t,x,v)):
        coast=x[0]+time*v0; dv=vv-v0;dx=xx-coast;ds=size(vv)-speed0
        seen_subwake|=size(vv)<1
        direct=spatial(xx,p,L);straight=spatial(coast,p,L)
        if oldnn is None:oldnn=direct['nn'].copy()
        both=(direct['nn']>=0)&(straight['nn']>=0)
        dpos=size(dx);dvel=size(dv)
        oldcell=np.floor(x[0]/L);cells=np.floor(xx/L)-oldcell;ballcells=np.floor(coast/L)-oldcell
        rows.append(dict(t=float(time),count=n,position_rms=rms(dpos),position_max=float(dpos.max()),
            velocity_rms=rms(dvel),velocity_max=float(dvel.max()),speed_mean=float(size(vv).mean()),
            speed_min=float(size(vv).min()),speed_max=float(size(vv).max()),speed_rms_change=rms(ds),
            mean_speed_change=float(ds.mean()),max_speed_rise=float(ds.max()),max_speed_fall=float(ds.min()),
            below_wake=int(np.sum(size(vv)<1)),ever_sampled_below_wake=int(seen_subwake.sum()),
            members_with_changed_speed_1pct=int(np.sum(abs(ds)>.01*speed0)),
            max_velocity_turn_deg=float(np.degrees(np.arctan2(size(np.cross(vv,v0)),np.sum(vv*v0,axis=1))).max()),
            alignment=float(size(vv.sum(axis=0))/size(vv).sum()),
            launch_neighbor_retained=int(np.sum((direct['nn']==oldnn)&(oldnn>=0))),
            same_nearest_as_straight=int(np.sum((direct['nn']==straight['nn'])&both)),
            nearest_changed_vs_straight=int(np.sum((direct['nn']!=straight['nn'])&both)),
            nearest_ties=int(n-both.sum()),opposite_nearest=direct['opposite'],straight_opposite_nearest=straight['opposite'],
            mean_nearest=direct['distance'],straight_mean_nearest=straight['distance'],
            signed_axial_power=direct['signed_power'],straight_signed_axial_power=straight['signed_power'],
            number_axial_power=direct['density_power'],straight_number_axial_power=straight['density_power'],
            mutual_pairs=int(direct['mutual'].sum()//2),straight_mutual_pairs=int(straight['mutual'].sum()//2),
            members_changing_image=int(np.any(cells!=0,axis=1).sum()),
            members_changing_image_straight=int(np.any(ballcells!=0,axis=1).sum())))
    return rows


def binaries(t,x,p,L):
    n=len(p);a=L/np.cbrt(n);records={}
    for k,xx in enumerate(x):
        w=np.mod(xx,L);w[w>=L]=0.
        distance,index=cKDTree(w,boxsize=L).query(w,k=3)
        j=index[:,1];i=np.arange(n)
        ext=np.minimum(distance[:,2],distance[j,2])
        keep=(j>i)&(index[j,1]==i)&(p[i]!=p[j])&(distance[:,1]<=.5*a)&(ext>=np.maximum(.75*a,1.5*distance[:,1]))
        for left in np.flatnonzero(keep):
            pair=(int(left),int(j[left]))
            if pair not in records:records[pair]=[]
            records[pair].append((k,float(distance[left,1])))
    entries=[]
    for pair,rows in records.items():
        ix=np.array([q[0] for q in rows]);ds=np.array([q[1] for q in rows])/a
        starts=np.r_[0,np.where(np.diff(ix)>1)[0]+1,len(ix)]
        for j,k in zip(starts[:-1],starts[1:]):
            lo=ix[j];hi=ix[k-1]
            minima=groups['find_peaks'](-ds[j:k],prominence=.03)[0]
            entries.append(dict(ids=list(pair),t=[float(t[lo]),float(t[hi])],duration=float((t[hi]-t[lo])/a),
                duration_time=float(t[hi]-t[lo]),samples=int(k-j),diameter=[float(ds[j:k].min()),float(ds[j:k].max())],
                gyration_minima=t[ix[j:k][minima]].tolist(),end_active=bool(hi==len(t)-1),
                formation=('inherited' if j==0 else 'reentry') if ix[0]==0 else 'new'))
    return entries


def summary(t,p,x,v,L):
    rows=matched(t,p,x,v,L);a=L/np.cbrt(len(p))
    y=x[0]+t[:,None,None]*v[0];output={};catalog={}
    for label,path in [('trial',x),('ballistic',y)]:
        grouped=groups['episodes'](t,path,p,L)
        grouped['opposite_binary']=binaries(t,path,p,L)
        catalog[label]=grouped;output[label]={}
        for cut,entries in grouped.items():
            incoming=[r for r in entries if r['formation']=='new']
            identities=set(tuple(r['ids']) for r in incoming)
            output[label][cut]=dict(new_groups=len(identities),inherited_groups=len({tuple(r['ids']) for r in entries if r['formation']=='inherited'}),
                 longest_time=max([r['duration_time'] for r in incoming],default=0),
                 longest_spacing_crossings=max([r['duration'] for r in incoming],default=0),
                 sustained_new_at_two_spacings=sum(any(tuple(r['ids'])==k and r['duration']>=2 and r['samples']>=4 for r in incoming) for k in identities),
                 repeated_gyration_minima=sum(any(tuple(r['ids'])==k and len(r['gyration_minima'])>=2 for r in incoming) for k in identities),
                 count_at_last=sum(r['end_active'] for r in entries),
                 sizes=sorted(set(len(r['ids']) for r in entries)))
    for cut in catalog['trial']:
        reference={tuple(r['ids']) for r in catalog['ballistic'][cut] if r['formation']=='new'}
        new=[r for r in catalog['trial'][cut] if r['formation']=='new']
        output['trial'][cut]['also_new_in_ballistic']=len({tuple(r['ids']) for r in new}&reference)
        # A candidate survives long enough for the inherited independent orientation-sensitive test.
        for r in new:
            if r['duration']<1 or r['samples']<4:continue
            ids=r['ids'];w=(t>=r['t'][0])&(t<=r['t'][1])
            r['relative_phase']=phase_test(t[w],x[w][:,ids],v[w][:,ids],L,a)
    return dict(n=len(p),L=L,a=float(a),T=float(t[-1]),samples=len(t),final=rows[-1],frames=rows,group_counts=output),catalog


def read(path):
    with path.open() as src:head=src.readline().strip().split(',')
    cols=[head.index(k) for k in ('t','site','p','x','y','z','vx','vy','vz')]
    data=np.loadtxt(path,delimiter=',',skiprows=1,usecols=cols)
    n=int(data[:,1].max())+1
    if len(data)%n:raise RuntimeError('Partial final frame')
    data=data.reshape(-1,n,9);t=data[:,0,0]
    if t[0]!=0 or not np.all(np.diff(t)>0) or not np.all(data[:,:,0]==t[:,None]) or not np.all(data[:,:,1]==np.arange(n)) or not np.all(data[:,:,2]==data[0,:,2]):raise RuntimeError('Inconsistent frame')
    return t,data[0,:,2],data[:,:,3:6],data[:,:,6:9]


def save(name,t,p,x,v,L):
    d,e=summary(t,p,x,v,L)
    for suffix,data in [('summary',d),('episodes',e)]:
        (OUT/(name+'-'+suffix+'.json')).write_text(json.dumps(data,indent=1,allow_nan=False)+'\n')
    print(name,d['T'],d['final']['velocity_rms'],d['group_counts']['trial']['primary'],flush=True)


def compare(traces,L):
    ordered=sorted([(path,*read(path)) for path in traces],key=lambda a:-np.median(np.diff(a[1])))
    result=[]
    for coarse,fine in zip(ordered,ordered[1:]):
        cp,t,p,x,v=coarse;fp,tt,pp,xx,vv=fine
        if not np.array_equal(p,pp) or not np.array_equal(x[0],xx[0]) or not np.array_equal(v[0],vv[0]):
            raise ValueError('Mesh comparison requires matched releases')
        ix=np.searchsorted(tt,t-1e-12)
        keep=(ix<len(tt))&(np.abs(tt[np.minimum(ix,len(tt)-1)]-t)<2e-11)
        left=np.flatnonzero(keep);right=ix[keep]
        if len(left)<2:continue
        rpos=size(x[left]-xx[right]);rvel=size(v[left]-vv[right])
        dates=t[left];final_x=xx[right[-1]];straight=x[0]+dates[-1]*v[0]
        a=spatial(x[left[-1]],p,L);b=spatial(final_x,p,L);ball=spatial(straight,p,L)
        item=dict(coarse=cp.stem,fine=fp.stem,t=float(dates[-1]),frames=len(left),
            endpoint_rms_position=rms(rpos[-1]),endpoint_rms_velocity=rms(rvel[-1]),
            endpoint_max_position=float(rpos[-1].max()),endpoint_max_velocity=float(rvel[-1].max()),
            largest_snapshot_rms_velocity=max(rms(row) for row in rvel),
            fine_endpoint_rms_velocity_vs_ballistic=rms(size(vv[right[-1]]-v[0])),
            fine_endpoint_rms_position_vs_ballistic=rms(size(final_x-straight)),
            endpoint_nearest_disagreements=int(np.sum(a['nn']!=b['nn'])),
            fine_endpoint_nearest_vs_ballistic=int(np.sum(b['nn']!=ball['nn'])))
        result.append(item)
    return result


def controls():
    p=np.array([1,-1,1,-1,1,-1,1,-1]);t=np.arange(0,4.001,.0625);L=10.
    pts=np.array([[.1,0,0],[.4,0,0],[.1,.4,0],[5,5,5],[5.1,5,5],[4.9,5,5],[5,4.9,5],[5,5.1,5]])
    v0=np.broadcast_to([3.,2.,1.],pts.shape);x=pts+t[:,None,None]*v0;v=np.broadcast_to(v0,x.shape)
    d,e=summary(t,p,x,v,L);f=d['final'];assert f['velocity_rms']==f['position_rms']==0.
    assert f['members_changing_image']>0 and f['nearest_changed_vs_straight']==0
    assert np.isclose(f['alignment'],1) and np.isclose(f['signed_axial_power'],d['frames'][0]['signed_axial_power'])
    tri=next(r for r in e['trial']['primary'] if r['ids']==[0,1,2]);assert tri['formation']=='inherited' and tri['duration_time']==4.
    # Two separated reciprocal opposite pairs, both retained while crossing periodic faces.
    bp=np.array([1,-1,1,-1])
    plant=np.array([[.1,0,0],[.3,0,0],[5,2,3],[5.25,2,3]])
    paired=binaries(t,plant+t[:,None,None]*np.array([3.,2.,1.]),bp,10.)
    assert {tuple(r['ids']) for r in paired if r['duration_time']==4}=={(0,1),(2,3)}
    vv=v.copy();vv[-1,1]=0
    f=matched(t,p,x,vv,L)[-1]
    assert np.isclose(f['velocity_rms'],np.sqrt(14/8)) and f['ever_sampled_below_wake']==1 and np.isclose(f['max_speed_fall'],-np.sqrt(14))
    (OUT/'controls.txt').write_text('Exact straight lines, translated winding triad, invariant mode power, controlled speed and identity change passed.\n')


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--compare',action='store_true');cli.add_argument('--control',action='store_true');cli.add_argument('--ballistic',action='store_true')
    cli.add_argument('--initial',type=Path,default=ROOT/'coast/initial-N1024-L0.15-uniform-speed-1-5-s201.csv')
    cli.add_argument('--L',type=float,default=.15);cli.add_argument('--times',nargs='+',type=float,default=[0,.0001,.0003,.001,.003,.01,.03,.075,.15])
    cli.add_argument('traces',nargs='*',type=Path)
    args=cli.parse_args();OUT.mkdir(parents=True,exist_ok=True)
    if args.control:controls()
    else:
        if not (OUT/'controls.txt').exists():raise RuntimeError('Record controls first')
        if args.ballistic:
            d=np.loadtxt(args.initial,delimiter=',',skiprows=1);t=np.asarray(args.times)
            y=d[None,:,1:4]+t[:,None,None]*d[None,:,4:];v=np.broadcast_to(d[None,:,4:],y.shape)
            save('analytical-ballistic',t,d[:,0],y,v,args.L)
        if args.compare:
            (OUT/'mesh-comparison.json').write_text(json.dumps(compare(args.traces,args.L),indent=2)+'\n')
        else:
            for f in args.traces:save(f.stem,*read(f),args.L)
