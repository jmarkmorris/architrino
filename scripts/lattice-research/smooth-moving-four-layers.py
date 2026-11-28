"""Four free translating square sheets. Search finite active shell cells and certify selected stacks."""
import argparse
import itertools
import json
import math
import runpy
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from flint import arb as A,arb_series,ctx
ctx.prec=160
ctx.cap=3
ROOT=Path(__file__).resolve().parents[2]
DEST=ROOT/'.local-data/smooth-six-hour/lattice/four-layers'
AA=2.
Q=[1,-1,1,-1]
TENSOR=runpy.run_path(str(ROOT/'scripts/lattice-research/smooth-moving-bilayer.py'))['tensor']


def sites(d,spacing=AA,checker=False):
    m=int(math.ceil(float(d)/math.sqrt(3)/spacing))+1
    return [(spacing*y,spacing*z,(-1)**((y+z)%2)if checker else 1)
            for y in range(-m,m+1)for z in range(-m,m+1) if 3*(spacing**2)*(y*y+z*z)<d*d]


def axial(d,spacing,checker):
    total=0.
    for y,z,sign in sites(d,spacing,checker):
        disc=math.sqrt(d*d-3*(y*y+z*z))
        for sg in [-1.,1.]:
            age=(2*d+sg*disc)/3
            derivative=(2+sg*d/disc)/3
            total-=sign*sg*age*derivative/(1+age*age)**1.5
    return total


def potential(p,direction,sites_,mult=1):
    D,Y,Z=[arb_series([q,k])for q,k in zip(p,direction)]
    val=arb_series([0])
    for y,z,sign in sites_:
        disc=(D*D-3*((Y-y)*(Y-y)+(Z-z)*(Z-z))).sqrt()
        for sg in [-1,1]:
            age=(2*D+sg*disc)/3
            val+=mult*sign*sg/(1+age**2).sqrt()
    return val


def roots(lags,spacing,checker,max_gap):
    layer=len(lags);a=lags[-1]+.12;b=lags[-1]+max_gap
    def value(x):return sum(-Q[layer]*Q[j]*axial(x-D,spacing,checker)for j,D in enumerate(lags))
    nodes={a,b};k=int(np.ceil(b/spacing/np.sqrt(3)))+1
    for y in range(k):
        for z in range(y+1):
            cut=np.sqrt(3*(y*y+z*z))*spacing
            nodes.update(v+cut for v in lags if a<v+cut<b)
    ans=[];cuts=sorted(nodes)
    for l,h in zip(cuts,cuts[1:]):
        if h-l<1e-6:continue
        xx=np.linspace(l+2e-7,h-2e-7,max(9,int((h-l)/.05)))
        vals=[value(x) for x in xx]
        for x1,x2,f1,f2 in zip(xx,xx[1:],vals,vals[1:]):
            if f1*f2>=0:continue
            x=brentq(value,x1,x2)
            ev=[]
            for ax in [[1,0,0],[0,1,0]]:
                ev.append(sum(float(2*potential([A(x-v),0,0],ax,sites(x-v,spacing,checker),-Q[layer]*Q[j])[2])for j,v in enumerate(lags)))
            ans.append((x,*ev))
    return ans


def controls():
    a=3.;p=potential([A(a),0,0],[1,0,0],[(0.,0.,1)])
    assert p[0].overlaps(1/A(10).sqrt()-1/A(2).sqrt())
    assert p[1].overlaps(-3/(10*A(10).sqrt())+1/(6*A(2).sqrt()))
    x=6.578310704133462
    assert abs(axial(x,2.,False))<1e-12 and len(sites(x,2.))==9
    H=[float(2*potential([A(x),0,0],e,sites(x,2.))[2])for e in [[1,0,0],[0,1,0]]]
    assert max(abs(np.array(H)-[.1101358875,.2855954968]))<1e-9
    explicit=TENSOR([A(x),A(0),A(0)],[(y,z)for y,z,_ in sites(x,2.)])
    assert max(abs(float(explicit[i][i])-H[min(i,1)])for i in range(3))<1e-13
    print('Two affine arrivals and known bilayer gap, 9 sources, longitudinal and transverse curvatures passed.')


