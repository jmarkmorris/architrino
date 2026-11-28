"""Free releases of moving pairs, quartets and ordered checkerboards in a periodic cube."""
import argparse
import itertools
import json
import runpy
import subprocess
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
OBS = runpy.run_path(str(HERE / 'smooth-periodic-cube-observables.py'))
FOLLOW = runpy.run_path(str(HERE / 'smooth-periodic-cube-pair-followup.py'))
DEFAULT_OUT = Path('.local-data/smooth-six-hour/periodic-cube-velocity/moving-pairs')
BINARY = Path('.tmp/smooth-six-hour/periodic-cube/velocity')


def launch(n, length, position_seed, velocity_seed, vmax, lattice):
    if lattice:
        cells = round(n**(1/3))
        grid = np.array(list(itertools.product(range(cells), repeat=3)))
        p = 1 - 2*(grid.sum(axis=1) % 2)
        x = (grid + .5)*length/cells
    else:
        p = 1 - 2*(np.arange(n) % 2)
        x = length*np.random.Generator(np.random.PCG64(position_seed)).random((n, 3))
    rng = np.random.Generator(np.random.PCG64(np.random.SeedSequence([velocity_seed, 0x56454c])))
    u, azimuth, radius = rng.random((n,3)).T
    z = 2*u-1
    xy = np.sqrt(1-z*z)
    direction = np.column_stack([xy*np.cos(2*np.pi*azimuth), xy*np.sin(2*np.pi*azimuth), z])
    return p, x, direction * (vmax*np.cbrt(radius))[:,None]


def checker_metrics(x, p, length):
    spacing = length / round(len(p)**(1/3))
    slip = x-x[0]
    centered = slip-slip.mean(axis=1, keepdims=True)
    rms = np.sqrt(np.mean(np.sum(centered*centered,axis=2),axis=1))/spacing
    # Average intensities of the four independent diagonal checkerboard reflections.
    axes = np.array([[1,j,k] for j,k in itertools.product([-1,1],repeat=2)])
    phase = np.pi/spacing * (x @ axes.T)
    order = np.mean(np.abs(np.mean(p[None,:,None]*np.exp(1j*phase), axis=1))**2,axis=1)
    return rms, order


def pair_metrics(t, p, x, v, length):
    geom = OBS['Geometry'](x,p,length)
    distance = geom.distances()
    _, _, mutual = geom.graph(distance)
    edges = list(zip(geom.left.tolist(), geom.right.tolist()))
    paired = {}
    for a,b in (((0,1),(2,3)), ((0,3),(1,2))) if len(p)==4 else ():
        idx = [edges.index(a),edges.index(b)]
        present = mutual[:,idx].all(axis=1)
        start,end,_,duration = OBS['periods'](t,present[:,None])
        paired[f'{a[0]}{a[1]}/{b[0]}{b[1]}'] = dict(
            launch=bool(present[0]), final=bool(present[-1]), all=bool(present.all()),
            first=float(t[start[0]]) if len(start) else None,
            last_run=float(duration[-1]) if len(end) and end[-1]==len(t)-1 else 0.,
            longest=float(max(duration,default=0)), coverage=float(np.mean(present)))
    best = max(paired,key=lambda k:(paired[k]['last_run'],paired[k]['longest'])) if paired else None
    selected = [tuple(map(int,c)) for c in best.split('/')] if best else [(0,1)]
    output = {'matchings':paired, 'selected_matching':best, 'pairs':[]}
    minima = []
    for i,j in selected:
        e = edges.index((i,j))
        r = x[:,j]-x[:,i]
        turns = FOLLOW['extrema'](t,r,v[:,j]-v[:,i],length,.03,True)
        minima.append(turns)
        center = (x[:,i] + x[:,j] - length*np.rint(r[0]/length))/2
        output['pairs'].append(dict(ids=[i,j],turns=len(turns),gap_range=[float(distance[:,e].min()),float(distance[:,e].max())],
            final_gap=float(distance[-1,e]), center_net=float(np.linalg.norm(center[-1]-center[0])),
            center_path=float(np.linalg.norm(np.diff(center,axis=0),axis=1).sum())))
    if best:
        groups=FOLLOW['time_offsets'](*minima,t[-1])
        output['timing']=[dict(window=g['window'],count=len(g['signed_offset']),median=g['median_abs_offset']) for g in groups]
    return output


