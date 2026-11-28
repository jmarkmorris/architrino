"""Independent unrestricted releases and delayed Floquet screening on population continuations."""
import argparse
import ctypes
import choreo_overlap
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
from pathlib import Path
import numpy as np
from scipy.linalg import det
from scipy.optimize import brentq
from choreo import OUT,PI,unpack
from choreo_floquet import retarded_table,Floquet,initial_roots,polish,controls as fc
from meridian_real_modes import EvenMode
from choreo_overlap import dense,controls as dc
from choreo_free import embedding,audit
def roots(i,r):
    tab=retarded_table(r,129);K=7;eng=EvenMode(tab,K,1,1);xx=np.geomspace(.00005,.45,95)
    signs=[np.linalg.slogdet(eng.M(x))[0].real for x in xx];hits=[]
    for a,b,sa,sb in zip(xx,xx[1:],signs,signs[1:]):
        if sa*sb>=0:continue
        lam=brentq(lambda z:det(eng.M(z)).real,a,b);ref=EvenMode(tab,12,1,1)
        try:z=brentq(lambda y:det(ref.M(y)).real,lam*.93,lam*1.07)
        except ValueError:z=None
        if z is not None:hits.append(z)
    return dict(index=i,m=r['m'],twist=r['twist'],scalar_real_roots=hits)
def full(i,r,k):
    et=Floquet(retarded_table(r,49),3,k);zz=initial_roots(et);et=Floquet(retarded_table(r,81),6,k)
    found=[]
    for z,sv,v in zz[:4]:
        ans=polish(et,z)
        if ans is None:continue
        a,s,_=ans;found.append([a.real,a.imag,s])
    return dict(index=i,m=r['m'],twist=r['twist'],sector=k,growing=found)
def use_relative():
    new=ctypes.CDLL(str(OUT/'choreo-relative.dylib'))
    new.choreo_dense_release.argtypes=choreo_overlap.LIB.choreo_dense_release.argtypes
    new.choreo_dense_release.restype=ctypes.c_int
    choreo_overlap.LIB=new