def search():
    for checker in [False,True]:
        for a in [2.,1.5,2.5,1.,3.,4.]:
            layers=[([0.],[])]
            for k in range(1,4):
                new=[]
                for lags,hess in layers:
                    for x,h1,h2 in roots(lags,a,checker,12):
                        if min(h1,h2)>.004 and max(h1,h2)<20:
                            new.append((lags+[x],hess+[(h1,h2)]))
                layers=sorted(new,key=lambda p:(p[0][-1],-min(min(h)for h in p[1])))[:12]
                if not layers:break
            if len(layers)and len(layers[0][0])==4:
                for lags,h in layers[:3]:
                    print('FOUND',checker,a,lags,h,[[len(sites(x-v,a,checker))for v in lags[:i]]for i,x in enumerate(lags)],flush=True)
                if checker:break


FAMILIES={
    'checkerboard':(1.5,True,[11.222450841626124,12.898278341668988,15.229041777149298]),
    'uniform':(2.5,False,[8.05049849598498,15.577860964507437,18.892790274116354]),
}
DIRECTIONS=np.eye(3,dtype=int).tolist()


def hull(x,radius):return x+A(0,radius)
def interval(x):return [float(x.lower()),float(x.upper())]


def ledger(d,y,z,spacing,checker):
    # Once either lattice index exceeds m, that coordinate alone lies outside the cone.
    m=math.ceil((float(d.upper())/math.sqrt(3)+max(float(abs(y).upper()),float(abs(z).upper())))/spacing)+1
    assert A(3).sqrt()*((m+1)*spacing-max(abs(y).upper(),abs(z).upper()))>d
    result=[];closest=A('1e8')
    for j,k in itertools.product(range(-m,m+1),repeat=2):
        yy=spacing*j;zz=spacing*k
        b=d*d-3*((y-yy)*(y-yy)+(z-zz)*(z-zz))
        if b.contains(0):raise ValueError('cone boundary in box')
        closest=closest.min(abs(b).lower())
        if b>0:result.append((yy,zz,(-1)**((j+k)%2)if checker else 1))
    return result,closest


def layer_field(x,previous,groups,direction,y=None,z=None):
    y=A(0)if y is None else y;z=A(0)if z is None else z
    return sum(potential([x-d,y,z],direction,offset,-Q[len(previous)]*Q[j]) for j,(d,offset) in enumerate(zip(previous,groups)))


def box_hessian(pos,prev,spacing,checker,radius):
    x=hull(pos,radius);yz=A(0,radius);groups=[];margins=[]
    for d in prev:
        l,b=ledger(x-d,yz,yz,spacing,checker);groups.append(l);margins.append(b)
    H=[[A(0)for _ in range(3)]for _ in range(3)]
    for j,(d,offsets) in enumerate(zip(prev,groups)):
        for parity in [-1,1]:
            selected=[(y,z)for y,z,sign in offsets if sign==parity]
            if not selected:continue
            tensor=TENSOR([x-d,yz,yz],selected)
            for i in range(3):
                for k in range(3):
                    H[i][k]+=-Q[len(prev)]*Q[j]*parity*tensor[i][k]
    low=min((H[i][i]-sum(abs(H[i][j])for j in range(3)if i!=j)).lower()for i in range(3))
    high=max((H[i][i]+sum(abs(H[i][j])for j in range(3)if i!=j)).upper()for i in range(3))
    return low,high,min(margins)


def direct(displacement,position,prior,spacing,checker):
    # Direct vector addition with independent source-time bisection for both arrivals.
    lag=position+displacement[0];Y,Z=displacement[1:];total=np.zeros(3);ages=[];js=[]
    for j,pre in enumerate(prior):
        d=lag-pre
        m=math.ceil((d/math.sqrt(3)+max(abs(Y),abs(Z)))/spacing)+2
        for a,b in itertools.product(range(-m,m+1),repeat=2):
            y,z=Y-spacing*a,Z-spacing*b
            def cone(age):return np.hypot(np.hypot(2*age-d,y),z)-age
            mid=2*d/3
            if cone(mid)>0:continue
            for lo,hi in [(0,mid),(mid,2*d+1)]:
                age=brentq(cone,lo,hi,xtol=2e-14);ch=np.array([2*age-d,y,z]);J=abs(1-2*ch[0]/age)
                pol=Q[j]*Q[len(prior)]*((-1)**((a+b)%2)if checker else 1)
                total+=pol*ch/((1+age**2)**1.5*J);ages.append(age);js.append(J)
    total[0]*=-1
    return total,len(ages),min(js)


