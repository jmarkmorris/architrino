"""Arb meridional trapping and a separate EOM comparison for concentric free orbits."""
import argparse
import json
from pathlib import Path
import runpy
import subprocess

from flint import arb,ctx
import numpy as np
from scipy.integrate import solve_ivp

ROOT=Path(__file__).resolve().parents[2]
sat=runpy.run_path(str(ROOT/'scripts/braid-program/smooth_superwake_flight_20261123/satellites.py'))
bilayer=runpy.run_path(str(ROOT/'scripts/lattice-research/smooth-moving-bilayer.py'))
eom=runpy.run_path(str(ROOT/'scripts/braid-program/smooth-collection-eom.py'))
ctx.prec=192
RATIOS=['2.998','2.99','2.97','2.94']
RADIUS=arb('.002')
KICK=arb('.00002')


def circle(s):
    # U=2, c_f=K=1. s is the long/short age ratio.
    s=arb(s);k=arb(3)/4;b=arb(5)/4
    d=k*(s+1);quotient=s*(b*s-k)/(k*s-b)
    c=quotient**(arb(2)/3)
    t=((c-1)/(s*s-c)).sqrt()
    return t*d,t*(3*s-d*d).sqrt(),(4/(3*(b*s-k)*(1+t*t)**arb('1.5'))).sqrt()


def stiffness(D,rho,L,r):
    # Effective meridional Hessian on a square containing the trapping disc.
    # The wave-age Hessian and the angular-momentum term have distinct origins.
    lower=arb(100)
    for i in range(8):
        for j in range(8):
            shifts=[r*(arb(n)/4-1).union(arb(n+1)/4-1) for n in [i,j]]
            x,y=D+shifts[0],rho+shifts[1]
            h=bilayer['tensor']([x,y,arb(0)],[(0,0)])
            a,b,c=h[0][0],h[0][1],h[1][1]+3*L*L/y**4
            # Sylvester's criterion for H - lambda I. A common positive
            # lower bound det(H)/tr(H) follows for each positive definite H.
            determinant=a*c-b*b
            assert a>0 and determinant>0
            lower=min(lower,(determinant/(a+c)).lower())
    return lower


def certificate():
    result=[]
    for s in RATIOS:
        D,rho,w=circle(s)
        u=rho*w
        L=rho*(u+(-KICK).union(KICK))
        slope=2*w*KICK+KICK*KICK/rho
        m=stiffness(D,rho,L,RADIUS)
        # Initial positions at the ring centerline and arbitrary 3-D kicks.
        barrier=m*RADIUS**2/2-slope*RADIUS
        assert barrier>KICK**2/2
        max_meridional=(KICK**2+2*slope*RADIUS).sqrt()
        assert max_meridional<arb('.001') and D-RADIUS>arb(3).sqrt()*(rho+RADIUS)
        result.append(dict(s=s,D=D,rho=rho,omega=w,stiffness=m,barrier=barrier,
                           maximum_meridional_speed=max_meridional,initial_transverse_speed=u+KICK))
    margins=[]
    for i,a in enumerate(result):
        for b in result[:i]:
            time_bound=(abs(a['D']-b['D'])+2*RADIUS)/(1-KICK)
            radial_gap=abs(a['rho']-b['rho'])-2*RADIUS
            v=max(a['initial_transverse_speed'],b['initial_transverse_speed'])
            margin=radial_gap-(1+v)*time_bound
            assert margin>0
            margins.append(str(margin))
    return dict(rings=[{k:str(v) for k,v in z.items()} for z in result],
                radius=str(RADIUS),velocity_perturbation=str(KICK),all_pair_chord_margins=margins)


