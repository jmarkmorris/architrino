"""Prepare and compare deterministic capture-map cases without turning a finite horizon into a fate."""
import argparse
import csv
from pathlib import Path
import numpy as np


def classification(row):
    if row['status']!='horizon':return row['status'].split(':')[0]
    both=float(row['both_time'])>=0
    if both and int(row['co_turns'])>=3 and float(row['frozen_energy'])<0 and float(row['frozen_margin'])>.015:
        return 'bounded-signature'
    if both:return 'co-directed'
    return 'other-horizon'


def read(file):
    with file.open() as inp:return list(csv.DictReader(inp))


def grid():
    gaps=np.unique(np.r_[np.geomspace(.1,48.,73),np.linspace(1.75,8.,51),[2.7,4.,6.,10.,20.]])
    speeds=np.unique(np.round(np.r_[np.arange(0,.81,.05),np.arange(.81,.946,.005),
                                    np.arange(.947,.9991,.002),[.95,.98,.995]],6))
    return [(d,v,v) for v in speeds for d in gaps]


def unequal():
    from scipy.stats import qmc
    unit=qmc.Sobol(3,scramble=True,seed=883127).random_base2(15)
    cases=[(.08*(600.**x),1.998*y-.999,1.998*z-.999) for x,y,z in unit]
    for gap in np.geomspace(.125,48,51):
        for v in np.unique(np.r_[np.linspace(-.99,.99,81),[-.999,.999]]):
            cases.extend([(gap,0.,v),(gap,v,0.)])
    return sorted(set(cases))


def long_approach():
    # The larger gaps require longer flights to the first wake event. Their
    # finite-turn classification is kept separate from equal-horizon maps.
    speeds=np.unique(np.r_[np.arange(.77,.929,.0025),.85,.875,.90,.925])
    return [(d,float(v),float(v)) for d in [4.,6.,8.,12.,16.,24.,32.,48.,64.,96.,128.] for v in speeds]


def boundary(rows):
    bykey={(float(r['gap']),float(r['vl'])):r for r in rows}
    gaps=sorted({g for g,v in bykey});vel=sorted({v for g,v in bykey})
    selected=set()
    for (g,v),r in bykey.items():
        i=gaps.index(g);j=vel.index(v);label=classification(r)
        if label=='bounded-signature' and (i%6==0 and j%4==0): selected.add((g,v,v))
        for ii,jj in [(i+1,j),(i,j+1)]:
            if ii>=len(gaps) or jj>=len(vel):continue
            g2,v2=gaps[ii],vel[jj];r2=bykey.get((g2,v2))
            if not r2:continue
            c=classification(r2)
            if label!=c and 'bounded-signature' in (c,label):
                selected.update([(g,v,v),(g2,v2,v2),((g+g2)/2,(v+v2)/2,(v+v2)/2)])
    selected.add((6.,.995,.995))
    return sorted(selected)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--grid',action='store_true');p.add_argument('--controls',action='store_true')
    p.add_argument('--long',action='store_true');p.add_argument('--unequal',action='store_true');p.add_argument('--boundary',type=Path);p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:
        known=dict(status='horizon',both_time='9',co_turns='7',frozen_energy='-.2',frozen_margin='.7')
        assert classification(known)=='bounded-signature' and classification(known|{'frozen_energy':'.01'})=='co-directed'
        assert classification(known|{'status':'downward_wake'})=='downward_wake'
        print('Finite-turn classification distinguishes positive well energy and a downward chart stop');return
    raw=boundary(read(a.boundary)) if a.boundary else unequal() if a.unequal else long_approach() if a.long else grid()
    with a.out.open('x') as out:
        writer=csv.writer(out);writer.writerow(['gap','vl','vr']);writer.writerows(raw)
    print(len(raw),'prepared cases')


if __name__=='__main__':main()
