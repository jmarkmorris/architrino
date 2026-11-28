"""Outward-rounded two-pair spatial tail with four stationary, signed ancient sites."""
import argparse
import csv
import json
import math
from pathlib import Path
import runpy

from flint import arb as A, ctx

ROOT=Path(__file__).resolve().parents[2]
common=runpy.run_path(str(ROOT/'reference/priorities/master-equation-closure/collinear-research/evidence/smooth-reception-spatial-tail-enclosure.py'))
dot,norm,minus,state,potential,bounds=[common[k] for k in ('dot','norm','minus','state','potential','bounds')]
ctx.prec=128
PEAK=2/(3*A(3).sqrt())
ZERO=A(0)


def positions(pars):
    gap,sep,angle,x,y,z=map(A,pars[:6])
    si,co=angle.sin_cos()
    return [[ZERO]*3,[gap,ZERO,ZERO],[gap+sep*co,sep*si,ZERO],[x,y,z]]


def tube(x,r):
    return [A(v)+A(0,r) for v in x]


def neutral_constants(sites):
    center=[sum(p[k] for p in sites)/len(sites) for k in range(3)]
    offsets=[norm(minus(p,center)) for p in sites]
    return center, max(a.upper() for a in offsets), sum(a.upper() for a in offsets)


def core(x,v,axis,leader,trailer,t,sites,m,u0,u1):
    e,j,speed,_,_=state(x[leader],v[leader],x[trailer],v[trailer])
    center,rad,S=neutral_constants(sites)
    Q=(1+u1)*(1/m**2-1).sqrt()
    M=Q/(u0-1)
    Z=dot(minus(x[leader],center),axis)-rad
    Zb=Z-u1*M
    if not (Z>Q and Zb>0):raise ValueError('insufficient clearance')
    iu=S/(u0*Z**2)
    ib=S/(u0*Zb**2)
    io=iu+S/(u0*(Z-Q)**2)
    lmax=2*S/Zb**3
    a,b=(u0-1)**(A(2)/3),(u0+1)**(A(2)/3)
    vmin,_,_=potential(u0,(a*b*(a+b)).sqrt(),ZERO)
    P=(2*(-m-vmin)).sqrt()
    jac0=(u0**2-1)*(1-(-m/PEAK).exp())/2;jac=jac0*A('.875')
    n=1+u1/jac;eps=M*lmax
    if not (jac0-eps*(1+u1*n/2)>jac and u0**2-1-(Q+u1*M)*lmax>0):
        raise ValueError('two simple young roots')
    # Deliberately keep absolute curvature and angular bounds. A signed old
    # field can have a larger transverse fraction than its individual rows.
    cf=PEAK*(1/jac**2+n/(2*jac)+(1+u1*n/2+eps/(2*jac))/jac**2)
    ie=P*(io+2*cf*ib)+2*PEAK*iu/jac0
    ij=Q*(PEAK*ib/jac+io+P*iu/u0)
    ef=e+A(0,ie.abs_upper());jf=j+A(0,ij.abs_upper());uf=speed+A(0,iu.abs_upper())
    if not (ef<-m and dot(v[leader],axis)-iu>u0 and speed+iu<u1 and u0-P>1):
        raise ValueError('energy or speed bootstrap')
    trials=[]
    for d in [2,2.5,3,3.5,4,5]:
        for r in [.125,.25,.375,.5,.75]:
            if d*d-(uf**2-1)*r*r>0:
                val,_,_=potential(uf,A(d),A(r)**2)
                trials.append((val+jf**2/(2*A(r)**2)).upper())
    radial=ef.lower()-min(trials)
    if not (jf.abs_lower()>0 and radial>0):
        raise ValueError(f'angular or circular barrier: J={jf}, radial={radial}')
    return dict(leader=leader,trailer=trailer,axis=axis,M=M,P=P,Q=Q,iu=iu,
                E=ef,J=jf,U=uf,radial=radial,energy_drift=ie,angular_drift=ij,
                terminal_gap=dot(minus(x[leader],x[trailer]),axis),u0=u0,u1=u1)


