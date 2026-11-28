"""All-rest four-member releases, searching for bound pairs and spatial winding."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from io import StringIO
from itertools import combinations
import json
import os
from pathlib import Path
import runpy
import subprocess

import numpy as np
from scipy.stats import qmc

invariants=runpy.run_path(str(Path(__file__).with_name('smooth-spatial-capture.py')))['invariants']


def run(binary,pars,mesh,T,cadence):
    env=dict(os.environ,ARCHITRINO_SPATIAL_TRACE_CADENCE=str(cadence))
    p=subprocess.run([str(binary),'--rest-four',*(str(k) for k in pars),str(1/mesh),str(T),'8'],
                     env=env,capture_output=True,text=True)
    if p.stdout.count('\n')<2:
        return p,None
    return p,np.loadtxt(StringIO(p.stdout),delimiter=',',skiprows=1,ndmin=2)


def assess(data,signs):
    t=data[:,0];state=data[:,1:].reshape((-1,4,6)); ilate=t>=t[-1]/2
    q=state[:,:,:3];v=state[:,:,3:]
    out=[];diam=0.
    for i,j in combinations(range(4),2):
        gap=np.linalg.norm(q[:,i]-q[:,j],axis=1)
        diam=max(diam,float(max(gap[ilate])))
        if signs[i]==signs[j]:
            continue
        rate=np.sum((q[:,i]-q[:,j])*(v[:,i]-v[:,j]),axis=1)
        turns=int(np.sum((rate[1:]*rate[:-1]<0)&ilate[1:]))
        for L,B in ((i,j),(j,i)):
            pos=q[:,B]-q[:,L];dv=v[:,B]-v[:,L]
            try:
                r=invariants(pos[-1],dv[-1],v[-1,L])
            except (ValueError,ArithmeticError):
                continue
            if r is None or r['E']>=0 or r['longitudinal_speed']<=1:
                continue
            axis=v[-1,L]/r['U']
            base=np.eye(3)[np.argmin(abs(axis))]
            a=np.cross(axis,base);a/=np.linalg.norm(a);b=np.cross(axis,a)
            phi=np.unwrap(np.arctan2(pos[ilate]@b,pos[ilate]@a))
            away=min(np.linalg.norm(q[-1,k]-q[-1,s]) for k in range(4) if k not in (L,B) for s in (L,B))
            out.append(dict(leader=L,trailer=B,energy=r['E'],speed=r['U'],projected_trailer=r['longitudinal_speed'],
                       angular_momentum=r['L'],radial_turns=turns,late_azimuth_turns=float((phi[-1]-phi[0])/(2*np.pi)),
                       late_gap=[float(min(gap[ilate])),float(max(gap[ilate]))],nearest_other=float(away)))
    return dict(final_t=float(t[-1]),late_diameter=diam,pairs=out)


def controls(binary):
    p,data=run(binary,[1,0,0,0,0,0,'++--'],256,2,.125)
    expected=np.zeros((4,6));expected[1:3,0]=1.
    assert not p.returncode and np.max(abs(data[:,1:].reshape((-1,4,6))-expected))<1e-14
    p,data=run(binary,[1,1,2*np.pi/3,.5,np.sqrt(3)/6,np.sqrt(2/3),'++++'],4096,1/1024,1/4096)
    assert not p.returncode
    x=np.array([[0,0,0],[1,0,0],[.5,np.sqrt(3)/2,0],[.5,np.sqrt(3)/6,np.sqrt(2/3)]])
    state=data[-1,1:].reshape(4,6)
    assert np.max(abs(state[:,3:]/data[-1,0]-4*(x-x.mean(axis=0))/2**1.5))<1e-6
    lengths=[np.linalg.norm(state[i,:3]-state[j,:3]) for i,j in combinations(range(4),2)]
    assert max(lengths)-min(lengths)<1e-12 and min(lengths)>1
    # Manufactured two outgoing bound pairs in opposite directions.
    t=np.arange(1.,33.)
    Z=np.zeros((len(t),4,6))
    Z[:,0,0]=2*t;Z[:,1,0]=2*t-2.53117;Z[:,:2,3]=2.
    Z[:,2,:]=-Z[:,1,:];Z[:,3,:]=-Z[:,0,:]
    hits=assess(np.c_[t,Z.reshape(len(t),-1)],'+--+')['pairs']
    assert {(h['leader'],h['trailer']) for h in hits}=={(0,1),(3,2)}
    # The tetrahedron has a proper half-turn symmetry and its volume changes
    # sign with the inner azimuth. The flat limit is the certified quartet.
    assert np.max(abs(np.array(halfturn_sites(0.,0.)[:-1])-[2,.25,0,4.25,0,0]))<1e-14
    c=halfturn_sites(.4,.3);d=halfturn_sites(-.4,.3)
    assert np.max(abs(np.asarray(c[:5])-d[:5]))<1e-14 and abs(c[5]+d[5])<1e-14 and abs(c[5])>.05
    print('Two neutral sites, equal tetrahedron radii and analytic initial accelerations, and two outgoing pairs passed')


def symmetric(n):
    unit=qmc.Sobol(3,scramble=True,seed=66381).random_base2(n)
    for x,y,z in unit:
        a=.045*400**x;b=.045*400**y
        for angle in (0.,.003+.45*z):
            for signs in ('+--+','+-+-','++--'):
                yield [a,b,angle,2*a+b*np.cos(angle),b*np.sin(angle),0.,signs]


def skew(n):
    unit=qmc.Sobol(5,scramble=True,seed=217137).random_base2(n)
    starts=[(.4771217621605752,1.2466205579160137,'+-+'),(3/16,23/4,'++-'),
            (.09195780128646161,3.4460109396822873,'+-+'),(.18256351405848764,.2161073765203641,'++-')]
    for i,(a,b,c,d,e) in enumerate(unit):
        x,y,signs=starts[i%len(starts)]
        bend=.001*65**a;rr=1.5*36**b;azimuth=2*np.pi*c;coslat=2*d-1
        xy=rr*np.sqrt(1-coslat**2)
        yield [x,y,bend,xy*np.cos(azimuth),xy*np.sin(azimuth),rr*coslat,signs+('-' if e<.8 else '+')]


def halfturn_sites(angle,height,outer=17/8,inner=1/8):
    direction=np.array([inner*np.cos(angle),inner*np.sin(angle),0.])
    x=np.array([[-outer,0.,height],-direction,direction,[outer,0.,height]])
    first=x[1]-x[0];second=x[2]-x[1];last=x[3]-x[0]
    e=first/np.linalg.norm(first);perp=second-(e@second)*e
    if np.linalg.norm(perp)>1e-15:
        f=perp/np.linalg.norm(perp)
    else:
        f=np.array([0.,1.,0.])
    g=np.cross(e,f)
    return [float(np.linalg.norm(first)),float(np.linalg.norm(second)),
            float(np.arctan2(np.linalg.norm(perp),e@second)),float(last@e),float(last@f),float(last@g),'+--+']


def halfturn(n):
    unit=qmc.Sobol(2,scramble=True,seed=91471).random_base2(n)
    for a,h in unit:
        yield halfturn_sites(.0001*18000**a,.0001*8000**h)
    for angle in [0.,-.125,.125,.25,.5,1.]:
        for height in [0.,.01,.0625,.125,.25,.5]:
            yield halfturn_sites(angle,height)


def tetrahedra(n):
    # Refine around the noncoplanar stationary preparation with two winding pairs.
    unit=qmc.Sobol(6,scramble=True,seed=811704).random_base2(n)
    for j,(x,y,angle,a,b,c) in enumerate(unit):
        width=[.004,.03,.12][j%3]
        grid=2**16
        def dyadic(value):
            return round(value*grid)/grid
        yield [dyadic(.0919578+width*.3*(x-.5)),dyadic(3.44601+width*3*(y-.5)),
               dyadic(.0004*320**angle),dyadic(-2.04572+width*5*(a-.5)),
               dyadic(-2.34984+width*5*(b-.5)),dyadic(-1.41560+width*5*(c-.5)),'+-+-']


def focus(n):
    unit=qmc.Sobol(2,scramble=True,seed=217149).random_base2(n)
    points={(float(round((1.40+1.9*x)*2048)/2048),float(round((.025+1.25*y)*2048)/2048)) for x,y in unit}
    points.update((a,b) for a in (1.75,2.,2.125,2.25,2.5,3.) for b in (.0625,.125,.25,.375,.5,.75,1.))
    for a,b in sorted(points):
        yield [a,b,0.,2*a+b,0.,0.,'+--+']


def main():
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--binary',required=True,type=Path);p.add_argument('--out',type=Path)
    p.add_argument('--mode',choices=['symmetric','skew','focus','tetrahedra','halfturn'],default='skew');p.add_argument('--log-samples',type=int,default=8)
    p.add_argument('--mesh',type=int,default=96);p.add_argument('--horizon',type=float,default=192)
    p.add_argument('--workers',type=int,default=4);p.add_argument('--cases',type=Path);p.add_argument('--trace',action='store_true')
    a=p.parse_args()
    if a.controls:
        controls(a.binary)
        return
    families=dict(skew=skew,symmetric=symmetric,focus=focus,tetrahedra=tetrahedra,halfturn=halfturn)
    jobs=json.loads(a.cases.read_text()) if a.cases else list(families[a.mode](a.log_samples))
    def one(item):
        i,pars=item
        proc,data=run(a.binary,pars,a.mesh,a.horizon,min(.25,a.horizon/256))
        if a.trace:
            a.out.with_name(a.out.stem+f'-{i}.csv').write_text(proc.stdout)
        r=dict(pars=pars,status=proc.returncode,message=proc.stderr.strip(),mesh=a.mesh,horizon=a.horizon)
        if data is not None:
            r.update(assess(data,pars[-1]))
        return r
    with ThreadPoolExecutor(a.workers) as pool,a.out.open('x') as out:
        for i,r in enumerate(pool.map(one,enumerate(jobs)),1):
            print(json.dumps(r),file=out,flush=True)
            if i%100==0 or i==len(jobs):
                print(i,len(jobs),flush=True)


if __name__=='__main__':
    main()
