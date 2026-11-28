"""Sufficient infinite-time certificates for pairs identified in free four-member releases.

All launch positions and velocities are independent discrete uniform draws except for a
common forward drift. The exact witness includes the original dyadic affine histories.
"""
import argparse
from itertools import permutations
import json
from pathlib import Path

from flint import arb,ctx
import numpy as np
from scipy.optimize import brentq

ctx.prec=184
Q=[1,-1,1,-1]
DIRECTIONS=384
phi=np.arange(DIRECTIONS)*np.pi*(3-np.sqrt(5))
zz=1-2*(np.arange(DIRECTIONS)+.5)/DIRECTIONS
NORMALS=.99999*np.array([zz,np.sqrt(1-zz**2)*np.cos(phi),np.sqrt(1-zz**2)*np.sin(phi)]).T


def projected(vector):
    return np.einsum('ij,j->i',NORMALS,vector)


def energy_data(p,v,i,j):
    """Directed pair with member i leading and member j behind, candidate search only."""
    delta=p[j]-p[i];speed=np.linalg.norm(v[i]);w=v[i]/speed
    D=-delta@w;perp=delta+D*w;r2=perp@perp
    discr=D*D-(speed*speed-1)*r2
    if D<=0 or discr<=0:return
    vs=v[j]-v[i]
    long=(speed*D+np.sqrt(discr))/(speed**2-1);short=(delta@delta)/(speed*D+np.sqrt(discr))
    energy=.5*(vs@vs)+1/np.hypot(1,long)-1/np.hypot(1,short)
    if energy>=-.085 or speed-1<=np.sqrt(2*(1+energy)) or v[j]@w<=1:return
    minus,plus=speed-1,speed+1
    dc=np.sqrt((plus**2*minus**(2/3)-minus**2*plus**(2/3))/(plus**(2/3)-minus**(2/3)))
    boundary=lambda d:minus/np.hypot(minus,d)-plus/np.hypot(plus,d)-energy
    dl=max(0,brentq(boundary,0,dc)-.0002)
    du=brentq(boundary,dc,plus/(-energy))+.0002
    midpoint=(dl+du)/2;radius=np.hypot((du-dl)/2,du/np.sqrt(speed**2-1))+.00001
    return dict(leader=i,trailer=j,lower=float(dl),upper=float(du),mid=float(midpoint),
                radius=float(radius),energy=float(energy),angular=float(np.linalg.norm(np.cross(perp,vs)@w)))


def tubes(p,v,pairs):
    x=np.copy(p);u=np.copy(v);r=np.zeros(len(p));group=np.arange(len(p))
    for row in pairs:
        i,j=row['leader'],row['trailer'];unit=v[i]/np.linalg.norm(v[i])
        x[j]=p[i]-unit*row['mid'];u[j]=v[i];r[j]=row['radius'];group[j]=i
    return x,u,r,group


def separators(p,v,pairs):
    x,u,r,group=tubes(p,v,pairs)
    normals=[]
    for i,j in permutations(range(len(p)),2):
        if group[i]==group[j]:continue
        # t=s+h, s>=0, so the current relative drift and receiver speed enter.
        margin=projected((x[i]-x[j]))-r[i]-r[j]
        choice=np.flatnonzero((margin>1e-8)&(projected(u[i])>1.0000001)&(projected((u[i]-u[j]))>1e-8))
        if not len(choice):return
        n=choice[np.argmax(margin[choice])]
        # For s<=0 use each participant's actual affine past; t and -s are nonnegative.
        past_margin=projected((x[i]-p[j]))-r[i]
        old=np.flatnonzero((past_margin>1e-8)&(projected(u[i])>1.0000001)&(projected(v[j])>1.0000001))
        if not len(old):return
        b=old[np.argmax(past_margin[old])]
        normals.append(dict(receiver=i,source=j,future=NORMALS[n].tolist(),past=NORMALS[b].tolist()))
    return normals


