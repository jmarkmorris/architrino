"""Enclose the first fold when all signals still come from the stationary past.

Every separating plane used against the continuous emission/reception triangle is
checked in 100-bit Arb, including a uniform tube around the true frozen-field flow.
The independently computed affine fold only proposes a receiver, source and bracket.
"""
import argparse
import json
from pathlib import Path
import numpy as np
from flint import arb, ctx
from scipy.special import k1
from numpy.polynomial.legendre import leggauss

ctx.prec=100
SIDE=.15
L=arb(3)/20
B=arb('1.4e-11')
LIPS=arb('6e-10')

def dot(v,w):return sum(a*b for a,b in zip(v,w))
def vec(z):return [arb(float(e)) for e in z]
def plus(u,v,a=1):return [x+a*y for x,y in zip(u,v)]
def nrm(u):return dot(u,u).sqrt()
def band(center,rad):return arb(float(center),float(rad))
def low(a):return float(np.nextafter(float(a.lower()),-np.inf))
def high(a):return float(np.nextafter(float(a.upper()),np.inf))

def field_bound():
    k=2*arb.pi()/L
    z=(-k).exp(); first=(arb.pi()/(2*k)).sqrt()*(1/(2*k)).exp()
    const=1024*4*arb.pi()/L**3
    # n=|index|_infty: at most 26 n^2 points, |k|>=k0 n.
    b=const*26*first*z*(1+z)/(1-z)**3
    # For the spatial derivative, k K1(k) decreases (derivative = -k K0).
    # The elementary majorant sqrt(k)*exp(-k+1/(2k)) is also decreasing here.
    lip=const*26*k*first*z*(1+4*z+z*z)/(1-z)**4
    assert b<B and lip<LIPS
    return (high(b),high(lip))

def supporting_normal(d,vi,vj,t):
    rel=d+(vi-vj)*t
    speed=np.linalg.norm(vj)
    parallel=np.dot(rel,vj/speed)
    perp=rel-parallel*vj/speed
    age=np.clip((np.linalg.norm(perp)/np.sqrt(speed*speed-1)-parallel)/speed,0,t)
    chord=rel+vj*age
    return chord/np.linalg.norm(chord)

def triangle(d,vi,vj,T,tube,front_only=False):
    # The norm is >= projection onto any unit vector. The lower bound minus
    # t-s is affine, so a trapezoid is covered by its four corners.
    d0=np.array([float(x) for x in d]); vii=np.array([float(x) for x in vi]);vjj=np.array([float(x) for x in vj])
    count=0
    def cover(a,b,level):
        nonlocal count
        for u in [b,(a+b)/2,a]:
            if front_only:
                chord=d0+vii*u;nvec=chord/np.linalg.norm(chord)
            else:nvec=supporting_normal(d0,vii,vjj,u)
            n=vec(nvec);length=nrm(n);n=[r/length for r in n]
            A=dot(n,d);H=dot(n,vi)-1;J=1-dot(n,vj)
            if all(A+H*arb(float(t))+J*arb(float(s))>tube for t,s in ([(a,0),(b,0)] if front_only else [(a,0),(a,a),(b,0),(b,b)])):
                count+=1
                return
        if level==45:raise RuntimeError('root-free certificate failed')
        m=(a+b)/2;cover(a,m,level+1);cover(m,b,level+1)
    cover(0.,T,0)
    return count

def regular_row(d,vi,vj,hi,acc):
    # On a root of age a, |a-d.vj| = a |1-n.vj|. Check this inequality
    # for every possible positive-emission root in the triangle by boxes.
    jmin=arb('.018');T=arb(hi);tube=arb(0,float(acc*T*T)*1.001)
    vtube=arb(0,1.001*float(B*T));count=0
    def cover(a,b,c,e,depth):
        nonlocal count
        if b<c:return
        t=arb(a).union(arb(b));s=arb(c).union(arb(e))
        age=t-s;chord=[x+t*y-s*z+tube for x,y,z in zip(d,vi,vj)]
        g=dot(chord,chord)-age**2
        if g>0 or g<0 or abs(age-dot(chord,[z+vtube for z in vj]))>jmin*age.upper():
            count+=1;return
        if depth>52:raise RuntimeError("simple-root enclosure failed")
        if b-a>e-c:
            m=(a+b)/2;cover(a,m,c,e,depth+1);cover(m,b,c,e,depth+1)
        else:
            m=(c+e)/2;cover(a,b,c,m,depth+1);cover(a,b,m,e,depth+1)
    cover(0.,hi,0.,hi,0)
    assert B+T+2*T/jmin < acc
    return count