def cases(group):
    # Each record carries a release geometry, position and velocity seeds, cap, time and refinement.
    quartet = [(4,2,106,s,q,16,False,False) for q in (.01,.05,.2,.4) for s in range(301,307)]
    grids = [(n,4,0,s,q,8,True,False) for n in (8,64) for q in (.01,.05,.2,.4) for s in range(301,305)]
    fresh = [(4,2,s,400+s,q,16,False,False) for s in range(701,713) for q in (0,.05,.2)]
    binaries = [(2,4,102,s,q,24,False,False) for q in (.01,.05,.2,.4) for s in (301,302,303)]
    if group == 'main': return quartet+grids+fresh+binaries
    if group == 'persistent':
        return [(4,2,pos,seed,q,44,False,fine) for pos,seed,q in ((707,1107,.05),(106,303,.2)) for fine in (False,True)]
    if group == 'alignment':
        return [(4,2,106,s,q,24,False,False) for q in (.01,.05) for s in range(301,307)]
    if group == 'long':
        return [(4,2,106,s,q,32,False,refine) for s,q in ((301,.01),(302,.05),(303,.2),(302,.4)) for refine in (False,True)]
    if group == 'formation':
        return [(4,2,pos,400+pos,q,32,False,fine) for pos,q in ((707,.05),(701,.2)) for fine in (False,True)]
    if group == 'select':
        return [(8,4,0,301,.05,8,True,True),(64,4,0,301,.05,8,True,True),
                (2,4,102,301,.05,24,False,True),(2,4,102,301,.4,24,False,True)]
    return []


def run(spec, directory):
    n,L,pos,vel,q,T,lattice,fine = spec
    label = f'{"grid" if lattice else "random"}-N{n}-L{L}-p{pos}-v{vel}-q{q:g}-T{T}-{"fine" if fine else "base"}'
    initial, trace, status = [directory/(label+e) for e in ('.init.csv','.csv','.json')]
    p,x,v = launch(n,L,pos,vel,q,lattice)
    np.savetxt(initial,np.column_stack([p,x,v]),header='p,x,y,z,vx,vy,vz',delimiter=',',comments='',fmt='%.17g')
    subprocess.run([str(BINARY),str(L),str(1/64 if fine else 1/32),str(T),str(1/16),str(32 if fine else 24),
                    str(initial),str(trace),str(status),'.75'],check=True,stdout=subprocess.DEVNULL)
    t,signs,path,speed = OBS['read_history'](trace)
    if not (np.array_equal(signs,p) and np.allclose(path[0],x,rtol=0,atol=1e-14) and np.allclose(speed[0],v,rtol=0,atol=1e-14)):
        raise ValueError(f'Invalid launch frame of {label}')
    info = json.loads(status.read_text())
    result = dict(id=label,n=n,L=L,pos=pos,vel=vel,cap=q,T=T,end=float(t[-1]),status=info['status'],fine=fine)
    if lattice:
        rms, order = checker_metrics(path,p,L)
        brms, border = checker_metrics(x[None]+t[:,None,None]*v[None],p,L)
        result['times']={str(k):[float(a[i]) for a in (rms,order,brms,border)] for k in (1,2,4,8)
                         for i in np.flatnonzero(t==k)}
        result['last']=[float(a[-1]) for a in (rms,order,brms,border)]
    else:
        result.update(pair_metrics(t,p,path,speed,L))
    (directory/(label+'.metrics.json')).write_text(json.dumps(result,indent=2)+'\n')
    print(f'{label} {result["status"]} t={t[-1]:.4g}',flush=True)
    return result


def parity_geometry(t,x,L,left,right):
    """Fit a fixed point-inversion center on [left,right], then retain it outside the fit."""
    sums=np.stack([x[:,0]+x[:,2], x[:,1]+x[:,3]],axis=1)
    fitted=(t>=left)&(t<=right)
    tau=L/(2*np.pi)*np.angle(np.mean(np.exp(2j*np.pi*sums[fitted]/L),axis=(0,1)))
    delta=sums-tau
    delta-=L*np.rint(delta/L)
    return tau,np.mean(np.sum(delta*delta,axis=-1),axis=1)


def subspace_residual(displacements, dimension):
    """RMS distance to a best fixed linear subspace, divided by RMS separation."""
    eigenvalues=np.maximum(0.,np.linalg.eigvalsh(displacements.T@displacements))
    total=eigenvalues.sum()
    return float(np.sqrt(eigenvalues[:3-dimension].sum()/total)) if total else None


def late_geometry(directory):
    lookup=[]
    for row in json.loads((directory/'persistent.json').read_text()):
        t,p,x,v=OBS['read_history'](directory/(row['id']+'.csv'))
        _,err=parity_geometry(t,x,2,16,24)
        gaps=[]
        vectors=[]
        for i,j in [(0,3),(1,2)]:
            delta=x[:,i]-x[:,j]
            vectors.append(delta-2*np.rint(delta/2))
            gaps.append(np.linalg.norm(vectors[-1],axis=1))
        windows=[]
        for lo,hi in ((0,8),(16,24),(24,32),(32,40),(40,44)):
            select=(t>=lo)&(t<=hi)
            if not select.any(): continue
            windows.append(dict(t=[lo,hi],parity_rms=float(np.sqrt(err[select].mean())),
                gap_difference_rms=float(np.sqrt(np.mean((gaps[0][select]-gaps[1][select])**2))),
                relative_line_residual=[subspace_residual(vec[select],1) for vec in vectors],
                relative_plane_residual=[subspace_residual(vec[select],2) for vec in vectors],
                gap_ranges=[[float(g[select].min()),float(g[select].max())] for g in gaps]))
        lookup.append(dict(id=row['id'],windows=windows))
    (directory/'late-geometry.json').write_text(json.dumps(lookup,indent=2)+'\n')