def adot(x,y):return sum((a*b for a,b in zip(x,y)),arb(0))
def difference(x,y):return [a-b for a,b in zip(x,y)]
def length(x):return adot(x,x).sqrt()
def exactvec(x):return [arb(float(a)) for a in x]


def verify(record):
    if 'sphere' in record:
        p=[];v=[]
        radius=arb(record['sphere']['radius'])
        for site in record['sphere']['sites']:
            n,axis=map(exactvec,[site['normal'],site['axis']])
            tangent=[n[1]*axis[2]-n[2]*axis[1],n[2]*axis[0]-n[0]*axis[2],n[0]*axis[1]-n[1]*axis[0]]
            p.append([radius*z/length(n) for z in n]);v.append([arb(site['speed'])*z/length(tangent) for z in tangent])
            assert length(p[-1]).overlaps(radius) and adot(p[-1],v[-1]).contains(0)
    else:
        p=list(map(exactvec,record['x']));v=list(map(exactvec,record['v']))
    q=record.get('polarities',Q)
    assert len(p)==len(v)==len(q) and all(a in [-1,1] for a in q)
    x=[a.copy() for a in p];u=[a.copy() for a in v];r=[arb(0) for _ in p];group=list(range(len(p)));data=[];used=set()
    for row in record['pairs']:
        i,j=row['leader'],row['trailer']
        assert i!=j and q[i]*q[j]==-1 and not {i,j} & used
        used.update([i,j])
        U=length(v[i]);unit=[k/U for k in v[i]];delta=difference(p[j],p[i]);D=-adot(delta,unit)
        perp=[a+D*b for a,b in zip(delta,unit)];A=U*U-1
        disc=D*D-A*adot(perp,perp)
        assert D>0 and disc>0 and U>1 and adot(v[j],unit)>1
        old=(U*D+disc.sqrt())/A;young=adot(delta,delta)/(U*D+disc.sqrt())
        dv=difference(v[j],v[i]);E=adot(dv,dv)/2+1/(1+old*old).sqrt()-1/(1+young*young).sqrt()
        assert E<0 and U-1>(2*(1+E)).sqrt()
        angular=adot(unit,[perp[1]*dv[2]-perp[2]*dv[1],perp[2]*dv[0]-perp[0]*dv[2],perp[0]*dv[1]-perp[1]*dv[0]])
        assert abs(angular)>0
        low,high=arb(row['lower']),arb(row['upper'])
        plus,minus=U+1,U-1
        exponent=arb(2)/3
        critical=((plus**2*minus**exponent-minus**2*plus**exponent)/(plus**exponent-minus**exponent)).sqrt()
        def axial(d):return minus/(minus*minus+d*d).sqrt()-plus/(plus*plus+d*d).sqrt()
        assert 0<=low<critical<high and low<D<high and axial(low)>E and axial(high)>E
        midpoint=arb(row['mid']);radius=arb(row['radius'])
        assert radius>(max(abs(midpoint-low),abs(midpoint-high))**2+high**2/A).sqrt()
        x[j]=[a-midpoint*b for a,b in zip(p[i],unit)];u[j]=v[i];r[j]=radius;group[j]=i
        data.append(dict(leader=i,trailer=j,energy=str(E),angular_momentum=str(angular),
                         minimum_lag=str(low),maximum_lag=str(high),radial_upper=str(high/A.sqrt())))
    expected={(i,j) for i,j in permutations(range(len(p)),2) if group[i]!=group[j]}
    margins=[]
    for witness in record['separators']:
        i,j=witness['receiver'],witness['source'];expected.remove((i,j))
        n=exactvec(witness['future']);b=exactvec(witness['past'])
        margin=adot(n,difference(x[i],x[j]))-r[i]-r[j]
        historical=adot(b,difference(x[i],p[j]))-r[i]
        assert length(n)<1 and length(b)<1 and margin>0 and historical>0
        assert adot(n,u[i])>1 and adot(n,difference(u[i],u[j]))>0 and adot(b,u[i])>1 and adot(b,v[j])>1
        margins.extend([margin,historical])
    assert not expected
    return dict(pairs=data,minimum_separating_margin=str(min(margins)),directed_exclusions=len(margins)//2)


def controls():
    # Two parallel, separating (in +/-y), axial translating pairs at distinct speeds.
    p=np.array([[0.,-10.,0.],[-3.,-10.,.02],[0.,10.,0.],[-3.,10.,.03]])
    v=np.array([[2.6,-.2,0.],[2.59,-.18,.04],[2.6,.2,0.],[2.59,.18,.05]])
    a,b=energy_data(p,v,0,1),energy_data(p,v,2,3)
    assert a['energy']<-.2 and b['energy']<-.2
    normals=separators(p,v,[a,b]);assert normals
    witness=dict(x=p.tolist(),v=v.tolist(),pairs=[a,b],separators=normals)
    assert verify(witness)['directed_exclusions']==8
    # Direct spacetime witness for a simple separated affine ray: h=1 and
    # x_rec=(0,0,0), x_src(t-h)=(-1,0,0) has no separating normal.
    assert max(projected(np.array([1.,0.,0]))-1)<0
    print('Separated four-path control and an actual unit-age reception passed.',flush=True)


def search(a):
    rng=np.random.default_rng(a.seed);counts={'one':0,'two':0,'screened':0};first={}
    for start in range(0,a.draws,8192):
        n=min(8192,a.draws-start)
        pos=rng.integers(-a.extent*256,a.extent*256+1,(n,4,3))/256.
        vel=rng.integers(-56,57,(n,4,3))/256.;vel[:,:,0]+=2.625
        norms=np.linalg.norm(vel,axis=2)
        charts=np.zeros((n,4,4),dtype=bool)
        for i,j in permutations(range(4),2):
            if Q[i]==Q[j]:continue
            unit=vel[:,i]/norms[:,i,None];d=pos[:,j]-pos[:,i]
            D=-(d*unit).sum(axis=1);perp=d+D[:,None]*unit;A=norms[:,i]**2-1
            h=D*D-A*(perp*perp).sum(axis=1);hroot=np.sqrt(np.maximum(0,h))
            old=(norms[:,i]*D+hroot)/A;young=(norms[:,i]*D-hroot)/A
            E=.5*((vel[:,j]-vel[:,i])**2).sum(axis=1)+1/np.hypot(1,old)-1/np.hypot(1,young)
            charts[:,i,j]=(D>0)&(h>0)&(E<-.085)
        need=np.flatnonzero(charts.any(axis=(1,2)))
        for index in need:
            hits=np.argwhere(charts[index])
            if a.doubles_only and len(hits)<2:continue
            p=pos[index];v=vel[index];pairs=[energy_data(p,v,i,j) for i,j in hits.tolist()]
            pairs=[z for z in pairs if z]
            choices=[[z,w] for i,z in enumerate(pairs) for w in pairs[:i]
                     if len({z['leader'],z['trailer'],w['leader'],w['trailer']})==4]
            if not a.doubles_only:choices += [[z] for z in pairs]
            for selected in choices:
                normals=separators(p,v,selected)
                if normals is None:continue
                tag='two' if len(selected)==2 else 'one'
                rec=dict(draw=start+int(index),seed=a.seed,extent=a.extent,x=p.tolist(),v=v.tolist(),
                         pairs=selected,separators=normals)
                rec['certificate']=verify(rec)
                counts[tag]+=1
                first.setdefault(tag,rec)
                break
        counts['screened']+=n
        if (start//8192)%20==0:print(counts,flush=True)
    return dict(counts=counts,witnesses=first,seed=a.seed,extent=a.extent,doubles_only=a.doubles_only)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--draws',type=int,default=81920)
    p.add_argument('--extent',type=int,default=12);p.add_argument('--seed',type=int,default=4611039);p.add_argument('--doubles-only',action='store_true')
    p.add_argument('--out',type=Path);a=p.parse_args()
    if a.controls:controls()
    else:
        result=search(a);a.out.write_text(json.dumps(result,indent=2)+'\n')
        print(result['counts'],flush=True)