def certify(x,v,event,radius,regular=()):
    t0,s0=event['time'],event['s'];ii,jj=event['receiver'],event['source']
    lo=t0-radius;hi=t0+radius;tube=B*arb(hi)**2
    # The search box has a large absolute cushion over double rounding (<1e-14
    # for coordinates in [0,.15), |vel| <=5). At a half-cell tie both images
    # exceed .074 in that coordinate. Only the unique nearest image can qualify.
    assert np.max(np.abs(x))<.151 and np.min(x)>=0
    min_speed=min(float(nrm(vec(w))) for w in v);max_speed=max(float(nrm(vec(w))) for w in v)
    assert min_speed>1.000001 and max_speed<5.00001 and 11.001*hi+1e-10<.074
    branch_pairs=set((r['receiver'],r['source']) for r in regular)
    changed=set(i for i,j in branch_pairs)
    assert not changed.intersection({j for i,j in branch_pairs}|{ii,jj})
    if changed:assert arb(min_speed)-arb('1e-12')-arb('.2')*arb(hi)>1
    potentials=0;covers=0;regular_boxes=0
    for i in range(len(x)):
        raw=x[i]-x;image=np.rint(raw/SIDE).astype(int)
        dfloat=raw-SIDE*image
        js=np.flatnonzero(np.max(np.abs(dfloat),axis=1)<11.001*hi+1e-10)
        vi=vec(v[i]);xi=vec(x[i])
        for j in js:
            if i==j:continue
            d=[a-b-int(k)*L for a,b,k in zip(xi,vec(x[j]),image[j])]
            vj=vec(v[j]);potentials+=1
            chosen=i==ii and j==jj
            branch_tube=arb('.2')*arb(hi)**2 if i in changed or j in changed else tube
            if (i,j) in branch_pairs:
                regular_boxes+=regular_row(d,vi,vj,hi,arb('.2'))
                # Each launch-front scalar has positive second derivative. Find
                # all of its simple zeros by trapping each preannounced one and
                # by checking its signs at the release and final endpoints.
                given=sorted(r['time'] for r in regular if (r['receiver'],r['source'])==(i,j))
                def front(t):
                    q=plus(d,vi,arb(t));z=arb(0,float(branch_tube/2)*1.001)
                    q=[a+z for a in q];return dot(q,q)-arb(t)**2
                assert (nrm(vi)-arb('.2')*arb(hi))**2-1-(nrm(d)+arb('5.01')*arb(hi))*arb('.2')>0 and front(0)>0
                rel=plus(vi,vj,-1)
                assert dot(d,d)-dot(d,rel)**2/dot(rel,rel)>branch_tube**2
                for k,t in enumerate(given):
                    sign=(-1)**k
                    assert sign*front(t-3e-6)>0 and sign*front(t+3e-6)<0
                    ti=arb(t-3e-6).union(arb(t+3e-6))
                    velerr=arb(0,float(B*ti.upper())*1.001)
                    launch_point=plus(d,vi,ti);err=arb(0,float(branch_tube/2)*1.001)
                    assert ti-dot([b+err for b in launch_point],[b+velerr for b in vj])>0
                assert (-1)**len(given)*front(hi)>0
                continue
            covers+=triangle(d,vi,vj,lo if chosen else hi,branch_tube)
            if chosen:
                row=(d,vi,vj);covers+=triangle(d,vi,vj,hi,tube,True)
    d,vi,vj=row
    T=arb(hi);S=arb(s0);chord=plus(plus(d,vi,T),vj,-S)
    assert nrm(chord)+tube < T-S
    # The derivative of the squared residual brackets the emission time throughout
    # the receiving-time interval. Componentwise position and speed tubes enclose
    # the true full-history solution up to first tangency.
    T=band(t0,1.001*radius);pos=arb(0,float(tube)*1.001);vel=arb(0,float(B)*hi*1.001)
    spread=100*radius+1e-13
    def present(s):
        q=plus(plus(d,vi,T),vj,-s);q=[a+pos for a in q]
        return q,2*((T-s)-dot(q,[a+vel for a in vj]))
    assert present(arb(s0-spread))[1]<0 and present(arb(s0+spread))[1]>0
    S=band(s0,1.001*spread)
    q,_=present(S)
    transverse=2*(dot(q,[a+vel for a in vi])-(T-S))
    assert transverse<0
    source_curve=2*(dot([a+vel for a in vj],[a+vel for a in vj])-1+arb(0,1.001*float(nrm(q)*B)))
    assert source_curve>0
    polarity=1 if (ii+jj)%2==0 else -1
    coefficient=[4*polarity*(T-S)*a/((1+dot(q,q))**arb('1.5')*(-2*transverse*source_curve).sqrt()) for a in q]
    # |source acceleration|<=B and all candidate chords <.3. This makes the
    # squared residual strictly convex throughout 0<=s<=t for every candidate.
    curvature=2*((arb(min_speed)-arb('1e-12')-B*arb(hi))**2-1-arb('.3')*B)
    assert curvature>0
    return dict(receiver=ii,source=jj,time=[lo,hi],emission=[s0-spread,s0+spread],supportingTrapezoids=covers,nearOrderedPairs=potentials,
        squaredResidualReceptionDerivativeUpper=high(transverse),squaredResidualEmissionCurvatureLower=low(curvature),
        minLaunchSpeed=min_speed,regularReceiverSources=sorted(branch_pairs),regularRootBoxes=regular_boxes,
        ordinaryIncidenceBound=.018 if regular else None,changedReceiverAccelerationBound=.2 if regular else None,
        newbornAccelerationCoefficient=[[low(a),high(a)] for a in coefficient],
        frozenMemberVelocityChangeUpper=high(B*arb(hi)),frozenMemberDepartureFromAffineUpper=high(tube/2))

