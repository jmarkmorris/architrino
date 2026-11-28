"""Summarize independent membership episodes and check candidate relative phase returns."""
import argparse
import json
from pathlib import Path

import numpy as np

BASE=Path('.local-data/smooth-six-hour/periodic-cube-many')
GROUPS=BASE/'groups'
NULL=('actual','ballistic','translate0','translate1','translate2','translate3')


def phase(t,x,v,length,unit):
    # Choose one member image per launch, then retain that same lift continuously.
    x=x-length*np.rint((x[0]-x[0,0])/length)[None,:,:]
    x=x-x.mean(axis=1,keepdims=True)
    v=v-v.mean(axis=1,keepdims=True)
    closest=None
    for i in range(len(t)):
        dr=np.sqrt(np.mean(np.sum((x[i:]-x[i])**2,axis=-1),axis=1))/unit
        dv=np.sqrt(np.mean(np.sum((v[i:]-v[i])**2,axis=-1),axis=1))
        excursion=np.maximum.accumulate(dr)
        candidates=np.flatnonzero((t[i:]-t[i]>=unit-1e-10)&(excursion>=.15))
        for j in candidates:
            value=max(dr[j],dv[j])
            if closest is None or value<closest[0]:
                closest=(value,dict(t=[float(t[i]),float(t[i+j])],position=float(dr[j]),velocity=float(dv[j]),excursion=float(excursion[j]),near=bool(value<.05)))
    return closest[1] if closest else None


def phase_control():
    t=np.arange(0,2.01,.0625)
    offsets=np.array([[-1.,0,0],[1,0,0],[0,0,0]])
    amp=np.sin(2*np.pi*t)
    x=2*t[:,None,None]+amp[:,None,None]*offsets
    v=2+2*np.pi*np.cos(2*np.pi*t[:,None,None])*offsets
    assert phase(t,x,v,10.,1)['near']
    ramp=t[:,None,None]*offsets
    assert not phase(t,ramp,np.broadcast_to(offsets,ramp.shape),10.,1)['near']
    assert phase(t,x*0,v*0,10.,1) is None


def cohort(d):
    if d['id'].startswith('many-'):return 'dense-'+str(d['n'])
    name=d['id'].split('-N')[0]
    return name+('-prospective' if d['seed']>=210 else '-first')


def summarize():
    grouped={};phase_records=[]
    for path in sorted(GROUPS.glob('*-summary.json')):
        if not path.name.startswith(('many-','dilute-','stratified-')) or '-fine-' in path.name or '-h128-' in path.name:continue
        row=json.loads(path.read_text());key=cohort(row);dense=key.startswith('dense')
        kind='primary' if dense else 'local';unit=row['spacing'] if dense else 1.
        group=grouped.setdefault(key,dict(runs=0,runs_one=0,runs_two=0,incident_one=0,incident_two=0,
            same_sites={name:[0,0,0] for name in ('permutation0','permutation1','permutation2','permutation3')},positive_sizes={},turns=0,repeated_minima=0,phase_testable=0,phase_return=0,
            controls={n:[0,0,0] for n in NULL},binary_controls={n:[0,0,0] for n in NULL}))
        group['runs']+=1;group['runs_one']+=row['through']>=unit;group['runs_two']+=row['through']>=2*unit
        for name in NULL:
            counts=row['counts'][name][kind]
            for j,k in enumerate(['new_any','new_one_unit','new_persistent']):group['controls'][name][j]+=counts[k]
        sitefile=GROUPS/'site-null'/path.name
        if sitefile.exists():
            sites=json.loads(sitefile.read_text())
            for name,counts in sites['counts'].items():
                for j,k in enumerate(['new_any','new_one_unit','new_persistent']):group['same_sites'][name][j]+=counts[kind][k]
        paired_file=GROUPS/'quartets'/path.name
        if paired_file.exists():
            paired=json.loads(paired_file.read_text())
            for name in NULL:
                for j,k in enumerate(['new_any','new_one_unit','new_persistent']):group['binary_controls'][name][j]+=paired['counts'][name]['paired'][k]
        data=json.loads((GROUPS/(row['id']+'-actual.json')).read_text())[kind]
        new=[q for q in data if q['formation']=='new']
        for count,m in [(1,'incident_one'),(2,'incident_two')]:
            group[m]+=len({tuple(q['ids']) for q in new if row['through']-q['t'][0]>=count*unit})
        for size in {len(q['ids']) for q in new}:
            group['positive_sizes'][size]=group['positive_sizes'].get(size,0)+len({tuple(q['ids']) for q in new if len(q['ids'])==size})
        group['turns']+=len({tuple(q['ids']) for q in new if q['gyration_minima']})
        group['repeated_minima']+=len({tuple(q['ids']) for q in new if len(q['gyration_minima'])>=2})
        long=[q for q in new if q['duration_time']>=unit and q['samples']>=4]
        if not long:continue
        source=BASE/('main' if dense else 'dilute')/(row['id']+'.csv')
        m=np.loadtxt(source,delimiter=',',skiprows=1,usecols=(0,3,4,5,6,7,8)).reshape(-1,row['n'],7)
        for q in long:
            choose=(m[:,0,0]>=q['t'][0])&(m[:,0,0]<=q['t'][1])
            z=m[choose][:,q['ids']]
            result=phase(z[:,0,0],z[:,:,1:4],z[:,:,4:7],row['length'],unit)
            group['phase_testable']+=result is not None
            group['phase_return']+=bool(result and result['near'])
            phase_records.append(dict(id=row['id'],ids=q['ids'],interval=q['t'],phase=result))
    return grouped,phase_records


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--control',action='store_true')
    args=p.parse_args()
    if args.control:
        phase_control()
        (GROUPS/'phase-control.txt').write_text('Known harmonic return across a box, expanding group and stationary group classified correctly.\n')
    else:
        if not (GROUPS/'phase-control.txt').exists():raise ValueError('Run phase control first')
        result,records=summarize()
        (GROUPS/'cohort-summary.json').write_text(json.dumps(result,indent=2)+'\n')
        (GROUPS/'relative-state.json').write_text(json.dumps(records,indent=2)+'\n')
        print(json.dumps(result))