def position_sectors(x,m,c,a):
    steps_x=x.reshape(len(x),m,2,3).copy()
    phi=2*PI*np.arange(m)/m;xx=steps_x[:,:,:,0].copy();yy=steps_x[:,:,:,1].copy()
    steps_x[:,:,:,0]=xx*np.cos(phi)[None,:,None]+yy*np.sin(phi)[None,:,None]
    steps_x[:,:,:,1]=-xx*np.sin(phi)[None,:,None]+yy*np.cos(phi)[None,:,None]
    steps_x[:,:,:,2]*=((-1.)**np.arange(m))[None,:,None]
    for side in range(2):
        sign=(-1.)**(side*np.arange(1,(c.shape[1]+1)//2))
        centre=c[:,0]+(c[:,1::2]*sign).sum(1)
        steps_x[:,:,side,0]-=centre[0];steps_x[:,:,side,2]-=centre[1]
    return np.fft.rfft(steps_x,axis=1)/m/a

def sector_control():
    m=8;c=np.array([[3.,.2,0.],[.1,.05,0.]]);E,q=embedding(m,1)
    phi=E[:,0];side=np.arange(2*m)%2;j=np.arange(2*m)//2
    dx=.2*np.cos(2*phi);rho=3.+.2*(-1.)**side+dx
    x=np.column_stack([rho*np.cos(phi),rho*np.sin(phi),(.1+.05*(-1.)**side)*(-1.)**j])
    f=position_sectors(x[None],m,c,.2)[0]
    expect=np.zeros_like(f);expect[2,:,0]=.5
    assert np.max(abs(f-expect))<5e-15
    print('Known cyclic radial mode isolated in its rotated Cartesian sector.',flush=True)

def release(i,r,level,eps,seed,horizon,relative,trajectory,certified):
    if relative:use_relative()
    cut=0.
    if certified:
        path=Path(__file__).with_name(f'population_{2*r["m"]}_waveform.json')
        rec=json.loads(path.read_text());c=np.asarray(rec['c'],float);w=float(rec['w'])
        amps=np.linalg.norm(np.hypot(c[:,1::2],c[:,2::2]),axis=0);harmonics=np.arange(1,len(amps)+1)
        for H in range(8,len(amps)+1):
            cut=float(np.sum(amps[H:]*(1+w*harmonics[H:]+(w*harmonics[H:])**2)))
            if cut<1e-17:
                c=np.ascontiguousarray(c[:,:2*H+1]);break
        k=np.arange(1,H+1)
        phi=(2*PI*np.arange(1024)/1024)[:,None]*k
        vel=w*(np.einsum('ph,dh->pd',-np.sin(phi)*k,c[:,1::2])+np.einsum('ph,dh->pd',np.cos(phi)*k,c[:,2::2]))
        derivative=w*np.linalg.norm((np.hypot(c[:,1::2],c[:,2::2])*k**2).sum(1))
        assert np.linalg.norm(vel,axis=1).max()+PI*derivative/1024+1e-14<r['speed_bound']
    else:c,w,_=unpack(r['H'],np.array(r['pars']))
    E,q=embedding(r['m'],r['twist']);P=2*PI/w
    h=P/(level*160);steps=int(horizon*160*level);a=c[0,1];g=r['geometry'];major,tube=g['major'],g['tube']
    kick=np.random.default_rng(seed).normal(size=(len(q),3));kick-=kick.mean(axis=0);kick*=eps*a/max(np.linalg.norm(kick,axis=1))
    st,t,y,A,d=dense(c,E,q,w,r['speed_bound'],kick,.3,h,steps,max(1,int(level*4)),max(50.,4*np.hypot(*c[:,0])),major,tube,.01)
    x=y[:,:,:3];rho=np.linalg.norm(x[:,:,:2],axis=2);miss=np.max(abs(np.hypot(rho-major,x[:,:,2])/tube-1),axis=1)
    ix=np.flatnonzero(miss>=.01);hit=None
    if len(ix):
        j=ix[0];hit=t[j]/P if j==0 else np.interp(.01,miss[j-1:j+1],t[j-1:j+1])/P
    local=np.max(abs(np.hypot(rho-major,x[:,:,2])-tube),axis=1)/a
    ans=dict(certified_waveform=certified,release_harmonics=(c.shape[1]-1)//2,omitted_position_velocity_acceleration=cut,relative_age=relative,index=i,m=r['m'],twist=r['twist'],level=level,epsilon=eps,seed=seed,horizon=horizon,status=st,turns=t[-1]/P,first_one_percent_turn=hit,initial_tube_fraction=float(miss[0]),last_tube_fraction=float(miss[-1]),local_amplitude=a,local_normal_initial=local[0],local_normal_final=local[-1],step=h,accepted_steps=int(d[0]),arrivals=int(d[6]),max_root_defect=d[3],within_stage=int(d[8]),speed=d[4])
    kind='certified-' if certified else ''
    f=OUT/f'pop-release-{kind}{int(relative)}-{i}-{level}-{eps}-{seed}.npz'
    if trajectory:
        worst=int(np.argmax(abs(np.hypot(rho[-1]-major,x[-1,:,2])/tube-1)))
        idx=np.flatnonzero(abs(t/P-np.round(t/P))<1e-9)
        sector=position_sectors(x[idx],r['m'],c,a)
        np.savez_compressed(OUT/f'population-stroboscopic-{kind}{i}-{level}-{eps}-{seed}.npz',t=t[idx],sector=sector,period=P)
        # Only one genuinely departed member is needed for the plotted full track.
        np.savez_compressed(OUT/f'population-trajectory-{kind}{i}-{level}-{eps}-{seed}.npz',t=t,xyz=x[:,worst],member=worst,first_period_xyz=x[t<=P+1e-10,0:2],initial=x[0],final=x[-1],period=P,major=major,tube=tube)
    np.savez_compressed(f,t=t,miss=miss,local=local)
    return ans
def audit_one(i,r):return dict(index=i,**audit(r,41))
def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','roots','sectors','release','audit']);p.add_argument('--workers',type=int,default=3);p.add_argument('--trajectory',action='store_true');p.add_argument('--certified',action='store_true');p.add_argument('--relative',action='store_true');p.add_argument('--indices',type=int,nargs='*');p.add_argument('--level',type=int,default=1);p.add_argument('--epsilon',type=float,default=1e-5);p.add_argument('--seed',type=int,default=123);p.add_argument('--horizon',type=int,default=250);a=p.parse_args();
    if a.relative:
        use_relative()
    fc();dc();sector_control()
    if a.mode=='controls':return
    if a.certified and a.mode=='release':
        rows=[]
        for idx,members in [(17,32),(18,48)]:
            rec=json.loads(Path(__file__).with_name(f'population_{members}_waveform.json').read_text())
            rows.append((idx,dict(m=rec['m'],twist=rec['twist'],geometry=rec['registered_torus'],speed_bound=rec['release_history_speed_bound'])))
    else:
        rows=[(r['index'],r['refinements'][-1]) for r in [json.loads(l) for l in (OUT/'meridian-population-high.jsonl').open()] if r['refinements'] and r['refinements'][-1]['H']==64]
    if a.indices:rows=[r for r in rows if r[0] in a.indices]
    if a.mode in ['roots','audit']:jobs=rows;fun=roots if a.mode=='roots' else audit_one
    elif a.mode=='sectors':jobs=[(i,r,k) for i,r in rows for k in sorted(set([0,r['m']//4,r['m']//2]))];fun=full
    else:jobs=[(i,r,a.level,a.epsilon,a.seed,a.horizon,a.relative,a.trajectory,a.certified) for i,r in rows];fun=release
    tag=('certified-' if a.certified else '')+('relative-' if a.relative else '')+'-'.join(map(str,a.indices or ['all']))+f'-{a.level}-{a.epsilon}-{a.seed}'
    with ProcessPoolExecutor(max_workers=a.workers) as ex,(OUT/f'meridian-population-{a.mode}-{tag}.jsonl').open('w',buffering=1) as out:
        fs=[ex.submit(fun,*job) for job in jobs]
        for j,f in enumerate(as_completed(fs)):
            z=f.result();out.write(json.dumps(z)+'\n');print(j+1,len(fs),json.dumps(z),flush=True)
if __name__=='__main__':main()