def check(record):
    t=A(record['time']);blend=A(record['coast_duration'])
    xx=record['positions'];vv=record['velocities']
    x=[tube(p,A(record['position_radius'])) for p in xx]
    v=[tube(p,A(record['velocity_radius'])) for p in vv]
    sites=positions(record['preparation'])
    signs=record['preparation'][-1]
    if len(signs)!=4 or signs.count('+')!=2:raise ValueError('four neutral stationary sites')
    pairs=[]
    for ls,ts,m,u0,u1 in record['pairs']:
        if signs[ls]==signs[ts]:raise ValueError('opposite pair required')
        raw=[A(z) for z in vv[ls]];axis=[z/norm(raw) for z in raw]
        pairs.append(core(x,v,axis,ls,ts,t,sites,A(m),A(u0),A(u1)))
    if len({i for p in pairs for i in [p['leader'],p['trailer']]})!=4:
        raise ValueError('pair assignment')
    # 0..1 ramps to w, an intermediate coast at w is followed by a unit
    # ramp from w to terminal v, then an affine coast of length blend.
    bridge=[[(xxi-pp-(blend+A('.5'))*vi)/(t-blend-1) for xxi,pp,vi in zip(z,p,b)]
            for z,p,b in zip(x,sites,v)]
    for p,other in [pairs,pairs[::-1]]:
        axis=p['axis'];i=p['leader'];j=p['trailer']
        if not (p['M']<blend and t>blend+2 and p['terminal_gap']>0):
            raise ValueError('coast buffer')
        if not all(dot(vel,axis)>1 for k in [i,j] for vel in [v[k],bridge[k]]):
            raise ValueError('prepared outgoing speeds')
        if not all(dot(vel,axis)<1 for k in [other['leader'],other['trailer']] for vel in [v[k],bridge[k]]):
            raise ValueError('prepared cross-pair fronts')
        if not (dot(v[other['leader']],axis)+other['iu']+other['P']<1):
            raise ValueError('future cross-pair fronts')
        early=max((dot(site,axis)+norm(w)).upper() for site,w in zip(sites,bridge))
        if not (min((dot(x[k],axis)-t).lower() for k in [i,j])-(p['u1']-1)*p['M']>early):
            raise ValueError('clearance of first unit and stationary endpoints')
        p['cross_front_speed']=dot(v[other['leader']],axis)+other['iu']+other['P']
    return [{k:bounds(z) if isinstance(z,A) else z for k,z in row.items() if k not in ['axis']} for row in pairs]


def known():
    sites=[[ZERO]*3]*4
    _,rad,S=neutral_constants(sites)
    assert rad==0 and S==0
    # Signed old field for collinear sites +/-1 and +/-2 has zero monopole
    # and zero dipole. Its acceleration is below the general neutral bound.
    sites=[[A(j),ZERO,ZERO] for j in [-2,-1,1,2]]
    center,rad,S=neutral_constants(sites)
    assert norm(center)==0 and rad==2 and S==6
    for x in [7,10,21]:
        def f(r):return r/(1+r*r)**A('1.5')
        old=sum(s*f(A(x)-p[0]) for s,p in zip([1,-1,-1,1],sites))
        assert old.abs_upper()<2*S/(x-rad)**3
    e,j,u,s,l=state([ZERO]*3,[A(2),ZERO,ZERO],[-A(3),A(1),ZERO],[A(2),ZERO,A('.5')])
    assert j.contains(A('.5')) and s.overlaps((6-A(6).sqrt())/3) and l.overlaps((6+A(6).sqrt())/3)
    print('Neutral old-field, exact oblique ages and angular projection passed',flush=True)


def from_trace(csvfile, pars, pair_ids, radius):
    with csvfile.open() as handle:
        lines=csv.reader(handle)
        next(lines)
        for row in lines:pass
    t=row[0];z=[row[1+6*j:7+6*j] for j in range(4)];xx=[y[:3] for y in z];vv=[y[3:] for y in z]
    x=[[A(q) for q in r] for r in xx];v=[[A(q) for q in r] for r in vv]
    pairs=[]
    for i,j in pair_ids:
        e,_,u,_,_=state(x[i],v[i],x[j],v[j])
        pairs.append([i,j,str(math.floor(-float(e)*.83*10000)/10000),
                      str(math.floor((float(u)-.045)*1000)/1000),str(math.ceil((float(u)+.045)*1000)/1000)])
    return dict(time=t,coast_duration='32',position_radius=radius,velocity_radius=radius,
                preparation=[str(x) for x in pars],positions=xx,velocities=vv,pairs=pairs)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true');p.add_argument('--prepared',type=Path)
    p.add_argument('--trace',type=Path);p.add_argument('--cases',type=Path);p.add_argument('--case',type=int,default=0)
    p.add_argument('--pairs',default='0,3;1,2');p.add_argument('--radius',default='0.00000001')
    p.add_argument('--save',type=Path);a=p.parse_args()
    if a.controls:
        known()
    else:
        record=json.loads(a.prepared.read_text()) if a.prepared else from_trace(a.trace,json.loads(a.cases.read_text())[a.case],
                   [tuple(map(int,s.split(','))) for s in a.pairs.split(';')],a.radius)
        result=check(record)
        if a.save:
            with a.save.open('x') as out:print(json.dumps(record,indent=2),file=out)
        print(json.dumps(result,indent=2))
