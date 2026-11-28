"""Recompute matched-window metrics independently from retained Cartesian positions."""
import collections
import itertools
import json
import numpy as np
from prepare import DATA,MATCH


def analyse(tt,x,r):
    d=np.linalg.norm(x[:,:,None,:]-x[:,None,:,:],axis=-1)/r
    costs=np.array([np.sum(d[:,[0,2,4],p]**2,axis=1)for p in MATCH]).T
    m=np.argmin(costs,axis=1)
    chosen=int(m[0]);clear=0;changes=0
    first=None;initial_clear=None
    tight=[];tight3=[];threecompact=[]
    for k in range(len(tt)):
        if costs[k,chosen]>1.05*costs[k,m[k]]+1e-12:
            chosen=int(m[k]);changes+=1
            if first is None:first=float(tt[k])
        so=np.sort(costs[k])
        reliable=so[1]>1.05*so[0]+1e-12
        if reliable:
            clear+=1
            if initial_clear is None:initial_clear=float(tt[k])
        isolated=0;compact=0
        for i,j in zip([0,2,4],MATCH[chosen]):
            others=[l for l in range(6) if l!=i and l!=j]
            rival=min(min(d[k,i,others]),min(d[k,j,others]))
            if d[k,i,j]<.7*rival:
                isolated+=1
                if d[k,i,j]<.5:compact+=1
        tight.append(isolated);tight3.append(isolated==3);threecompact.append(compact==3)
    return dict(switches=changes,first_clear=initial_clear,first_switch=first,clear_fraction=clear/len(tt),
                isolated=np.mean(tight),three=np.mean(tight3),three_compact=np.mean(threecompact))


def controls():
    a=np.arange(3)*2*np.pi/3
    u=np.stack((np.cos(a),np.sin(a),np.zeros(3)),axis=-1)
    v=np.stack((np.cos(a+.04),np.sin(a+.04),np.zeros(3)),axis=-1)
    x=np.stack((u,v),axis=1).reshape(1,6,3)
    r=analyse([0],x,1)
    assert r['three_compact']==1 and r['clear_fraction']==1
    x1=x.copy();x1[0,[1,3]]=x1[0,[3,1]]
    r=analyse([0,1],np.concatenate((x,x1)),1)
    assert r['switches']==1 and r['first_switch']==1
    print('All-member between-pair isolation, stable assignments, and reassignment controls passed.',flush=True)


def main():
    controls()
    d=DATA/'independent';groups=collections.defaultdict(dict)
    for f in sorted(d.glob('*.json')):
        a=json.loads(f.read_text())
        key=(a['kind'],a['radius'],a['speed'],a['seed']);groups[key][a['surface']]=(a,f.with_suffix('.npz'))
    rows=[]
    for key,pair in groups.items():
        end=min(a['pre95'] for a,_ in pair.values())
        for m,(a,p) in pair.items():
            with np.load(p) as g:
                keep=g['time']<=end+1e-12
                t=g['time'][keep];x=g['x'][keep]
                rec=analyse(t,x,a['radius'])
            rows.append(dict(kind=key[0],radius=key[1],speed=key[2],seed=key[3],surface=m,
                             common_end=end,**rec))
    (DATA/'matched-window.json').write_text(json.dumps(rows,indent=1))
    print('Computed',len(rows),'matched-horizon identifications.',flush=True)
if __name__=='__main__':main()