def trace(x,v,p,stop,order):
    n=np.arange(-3,4);m=np.stack(np.meshgrid(n,n,n,indexing='ij'),axis=-1).reshape(-1,3)
    # One representative of each conjugate pair; retain all three shells in
    # the infinity norm to resolve the leading small Fourier signal.
    m=m[(m[:,0]>0)|((m[:,0]==0)&((m[:,1]>0)|((m[:,1]==0)&(m[:,2]>0))))]
    k=(2*np.pi/SIDE)*m;kn=np.linalg.norm(k,axis=1)
    base=np.einsum('ia,ka->ik',x,k);omega=np.einsum('ia,ka->ik',v,k)
    structure=np.einsum('ik,i->k',np.exp(-1j*base),p)
    coeff=((8*np.pi/SIDE**3)*k1(kn)/kn)[:,None]*k
    nodes,weights=leggauss(order)
    times=np.linspace(0,stop,17);dv=np.zeros((len(times),len(x),3));dx=np.zeros_like(dv);acc=np.zeros_like(dv)
    for tick,t in enumerate(times):
        acc[tick]=p[:,None]*np.einsum('ik,ka->ia',np.imag(np.exp(1j*(base+omega*t))*structure),coeff)
        for z,w in zip(nodes,weights):
            u=.5*t*(1+z)
            a=p[:,None]*np.einsum('ik,ka->ia',np.imag(np.exp(1j*(base+omega*u))*structure),coeff)
            dv[tick]+=.5*t*w*a;dx[tick]+=.5*t*w*(t-u)*a
    assert np.isfinite(dv).all() and np.isfinite(dx).all()
    return times,dv,dx,acc

def control():
    # Manufactured: speed-two source enters the related envelope at the known
    # (T,S). A receiver with speed 1.5 moves transverse to its direction;
    # prepare it to be at (1,1/8) at contact, with n·vi<1.
    v=np.array([[0.,-1.5,0.],[2.,0.,0.]])
    t=(1+np.sqrt(3)/8)/2
    x0=np.array([1.,.125+1.5*t,0.])
    d=vec(x0)
    count=triangle(d,vec(v[0]),vec(v[1]),t-1e-9,arb('1e-13'))
    assert count>0
    b,lip=field_bound();return dict(knownRootFreeTrapezoids=count,fieldBound=b,spatialDerivativeBound=lip)

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--control',action='store_true');parser.add_argument('--out',type=Path)
    parser.add_argument('--seed',type=int,default=201);parser.add_argument('--radius',type=float,default=2e-12);parser.add_argument('--trace',action='store_true')
    a=parser.parse_args()
    if a.control:print(json.dumps(control()));return
    b,lip=field_bound();data=np.loadtxt(a.out/f'start-s{a.seed}.csv',delimiter=',',skiprows=1);x,v=data[:,1:4],data[:,4:7]
    assert len(x)==1024 and np.array_equal(data[:,0],(-1)**np.arange(len(x)))
    events=json.loads((a.out/f'affine-events-s{a.seed}.json').read_text());first=next(i for i,e in enumerate(events) if e["kind"]=="interior_fold")
    r=certify(x,v,events[first],a.radius,events[:first]);r.update(fieldUpper=b,fieldLipschitzUpper=lip)
    if a.trace:
        if first:raise ValueError("use the coupled front instrument for this case")
        t,dv,dx,acc=trace(x,v,data[:,0],r['time'][0],6);_,dr,ds,_=trace(x,v,data[:,0],r['time'][0],3)
        norm=lambda w:np.linalg.norm(w,axis=-1)
        r.update(maxObservedDeltaVelocity=float(norm(dv[-1]).max()),rmsObservedDeltaVelocity=float(np.sqrt(np.mean(norm(dv[-1])**2))),
                 maxObservedDeltaPosition=float(norm(dx[-1]).max()),quadratureDifference=float(norm(dv-dr).max()))
        np.savez_compressed(a.out/f'prefix-s{a.seed}.npz',t=t,x0=x,v0=v,p=data[:,0],deltaVelocity=dv,deltaPosition=dx,acceleration=acc)
    (a.out/f'prefix-s{a.seed}-r{a.radius:g}.json').write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps(r))
if __name__=='__main__':main()
