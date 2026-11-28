"""Late isolated opposite neighbors in unconstrained EOM releases, with censoring.

A candidate must remain its mutual nearest neighbor, spend the specified time
within one weakening length, and be twice as close as any outside member.
Two thresholds are also reported separately to make sensitivity visible.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import numpy as np

def describe(t,x,q):
    late=t>=t[-1]/2
    d=np.linalg.norm(x[:,:,None]-x[:,None,:],axis=-1)
    n=len(q)
    out=[]
    for i in range(n):
        for j in range(i):
            if q[i]*q[j]>0:continue
            rest=list(set(range(n))-{i,j})
            inside=d[:,i,j];outside=np.min(d[:,[i,j]][:,:,rest],axis=(1,2)) if rest else np.full_like(inside,np.inf)
            sep=inside[late];ext=outside[late]
            candidate=bool(np.all(sep<1) and np.all(2*sep<ext))
            close=np.mean((sep<1)&(2*sep<ext))
            if close>0 or candidate:
                out.append(dict(members=[j,i],candidate=candidate,fraction=float(close),start_gap=float(inside[0]),
                            end_gap=float(inside[-1]),late_max_gap=float(sep.max()),late_min_gap=float(sep.min()),
                            max_external_ratio=float(np.max(sep/np.maximum(1e-80,ext)))))
    return out


def controls():
    t=np.arange(41)/4
    p=np.zeros((len(t),4,3));p[:,1,1]=.2;p[:,2:,0]=10;p[:,3,1]=.2+t*.2
    got=describe(t,p,[1,-1,1,-1])
    assert [r['members'] for r in got if r['candidate']]==[[0,1]]
    p[:,:,0]+=2*t[:,None]
    assert [r['members'] for r in describe(t,p,[1,-1,1,-1]) if r['candidate']]==[[0,1]]
    print('Known tight pair with seeded drifting neighbors and translating control passed.')


def run(a):
    samples=[]
    for path in sorted(a.root.glob('run-*.json')):
        r=json.loads(path.read_text());s=r['spec']
        if s['family']=='train':continue
        entry=dict(name=path.stem,spec=s,status=r['status'],end=r.get('reached'))
        npz=path.with_suffix('.npz')
        if npz.exists() and r['status']=='completed':
            with np.load(npz) as data: pairs=describe(data['t'],data['x'],r['polarities'])
            entry['pairs']=pairs;entry['candidates']=sum(p['candidate'] for p in pairs)
        samples.append(entry)
    a.out.write_text(json.dumps(samples,indent=2)+'\n')
    for key in sorted({(r['spec']['end'],r['spec']['step']) for r in samples}):
        part=[r for r in samples if (r['spec']['end'],r['spec']['step'])==key]
        print(key,len(part),dict(Counter(r['status'] for r in part)),sum(r.get('candidates',0)>0 for r in part),'with a tight pair')
        print(' exemplars:',[r['name'] for r in part if r.get('candidates',0)>0][:4])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--root',type=Path);p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:controls()
    else:run(a)
