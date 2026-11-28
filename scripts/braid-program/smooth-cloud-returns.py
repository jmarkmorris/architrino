"""Repeated independent pair gap extrema and isolation in the latter half of a release.

The loose gap limit covers the known finite-amplitude translating breather.
This is a screen for finite residence with oscillation; infinite capture requires a proof.
"""
import argparse
from collections import Counter
import json
from pathlib import Path
import numpy as np
from scipy.signal import find_peaks


def candidates(t,x,q,limit=8.):
    late=t>=t[-1]/2
    d=np.linalg.norm(x[:,:,None]-x[:,None,:],axis=-1)
    n=len(q);found=[]
    for i in range(n):
        for j in range(i):
            if q[i]==q[j]:continue
            others=list(set(range(n))-{i,j})
            s=d[late,i,j]
            if len(s)<3 or max(s)>=limit:continue
            w=d[late][:,[i,j]][:,:,others].min(axis=(1,2)) if others else np.full(len(s),np.inf)
            if not np.all(2*s<w):continue
            # Demand a stable physical amplitude threshold, not numerical wiggles.
            prom=max(.01,.02*np.median(s))
            tops=find_peaks(s,prominence=prom)[0]
            bottoms=find_peaks(-s,prominence=prom)[0]
            found.append(dict(members=[j,i],max_gap=float(max(s)),min_gap=float(min(s)),release_gap=float(d[0,i,j]),
                              maxima=t[late][tops].tolist(),minima=t[late][bottoms].tolist(),prominence=prom,
                              isolated_ratio=float(max(s/w))))
    return found


def controls():
    t=np.arange(1025)/16;g=2+.25*np.cos(np.pi*t/4)
    x=np.zeros((len(t),4,3));x[:,0,0]=t;x[:,1,0]=t+g;x[:,2,0]=50+t;x[:,3,0]=t+65
    good=candidates(t,x,[1,-1,1,-1])
    assert len(good)==1 and len(good[0]['maxima'])==3 and len(good[0]['minima'])==4
    assert good[0]['maxima']==[40,48,56]
    assert not candidates(t,x,[1,1,-1,-1])
    print('Isolated analytic pair, three peak times, four troughs and polarity control passed.')


def main(a):
    cases=[]
    for d in a.directories:
        for f in sorted(d.glob('run-*.json')):
            r=json.loads(f.read_text());s=r['spec']
            if s['family']=='train':continue
            case=dict(name=f.stem,cohort=d.name,spec=s,status=r['status'],candidates=[])
            data=f.with_suffix('.npz')
            if case['status']=='error' and (d/('replay-'+f.stem+'.npz')).is_file():
                data=d/('replay-'+f.stem+'.npz')
                replay=json.loads((d/'solver-crosscheck.json').read_text())['recovered_surveys']
                case['status']=next(x['new_status'] for x in replay if x['spec']==s)
            if case['status']=='completed':
                with np.load(data) as p:
                    q=np.where(np.arange(s['n'])%2==0,1,-1)
                    case['candidates']=candidates(p['t'],p['x'],q)
            cases.append(case)
    a.out.write_text(json.dumps(cases,indent=2)+'\n')
    groups={}
    for r in cases:
        s=r['spec'];group=(r['cohort'],s['step'],s['end'],s.get('drift',0))
        c=groups.setdefault(group,Counter());c[r['status']]+=1
        c['isolated']+=bool(r['candidates']);c['two-peaks']+=any(len(z['maxima'])>=2 and len(z['minima'])>=2 for z in r['candidates'])
    for k,v in sorted(groups.items()):print(k,dict(v))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--directories',type=Path,nargs='+');p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:controls()
    else:main(a)
