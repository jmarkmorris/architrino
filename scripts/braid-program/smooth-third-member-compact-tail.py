"""Validate the incoming scattering tail and bound the compact captured orbit."""
import argparse
import json
from pathlib import Path
import runpy
from flint import arb,ctx
from scipy.integrate import solve_ivp
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
tail=runpy.run_path(str(ROOT/'scripts/collinear-research/smooth-skew-triad-incoming-tail.py'))
iv=tail['iv'];field=tail['fields']
paths=runpy.run_path(str(Path(__file__).with_name('smooth-third-member-path.py')))


def certificate(entry,order):
    r=[arb(v) for v in entry['state']];t=arb(0)
    y=[-r[1],r[2],r[3],r[4],-r[5],-r[6]]
    discr_min=arb(100)
    for end,h0 in [(8,1/512),(16,1/128),(32,1/32),(128,1/8),(512,1/2),(2048,2),(8192,8),(32768,16),(131072,64)]:
        step=arb(h0)
        for j in range(round((end-float(t))/h0)):
            y,box,_,_=iv.validated_step(field,t,y,step,order,pad_floor=arb('.0000001'))
            disc=box[0]**2-8*(iv.square(box[1])+iv.square(box[2]))
            assert box[0]>0 and disc>0 and 3+box[3]>1
            discr_min=min(discr_min,disc.lower())
            t+=step
        D,Y,Z,vD,vY,vZ=y
        # The two individual acceleration magnitudes sum to less than
        # 6/(D² sqrt(1-8b²)) in the cone rho<bD.
        slope=arb(1)/4
        speed=arb('.08')
        impulse=6/(D*speed*(1-8*slope*slope).sqrt())
        if (slope*D>iv.norm([Y,Z]) and vD-impulse>speed and
                iv.norm([vY,vZ])+impulse<slope*speed and 3+vD-impulse>1):
            break
    else:raise ValueError('inconclusive infinite tail')
    state=[arb(v) for v in entry['release_ball']];angular=state[2]*state[6]-state[3]*state[5]
    assert abs(angular)>0
    # At fixed lag the axis is the potential minimum. Its value at D=40
    # exceeds -1/20 and it increases thereafter (single axial minimum).
    d=arb(40);V=2/(4+d*d).sqrt()-4/(16+d*d).sqrt();assert V>-arb(1)/20
    return dict(incoming_horizon=float(t),incoming_lag=str(y[0]),incoming_impulse=str(impulse.upper()),
                minimum_discriminant=str(discr_min),outgoing_angular_momentum=str(angular),
                all_time_outgoing_gap_upper=str((3*d/arb(8).sqrt()).upper()))


def sampled(entry):
    z=np.array([float(arb(x)) for x in entry['release_ball']])[1:]
    sol=solve_ivp(paths['a_only'],(0,3000),z,rtol=2e-12,atol=1e-13,method='DOP853',dense_output=True)
    assert sol.success
    t=np.unique(np.r_[sol.t,np.linspace(0,3000,30001)])
    q=sol.sol(t)[:3];gap=np.linalg.norm(q,axis=0);phi=np.unwrap(np.arctan2(q[2],q[1]))
    return dict(end=3000,gap=[gap.min(),gap.max()],turns=(phi[-1]-phi[0])/(2*np.pi))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--entry',type=Path)
    p.add_argument('--order',type=int,default=12);p.add_argument('--out',type=Path);a=p.parse_args()
    ctx.prec=192;ctx.cap=a.order+2
    if a.controls:tail['control']()
    else:
        entry=json.loads(a.entry.read_text());result=certificate(entry,a.order)
        result['direct_path']=sampled(entry);a.out.write_text(json.dumps(result,indent=2)+'\n');print(result)
