"""Relax and verify the infinite moving square bilayer after a single leading vacancy."""
import argparse
from itertools import product
import json
from pathlib import Path
import runpy
import subprocess

from flint import arb
import numpy as np
from scipy.optimize import root
from scipy.integrate import solve_ivp

bilayer=runpy.run_path(str(Path(__file__).with_name('smooth-moving-bilayer.py')))
UPSTREAM=np.array(list(product(range(-6,7,2),repeat=2)),dtype=float)
OFFSETS=np.array(bilayer['OFFSETS'])


def acceleration(q, offsets):
    """Independent vector sum, in coordinates (lag, y, z)."""
    D=q[0]
    lateral=np.array(q[1:])-offsets
    delta=D*D-3*np.sum(lateral*lateral,axis=1)
    if D<=0 or min(delta)<=0: raise ValueError('outside specified arrival domain')
    h=np.sqrt(delta)
    result=np.zeros(3)
    for age in [(2*D-h)/3,(2*D+h)/3]:
        chord=np.column_stack((2*age-D,lateral))
        factor=1/(np.abs(1-2*chord[:,0]/age)*np.hypot(1,age)**3)
        result+=(chord*factor[:,None]).sum(axis=0)
    result[1:]*=-1
    return result


def controls():
    bilayer['controls']()
    for q in [[6.6,.01,.02],[6.53,-.07,.03]]:
        assert np.max(abs(acceleration(q,OFFSETS)-bilayer['vector_field'](q)))<3e-15
    print('Complete direct-row acceleration agrees with the known nine-site case.',flush=True)


def search(vacancies, spacing):
    offsets=[p for p in OFFSETS.tolist() if tuple(p) not in vacancies]
    offsets=(np.array(offsets)*spacing/2).tolist()
    def safe(q):
        try:return acceleration(q,offsets)
        except ValueError:return np.full(3,1e2)
    sol=root(safe,[3.29*spacing,0,0],tol=1e-12)
    if not sol.success or np.max(abs(safe(sol.x)))>1e-11:return None
    return sol.x,offsets


def interval_certificate(vacancies,spacing):
    result=search(vacancies,spacing)
    if result is None:raise ValueError('no approximate well')
    approximate,offsets=result
    center=[arb(f'{x:.10f}') for x in approximate]
    spread=arb('.00001')  # independent perturbation of each front coordinate
    radius=arb('.015')
    wave_margin=arb(100)
    for site in UPSTREAM.tolist():
        if tuple(site) in vacancies:continue
        y,z=[n*spacing/2 for n in site]
        actual=(abs(site[0])<=2 and abs(site[1])<=2)
        vertical=(center[0]+arb(0,radius+spread))
        side=[center[j+1]-n+arb(0,radius+spread) for j,n in enumerate([y,z])]
        disc=vertical**2-3*sum(v*v for v in side)
        if (disc if actual else -disc)>0:
            wave_margin=min(wave_margin,(disc if actual else -disc).lower())
        else:return dict(admitted=False,center=list(map(float,center)),failed_site=[y,z])
    # Every remaining site lies at least four transverse lattice spacings away
    # in one coordinate before the bounded shifts.
    assert arb(3).sqrt()*(4*spacing-max(abs(center[1]),abs(center[2]))-radius-spread)>center[0]+radius+spread
    H=[[arb(0) for _ in range(3)] for _ in range(3)];g=[arb(0)]*3
    for y,z in offsets:
        prepared=[center[0]+arb(0,spread),center[1]-y+arb(0,spread),center[2]-z+arb(0,spread)]
        this=bilayer['tensor']([v+arb(0,radius) for v in prepared],[(0,0)])
        for i in range(3):
            d=[int(k==i) for k in range(3)]
            g[i]+=bilayer['potential'](prepared,d,[(0,0)])[1]
            for j in range(3):H[i][j]+=this[i][j]
    m=min((H[i][i]-sum(abs(H[i][j]) for j in range(3) if j!=i)).lower() for i in range(3))
    gradient=sum(abs(v).upper()**2 for v in g).sqrt()
    barrier=m*radius**2/2-gradient*radius
    speed=arb('.001')
    assert m>0 and barrier>speed**2/2,(m,gradient,barrier)
    max_v=(speed**2+gradient**2/m).sqrt()
    return dict(admitted=True,center=list(map(float,center)),radius=str(radius),source_tolerance=str(spread),
                hessian_lower=str(m),gradient_upper=str(gradient.upper()),well_offset=str((gradient/m).upper()),
                barrier=str(barrier.lower()),permitted_kick=str(speed),maximum_speed=str(max_v.upper()),
                discriminant_margin=str(wave_margin),hits=2*len(offsets))


