"""Antipodal triple stability certificate and unconstrained histories near a fixed ring torus."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor, as_completed

import mpmath as mp
import numpy as np

from search import OUT
from separated_release import controls as release_controls, evolve

iv = mp.iv
iv.dps = 55


def axial_bounds(A,b,C):
    """Enclose both crossing frequencies and the earliest delay for each."""
    middle = 2*A + C*C
    spread = iv.sqrt(middle*middle - 4*(A*A - b*b))
    results = []
    for branch in [-1, 1]:
        y = iv.sqrt((middle + branch*spread)/2)
        angle = iv.atan2(C*y,b)
        onset = (angle + (iv.pi if branch < 0 else 0))/y
        results.append((y,onset))
    return results


def certified_parameters():
    r = iv.sqrt((2**(iv.mpf(2)/3)-1)/(4-2**(iv.mpf(2)/3)))
    delay = 2*r
    weight = lambda s: (1+s*s)**(-iv.mpf(3)/2)
    derivative = lambda s: (1-2*s*s)/(1+s*s)**(iv.mpf(5)/2)
    b = -derivative(delay)
    A = derivative(r)+b
    C = delay*weight(delay)
    crossings = axial_bounds(A,b,C)
    c = weight(delay)
    assert A.a>b.b and b.a>0 and C.a>0
    assert crossings[0][0].b**2<A.a and crossings[1][0].a**2>A.b
    assert all(onset.a>delay.b for _,onset in crossings)
    assert (c*delay**2).b<iv.pi.a/2
    return dict(r=str(r),delay=str(delay),radial_A=str(A),radial_b=str(b),radial_C=str(C),
                radial_crossings=[dict(frequency=str(y),critical_delay=str(h)) for y,h in crossings],
                transverse_contraction_phase=str(c*delay**2))


def spatial_frame():
    # Simulation x points along (u in the tilted section), z points along v.
    # The normal maps simulation y to lab (sin(alpha),0,-cos(alpha)).
    return np.array([[np.sqrt(3)/2,0.,.5],[.5,0.,-np.sqrt(3)/2],[0.,1.,0.]])


def torus_location(x, radius):
    tube=radius/2
    lab=x@spatial_frame()+np.array([0.,tube,0.])
    distance=np.hypot(np.linalg.norm(lab[...,:2],axis=-1)-radius,lab[...,2])
    return lab,abs(distance-tube)/tube


def controls():
    release_controls()
    # A=2, b=1, C=0 gives exact crossings y=1 and sqrt(3). At the
    # smaller frequency the first crossing is pi; at the larger crossing h=0.
    roots=axial_bounds(iv.mpf(2),iv.mpf(1),iv.mpf(0))
    assert 1 in roots[0][0] and 3 in roots[1][0]**2 and iv.pi in roots[0][1] and 0 in roots[1][1]
    angles=np.linspace(0,2*np.pi,360,endpoint=False)
    x=np.column_stack([np.cos(angles),np.zeros(len(angles)),np.sin(angles)])
    _,distance=torus_location(np.vstack((x,np.zeros(3))),1.)
    assert max(distance)<2e-15
    _,off=torus_location(np.array([[0.,0.,.5]]),1.)
    assert abs(off[0]-1)<1e-15
    print(json.dumps(dict(controls='pass',torus_exact_circle_and_centre=max(distance),
                          torus_known_off_surface=off[0],analytic_crossings=['1','sqrt(3)'])),flush=True)


def run(job):
    kind,eps,asym,h,phi=job
    r=np.sqrt((2**(2/3)-1)/(4-2**(2/3)))
    c=np.zeros((3,3));c[:,2]=[r,0.,-r]
    if kind=='axial':
        vector=np.array([0.,0.,1.+.2j])
    elif kind=='planar':
        vector=np.array([.50+.40j,0.,.8-.31j])
    else:
        vector=np.array([.50+.40j,-.22+.6j,.8-.31j])
    vector=vector*(eps*r/np.linalg.norm(vector))*np.exp(1j*phi)
    perturb=np.stack((vector,np.zeros(3,dtype=complex),-vector))
    perturb[1]=asym*r*np.array([.3-.2j,.2+.55j,-.21+.28j])
    stop=180. if asym else 340.
    st,t,y,d = evolve(c,np.array([1.,-1.,1.]),0.,perturb,.34,.73,h,round(stop/h),max(1,round(.05/h)),3.,0.)
    x=y[:,:,:3];v=y[:,:,3:]
    distances=np.linalg.norm(x[:,::2]-x[:,1,None],axis=-1)
    radial=np.max(abs(distances/r-1),axis=1)
    _,torus=torus_location(x,r)
    torus=np.max(torus,axis=1)
    symmetry=np.maximum(np.linalg.norm(x[:,0]+x[:,2],axis=1)/r,np.linalg.norm(x[:,1],axis=1)/r)
    speed=np.max(np.linalg.norm(v,axis=2),axis=1)
    unit=x[:,0]-x[:,1]
    unit/=np.linalg.norm(unit,axis=1)[:,None]
    tag=f'mirror-torus-{kind}-{eps}-{asym}-{h}-{phi}'
    np.savez_compressed(OUT/(tag+'.npz'),t=t,x=x,v=v,radial=radial,torus=torus,symmetry=symmetry,speed=speed)
    milestones={}
    for tc in [0,10,20,40,80,120,160,220,300,340]:
        if tc>t[-1]+.001: continue
        mask=(t>=tc-5e-6)&(t<=tc+5+5e-6)
        if np.any(mask):
            milestones[str(tc)]={k:float(np.max(a[mask])) for k,a in
                                  dict(radial=radial,torus=torus,symmetry=symmetry,speed=speed).items()}
    return dict(tag=tag,kind=kind,eps=eps,asym=asym,h=h,phi=phi,status=st,end=t[-1],
                initial_field_speed_bound=float(d[4]),Dmin=float(d[2]),root_defect=float(d[3]),
                generated=int(d[7]),rows=int(d[6]),milestones=milestones,
                final_axis_tip=unit[-1].tolist(),maximum_torus=float(max(torus)),maximum_symmetry=float(max(symmetry)))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('mode',choices=['controls','certify','release'])
    parser.add_argument('--workers',type=int,default=3)
    args=parser.parse_args()
    controls()
    if args.mode=='controls':return
    if args.mode=='certify':
        cert=certified_parameters()
        (OUT/'mirror-torus-spectrum.json').write_text(json.dumps(cert,indent=2)+'\n')
        print(json.dumps(cert))
        return
    jobs=[(kind,eps,asy,h,ph) for kind in ['axial','planar','spatial'] for eps in [.001,.03,.2]
          for asy in [0.] for h in [.016,.008] for ph in [0.,1.3]]
    jobs += [('planar',.03,asym,.008,.0) for asym in [1e-8,1e-6,1e-4]]
    with ProcessPoolExecutor(max_workers=args.workers) as pool,(OUT/'mirror-torus-releases.jsonl').open('w',buffering=1) as dest:
        futures=[pool.submit(run,j) for j in jobs]
        for j,f in enumerate(as_completed(futures)):
            r=f.result();dest.write(json.dumps(r)+'\n');print(j+1,len(jobs),r['tag'],r['status'],flush=True)


if __name__=='__main__':
    main()