def fresh_summary(directory):
    """Matched noninteracting linear paths at the same sample times as each quartet."""
    rows=json.loads((directory/'main.json').read_text())
    summary={}
    for cap in (0,.05,.2):
        bucket={'seeds':[],'free_complete_at_release':0,'free_complete_at_end':0,
                'free_retained_since_half':0,'ballistic_complete_at_end':0,'ballistic_retained_since_half':0}
        for row in rows:
            if row['n']!=4 or row['pos']<700 or row['cap']!=cap: continue
            p,x,v=launch(4,2,row['pos'],row['vel'],cap,False)
            t=np.arange(0,16.0001,1/16)
            assert row['end']==t[-1]
            straight=pair_metrics(t,p,x[None]+t[:,None,None]*v,np.broadcast_to(v,(len(t),*v.shape)),2)
            bucket['seeds'].append(row['pos'])
            bucket['free_complete_at_release']+=any(m['launch'] for m in row['matchings'].values())
            for label,matching in [('free',row['matchings']),('ballistic',straight['matchings'])]:
                bucket[label+'_complete_at_end']+=any(m['final'] for m in matching.values())
                bucket[label+'_retained_since_half']+=any(m['last_run']>=8 for m in matching.values())
        summary[str(cap)]=bucket
    (directory/'fresh-summary.json').write_text(json.dumps(summary,indent=2)+'\n')


def controls(out):
    p,x,v=launch(8,4,0,301,.2,True)
    rms,order=checker_metrics(np.stack([x,x+[.3,.5,-.1]]),p,4)
    assert np.max(rms)<2e-15 and np.max(abs(order-1))<2e-15
    ideal = np.array([[.1,0,0],[.2,0,0],[1.1,.7,.5],[1.2,.7,.5]])
    path = np.stack([ideal,ideal+[.25,0,0]])
    mock=pair_metrics(np.array([0.,1.]),np.array([1,-1,1,-1]),path,np.full_like(path,0.),2.)
    assert mock['matchings']['01/23']['all'] and not mock['matchings']['03/12']['final']
    assert all(abs(row['center_net']-.25)<1e-14 and abs(row['center_path']-.25)<1e-14 for row in mock['pairs'])
    # Planted opposite-image copies, one on each side of a periodic face.
    inversion=path.copy()
    inversion[:,2]=np.array([.75,.25,1.])-inversion[:,0]+[2,0,0]
    inversion[:,3]=np.array([.75,.25,1.])-inversion[:,1]+[0,0,2]
    tau,error=parity_geometry(np.array([0.,1.]),inversion,2,0,0)
    diff=tau-np.array([.75,.25,1.])
    assert np.max(error)<1e-28 and np.linalg.norm(diff-2*np.rint(diff/2))<1e-13
    assert subspace_residual(np.array([[1.,0,0],[-2.,0,0]]),1)==0.
    assert abs(subspace_residual(np.eye(3),1)-np.sqrt(2/3))<2e-15
    assert abs(subspace_residual(np.eye(3),2)-np.sqrt(1/3))<2e-15
    exact=run((8,4,0,0,0,4,True,False),out)
    assert exact['status']=='reached' and exact['last'][0]<1e-13 and abs(exact['last'][1]-1)<1e-13
    (out/'controls.txt').write_text('Known pass: translated checkerboard centered RMS=0 and diagonal intensity=1; translated planted quartet retains 01/23 with both midpoint displacements=.25; planted fixed inversion maps both pairs through a cube face; line residual matches collinear and isotropic vectors; static checkerboard under finite coasting preparation stays still through t4.\n')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('group',choices=['control','main','long','select','formation','describe','alignment','persistent'])
    parser.add_argument('--workers',type=int,default=3)
    parser.add_argument('--out',type=Path,default=DEFAULT_OUT)
    args=parser.parse_args()
    args.out.mkdir(parents=True,exist_ok=True)
    if args.group=='control':
        controls(args.out)
    elif args.group=='describe':
        fresh_summary(args.out)
        if (args.out/'persistent.json').exists(): late_geometry(args.out)
    else:
        if not (args.out/'controls.txt').is_file(): raise RuntimeError('Record controls before target runs')
        with ThreadPoolExecutor(args.workers) as pool:
            results=list(pool.map(lambda spec:run(spec,args.out),cases(args.group)))
        (args.out/(args.group+'.json')).write_text(json.dumps(results,indent=2)+'\n')