def unsettled(vacancies,spacing,initial,end):
    offsets=np.asarray(search(vacancies,spacing)[1])
    extra=np.array([np.array(site)*spacing/2 for site in UPSTREAM.tolist()
                    if tuple(site) not in vacancies and max(abs(k) for k in site)>2])
    def margin(q):
        D,Y,Z=q[:3]
        inside=D*D-3*np.sum((offsets-[Y,Z])**2,axis=1)
        outside=3*np.sum((extra-[Y,Z])**2,axis=1)-D*D
        return min(inside.min(),outside.min())
    # Stop short of the nondifferentiable front and avoid evaluating it inside an RK stage.
    def evaluate(t,q):
        if margin(q)<1e-6:raise ValueError('unresolved front approach')
        return np.r_[q[3:],acceleration(q[:3],offsets)]
    def near_front(t,q):return margin(q)-.25
    near_front.terminal=True;near_front.direction=-1
    def integrate(step):
        try:
            sol=solve_ivp(evaluate,(0,end),[*initial,0,0,0],rtol=2e-10,atol=2e-12,max_step=step,
                          events=near_front,method='DOP853')
        except ValueError:
            return None
        return dict(end=sol.t[-1],finished=bool(sol.status==0),minimum_lag=min(sol.y[0]),maximum_lag=max(sol.y[0]),
                    maximum_transverse=float(np.linalg.norm(sol.y[1:3],axis=0).max()),
                    minimum_margin=min(margin(q) for q in sol.y.T))
    return [integrate(.03125),integrate(.015625)]


def compare_eom(vacancies, center, binary, step):
    offsets=np.asarray(search(vacancies,3)[1])
    x=np.r_[np.column_stack((np.zeros(len(offsets)),offsets)),[[-center[0],*center[1:]]]]
    v=np.zeros_like(x);v[:,0]=2
    kick=np.array([.0003,.0004,-.0005])
    v[-1]+=kick*[-1,1,1]
    driver=bilayer['EOM']
    req=driver['make_request'](x,v,[1]*len(offsets)+[-1],32,8,step,1e-10)
    run=subprocess.run([binary,'eom-v2'],input=json.dumps(dict(operation='evolve',request=req)),
                       capture_output=True,text=True,check=True,timeout=600)
    response=json.loads(run.stdout)
    assert response['status']=='completed', response.get('halt',response.get('error'))
    t,points,_=driver['read_states'](response,x,v)
    received=points[:,-1,:].copy();received[:,0]=2*t-received[:,0]
    ref=solve_ivp(lambda t,q:np.r_[q[3:],acceleration(q[:3],offsets)],(0,8),[*center,*kick],
                  method='DOP853',atol=2e-14,rtol=1e-12,t_eval=t)
    assert ref.success
    return dict(step=step,model=response['modelDigest'],end=float(t[-1]),
                reference_excursion=float(np.linalg.norm(ref.y[:3].T-center,axis=1).max()),
                max_coordinate_difference=float(np.max(abs(received-ref.y[:3].T))))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--out',type=Path)
    p.add_argument('--binary',type=Path);p.add_argument('--steps',type=float,nargs='+',default=[1/16,1/32])
    p.add_argument('--end',type=float,default=64);args=p.parse_args()
    if args.controls:controls()
    else:
        rows={};positions=[]
        for name,vac in [('intact',set()),('center',{(0,0)}),('edge',{(2,0)}),('corner',{(2,2)})]:
            rows[name]=interval_certificate(vac,3)
            assert rows[name]['admitted'];positions.append(np.array(rows[name]['center']))
            if name!='intact':rows[name]['unrelaxed_reference']=unsettled(vac,3,positions[0],args.end)
            if args.binary:rows[name]['eom']=[compare_eom(vac,positions[-1],args.binary,h) for h in args.steps]
        # Pairwise chord exclusions for all receivers, every rotated defect type
        # and all future times. The affine past permits one relative-speed term.
        # Rounded printed centers are the exact decimal launch coordinates.
        D=[arb(f'{p[0]:.10f}') for p in positions]
        largest_lag=max(D)-min(D)+arb('.03')
        shifts=[sum(arb(f'{v:.10f}')**2 for v in p[1:]).sqrt() for p in positions]
        transverse=3-2*(max(shifts)+arb('.015'))
        maximum_age=largest_lag/(1-arb('.001'))
        chord=transverse-arb('.001')*maximum_age
        assert maximum_age<chord
        args.out.write_text(json.dumps(dict(rows=rows,maximum_possible_cross_age=str(maximum_age.upper()),
                   minimum_transverse_chord=str(chord.lower())),indent=2)+'\n')
        for name,row in rows.items():print(name,row['center'],row['hessian_lower'],row['barrier'],flush=True)