def certificate(name):
    spacing,checker,guesses=FAMILIES[name];prev=[A(0)];result=[]
    for k,g in enumerate(guesses,1):
        a=A(str(g))-A('1e-7');b=A(str(g))+A('1e-7')
        groups=[ledger(a.union(b)-d,A(0),A(0),spacing,checker)[0]for d in prev]
        def slope(x):return layer_field(x,prev,groups,[1,0,0])[1]
        assert slope(a)<0 and slope(b)>0
        assert 2*layer_field(a.union(b),prev,groups,[1,0,0])[2]>0
        for _ in range(120):
            mid=(a+b)/2;s=slope(mid)
            if s<0:a=mid
            elif s>0:b=mid
            else:break
        pos=a.union(b)
        assert pos.rad()<A('1e-27')
        eigen=[2*layer_field(pos,prev,groups,e)[2]for e in DIRECTIONS]
        assert all(v>0 for v in eigen)
        for scale in ['.04','.02','.01','.005','.002','.001','.0005','.0002','.0001','.00005','.00002','.00001']:
            radius=A(scale)
            try:m,M,margin=box_hessian(pos,prev,spacing,checker,radius)
            except ValueError:continue
            if m>0:break
        else:raise RuntimeError('Could not certify neighborhood')
        center=float(pos.mid());previous=[float(d.mid())for d in prev]
        v,count,J=direct(np.zeros(3),center,previous,spacing,checker)
        assert np.max(abs(v))<2e-10 and count==2*sum(map(len,groups))
        hv=np.stack([-(direct(1e-6*e,center,previous,spacing,checker)[0]-direct(-1e-6*e,center,previous,spacing,checker)[0])/(2e-6)for e in np.eye(3)],axis=1)
        err=float(np.max(abs(hv-np.diag([float(v.mid())for v in eigen]))))
        assert err<2e-6
        result.append(dict(lag=str(pos),spacing=spacing,sources=[len(l)for l in groups],conditioned_eigenvalues=[str(x)for x in eigen],
                radius=scale,uniform_min_hessian=str(m),uniform_max_hessian=str(M),sufficient_relative_speed=str(radius*m.sqrt()),
                min_abs_discriminant=str(margin),direct_field=v.tolist(),direct_min_J=J,finite_difference_hessian_max_error=err))
        prev.append(pos)
    print(name,[(float(A(d['lag'])),d['sources'],d['radius'],float(A(d['uniform_min_hessian']))) for d in result],flush=True)
    return result


def finite_patch(lags,spacing,checker):
    # Two terminal sites of opposite checkerboard parity share most early emitters.
    layers=[set(),set(),set(),{(0,0),(1,0)}];edges=0
    for k in range(3,0,-1):
        for y,z in layers[k]:
            for j in range(k):
                group=sites(lags[k]-lags[j],spacing,checker);edges+=len(group)
                layers[j].update((y+round(a/spacing),z+round(b/spacing))for a,b,_ in group)
    points=[];charges=[];indices=[]
    for k,sites_ in enumerate(layers):
        for y,z in sorted(sites_):
            points.append([-lags[k],y*spacing,z*spacing]);indices.append([k,y,z])
            charges.append(Q[k]*((-1)**((y+z)%2)if checker else 1))
    return np.asarray(points),np.asarray(charges),indices,edges


def compute():
    DEST.mkdir(parents=True,exist_ok=True)
    family={n:certificate(n)for n in FAMILIES}
    name='checkerboard';layers=family[name];a,c,_=FAMILIES[name]
    lags=[0]+[float(A(d['lag']))for d in layers];p,q,indices,edges=finite_patch(lags,a,c)
    counts=[sum(i[0]==j for i in indices)for j in range(4)]
    assert counts==[120,12,2,2] and sum(q)==0 and edges==1110
    data=dict(families=family,finite_patch=dict(layer_sizes=counts,positive_count=int(sum(q>0)),negative_count=int(sum(q<0)),
              directed_edges=edges,strictly_past_receptions=2*edges,indices=indices))
    (DEST/'certificates.json').write_text(json.dumps(data,indent=1))
    print('Finite, connected, neutral patch',counts,'sites by layer,',edges,'active directions.',flush=True)