def controls():
    sat['test']()
    D,rho,w=circle('2.7')
    assert abs(float(D)-2.9841701920)<1e-9 and abs(float(rho)-.6795963510)<1e-10
    mirror=bilayer['potential']([D,rho,0],[0,1,0],[(0,0)])[1]
    assert mirror.overlaps(rho*w*w)
    # Direct diagonal Hessian at the axial equilibrium, zero angular momentum.
    D=arb('2.5311721660081');r=arb('0.00000001')
    h=bilayer['tensor']([D,r,arb(0)],[(0,0)])
    lower=stiffness(D,r,arb(0),arb('0.0000000001'))
    assert lower>0 and lower<h[0][0] and lower<h[1][1]
    print('Two known causal ages, independent radial circular balance, and positive axial well control passed.')


def trajectory(step,end,binary,seed,output):
    rng=np.random.default_rng(seed)
    initial=[[0.,0.,0.]];velocities=[[2.,0.,0.]];rel=[]
    for i,s in enumerate(RATIOS):
        D,rho,w=[float(z) for z in circle(s)]
        angle=rng.uniform(-np.pi,np.pi);ca,sa=np.cos(angle),np.sin(angle)
        kick=rng.normal(size=3);kick*=float(KICK)*.95/np.linalg.norm(kick)
        x=np.array([-D,rho*ca,rho*sa])
        v=np.array([0.,-rho*w*sa,rho*w*ca])+kick
        initial.append(x.tolist());velocities.append((v+[2,0,0]).tolist());rel.append(np.r_[x,v])
    req=eom['make_request'](initial,velocities,[1,-1,-1,-1,-1],16,end,step,1e-10)
    # Exact decimal starts with affine histories reaching the intended binary64
    # initial samples to their usual rounding precision.
    def invoke(message):
        response=subprocess.run([binary,'eom-v2'],input=json.dumps(message),
                                check=True,text=True,capture_output=True,timeout=1800)
        return json.loads(response.stdout)
    # v2 counts all accepted steps from the origin, including resumed segments.
    out=invoke(dict(operation='evolve',request=req))
    assert out.get('status') in ['completed','halted'],str(out)[:260]
    t,x,v=eom['read_states'](out,np.array(initial),np.array(velocities))
    trac=[]
    for y in rel:
        sol=solve_ivp(lambda t,z:np.r_[z[3:],sat['cone_rows'](2.,z[:3])[0]],(0,t[-1]),y,
                      t_eval=t,method='DOP853',rtol=4e-12,atol=3e-14)
        assert sol.success
        trac.append(sol.y[:3].T)
    exact=np.stack(trac,axis=1);observed=x[:,1:]-x[:,:1]
    rho=np.linalg.norm(exact[:,:,1:],axis=2)
    evr=np.linalg.norm(observed[:,:,1:],axis=2)
    rr=np.array([float(circle(s)[1]) for s in RATIOS]);dd=np.array([float(circle(s)[0]) for s in RATIOS])
    dev=lambda points,radii:np.hypot(points[:,:,0]+dd,radii-rr)
    np.savez_compressed(str(output)+'.npz',t=t,reference=exact,observed=observed)
    return dict(step=step,requested_time=end,time=float(t[-1]),halt=out.get('halt'),seed=seed,model=out['modelDigest'],status=out['status'],
                max_eom_coordinate_discrepancy=float(abs(exact-observed).max()),
                max_reference_meridional_deviation=float(dev(exact,rho).max()),
                max_eom_meridional_deviation=float(dev(observed,evr).max()))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--certificate',action='store_true')
    p.add_argument('--step',type=float);p.add_argument('--end',type=float,default=48);p.add_argument('--binary',type=Path)
    p.add_argument('--seed',type=int,default=76542);p.add_argument('--out',type=Path);a=p.parse_args()
    if a.controls:controls()
    else:
        result=certificate() if a.certificate else trajectory(a.step,a.end,a.binary,a.seed,a.out)
        a.out.write_text(json.dumps(result,indent=2)+'\n')
        print('All six cross-ring chord margins passed.' if a.certificate else result,flush=True)