def eom(binary,control=False):
    import runpy
    official=runpy.run_path(str(ROOT/'scripts/braid-program/smooth-collection-eom.py'))
    if control:
        p=np.array([[0.,0,0],[-3.,0,0]]);v=np.array([[2.,0,0],[2.,0,0]])
        req=official['make_request'](p,v,[1,-1],16,.005,.005,1e-12)
        out=official['execute'](req,binary);tt,xx,vv=official['read_states'](out,p,v)
        assert abs((vv[-1,1,0]-2)/.005-(-3/(10*math.sqrt(10))+1/(6*math.sqrt(2))))<1e-10
        print('Official free affine two-hit reference passed.',flush=True);return
    from scipy.integrate import solve_ivp
    data=json.loads((DEST/'certificates.json').read_text());layers=data['families']['checkerboard']
    lags=[0.]+[float(A(d['lag']))for d in layers];p,q,idx,edges=finite_patch(lags,1.5,True)
    speed=.4*float(A(layers[-1]['sufficient_relative_speed']))
    pert=speed*normalized(np.array([.3,-.6,.7]))
    trial=[]
    for h,disturb in [(.05,False),(.1,True),(.05,True)]:
        v=np.zeros_like(p);v[:,0]=2
        if disturb:v[-1]+=pert*np.array([-1.,1,1.])
        end=1. if not disturb else 2.
        req=official['make_request'](p,v,q,48.,end,h,1e-11);req['numerics']['threadCount']=4
        out=official['execute'](req,binary);tt,xx,vv=official['read_states'](out,p,v)
        assert out['status']=='completed'
        relative=xx-(p[None,:,:]+tt[:,None,None]*[2.,0.,0.])
        expected=np.zeros((len(tt),3))
        if disturb:
            def rhs(_,state):return np.r_[state[3:],fast_direct(state[:3],lags[-1],lags[:-1],1.5,True)]
            ref=solve_ivp(rhs,[0,end],np.r_[np.zeros(3),pert],t_eval=tt,method='DOP853',rtol=1e-11,atol=1e-14,max_step=.1)
            assert ref.success
            expected=ref.y[:3].T*[-1,1,1]
        trial.append(dict(step=h,disturbed=disturb,relative_velocity=pert.tolist()if disturb else [0,0,0],
                          completed=float(tt[-1]),perturbed_max_offset=float(np.linalg.norm(relative[:,-1],axis=1).max()),
                          remaining_max_offset=float(np.linalg.norm(relative[:,:-1],axis=2).max()),
                          direct_reference_max_error=float(np.linalg.norm(relative[:,-1]-expected,axis=1).max()),
                          build=out['resolvedModel']['build']))
        print(trial[-1],flush=True)
    (DEST/'eom.json').write_text(json.dumps(trial,indent=1))


def normalized(v):return v/np.linalg.norm(v)


def fast_direct(x,position,previous,spacing,checker):
    # Both roots for each upstream site, without differentiating the potential.
    acc=np.zeros(3)
    for j,pre in enumerate(previous):
        d=position+x[0]-pre
        off=np.array(sites(d,spacing,checker));Y=x[1]-off[:,0];Z=x[2]-off[:,1]
        h=np.sqrt(d*d-3*(Y*Y+Z*Z))
        for sg in [-1,1]:
            age=(2*d+sg*h)/3
            r=np.column_stack((2*age-d,Y,Z))
            fac=Q[j]*Q[len(previous)]*off[:,2]/((1+age*age)**1.5*abs(1-2*r[:,0]/age))
            acc+=np.sum(fac[:,None]*r,axis=0)
    return acc*[-1,1,1]


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','search','enclose','eom-control','eom'])
    p.add_argument('--binary',type=Path,default=ROOT/'.tmp/smooth-six-hour/surfaces-eom/eom_borg_shadow_cli')
    a=p.parse_args()
    if a.mode=='controls':controls()
    elif a.mode=='search':search()
    elif a.mode=='enclose':compute()
    else:eom(a.binary,a.mode=='eom-control')
