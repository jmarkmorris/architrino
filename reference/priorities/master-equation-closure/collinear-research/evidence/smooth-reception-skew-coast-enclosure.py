"""Validated regular spatial motion in transported coordinates after both self joins."""
import argparse
import importlib.util
import json
import math
from pathlib import Path

import numpy as np
from flint import arb as A, arb_mat as Mat


def load(name):
    path=Path(__file__).with_name('smooth-reception-skew-'+name+'.py')
    spec=importlib.util.spec_from_file_location(name,path);mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod);return mod


nw=load('second-wake');tr=nw.tr;pre=tr.pre;fo=tr.fold
ZERO,ONE=A(0),A(1)
bounds,interval,plus,minus,scale,dot,norm=fo.bounds,fo.interval,fo.plus,fo.minus,fo.scale,fo.dot,fo.norm
def zero3():return [ZERO]*3
def interval_vector(x):return [interval(v) for v in x]
def ident(n):return Mat([[A(i==j) for j in range(n)] for i in range(n)])
def col(x):return Mat([[v] for v in x])
def vec(m):return [m[i,0] for i in range(m.nrows())]
def symmetric(x):return (-x).union(x)

def radial(q,p,a=None):
    r=norm(q);n=scale(q,1/r);v=dot(n,p)
    if a is None:return r,v
    return r,v,(fo.norm2(p)-fo.sq(v))/r+dot(n,a)

def radial_event(t,h,radius,rate,curvature):
    at=-rate/curvature
    if not at.overlaps(ZERO.union(h)):return None
    at=at.intersection(ZERO.union(h))
    return t+at,radius+at*rate+fo.sq(at)*curvature/2


def birth_face(t,h,x,v,a0,jerk,rate):
    if not rate>0:raise ValueError('Possible speed crossing is not transverse')
    dt=(1-dot(v,v))/rate;span=ZERO.union(h)
    if not dt.overlaps(span):return None
    dt=dt.intersection(span)
    def at(z):
        zv=plus(v,plus(scale(a0,z),scale(jerk,fo.sq(z)/2)))
        zx=plus(x,plus(scale(v,z),plus(scale(a0,fo.sq(z)/2),scale(jerk,z**3/6))))
        return zx,zv
    for _ in range(5):
        m=dt.mid();_,vm=at(m);candidate=m-(dot(vm,vm)-1)/rate
        if not dt.overlaps(candidate):return None
        dt=dt.intersection(candidate)
    xb,vb=at(dt)
    if not vb[0]>0:raise ValueError('The vector birth is outside the forward chart')
    vb[0]=vb[0].intersection((1-fo.sq(vb[1])-fo.sq(vb[2])).sqrt())
    return t+dt,xb,vb


def transition(J,h):
    # Ordered Volterra integrals enclose the exact variational propagator even
    # when the time-dependent Hessians do not commute.
    n=J.nrows();I=ident(n)
    L=max(sum((abs(J[i,j]).upper() for j in range(n)),ZERO) for i in range(n))
    pad=(h*L).exp()-1
    tube=I+Mat([[symmetric(pad) for _ in range(n)] for _ in range(n)])
    if not h*L<A('.5'):raise ValueError('Requested variational slab is too large')
    for _ in range(3):
        image=I+(J*tube)*ZERO.union(h)
        tube=Mat([[tube[i,j].intersection(image[i,j]) for j in range(n)] for i in range(n)])
    P=J*J;res=I+J*h+P*(h*h/2);P=P*J
    return res+P*(h**3/6)+(P*J*tube)*(h**4/24)


def recenter(center_end,M,G,box):
    n=len(center_end);prod=M*G
    proposal=Mat([[prod[i,j].mid() for j in range(n)] for i in range(n)])
    inv=proposal.inv();new_center=[z.mid() for z in center_end];error=col(minus(center_end,new_center))
    new_width=vec(inv*error+(inv*prod)*col(box))
    new_width=[symmetric(abs(z).upper()) for z in new_width]
    return new_center,proposal,new_width


class Doubleton:
    def __init__(self,initial):
        n=len(initial);self.c=[z.mid() for z in initial];self.G=ident(n);self.Q=ident(n)
        self.origin=col([symmetric(z.rad()) for z in initial]);self.remainder=col([ZERO]*n)

    def enclosure(self):return plus(self.c,vec(self.G*self.origin+self.Q*self.remainder))

    def step(self,center_end,M):
        n=len(center_end);P=M*self.G;g=Mat([[P[i,j].mid() for j in range(n)] for i in range(n)])
        R=M*self.Q;raw=np.array([[float(R[i,j].mid()) for j in range(n)] for i in range(n)])
        # The floating QR only proposes an orientation. Its represented binary
        # matrix and its Arb inverse carry every subsequent inequality.
        U,_=np.linalg.qr(raw);Q=Mat(U.tolist());inv=Q.inv()
        c=[v.mid() for v in center_end];rem=inv*col(minus(center_end,c))+(inv*(P-g))*self.origin+(inv*R)*self.remainder
        self.remainder=col([symmetric(abs(v).upper()) for v in vec(rem)])
        self.G=g;self.Q=Q;self.c=c

    def project(self,gradient):
        row=Mat([gradient]);return (row*self.G*self.origin+row*self.Q*self.remainder)[0,0]


def row_hessian(n,v,acc,d,J,polarity):
    # F=polarity f(d)n/|J|, s=t-d, grad d=n/J at fixed reception time.
    dn=[[(A(i==j)+(v[i]-n[i])*n[j]/J)/d for j in range(3)] for i in range(3)]
    nj=dot(n,acc);dJ=[-sum((v[i]*dn[i][j] for i in range(3)),ZERO)+nj*n[j]/J for j in range(3)]
    f=fo.f(d);df=fo.df(d);weight=polarity/abs(J)
    H=[[weight*(df*n[i]*n[j]/J+f*(dn[i][j]-n[i]*dJ[j]/J)) for j in range(3)] for i in range(3)]
    # The Hessian is symmetric because the signed primitive has gradient F.
    return Mat([[H[i][j].intersection(H[j][i]) for j in range(3)] for i in range(3)])


def affine(q,w,pol):
    qw=dot(q,w);a=1-dot(w,w);disc=(fo.sq(qw)+a*fo.norm2(q)).sqrt()
    d=fo.norm2(q)/(disc-qw) if qw<0 else (disc+qw)/a
    J=disc/d;r=plus(q,scale(w,d));n=nw.normal(r,d)
    return scale(n,pol*fo.f(d)/J),row_hessian(n,w,zero3(),d,J,pol),d


class Coast:
    def __init__(self,chart,site,drift,axis,guesses):
        self.chart=chart;self.site=site;self.drift=drift;self.axis=axis
        self.pair=nw.Partner(chart,False,[s.mid() for s in guesses])
        self.law=tr.Trailer(chart,site,drift,birth_axis=axis)

    def forces(self,t,y):
        x,v=self.law.state(t,y);qa=plus(plus(minus(self.site,pre.SITES[0]),scale(minus(self.drift,pre.DRIFTS[0]),t)),y[:3])
        ai,Ha,age=affine(qa,pre.DRIFTS[0],-ONE)
        if not age>t:raise ValueError(f'Ancient partner source is not before release at {bounds(t)}, state {[bounds(z) for z in y]}')
        total,H=ai,Ha
        if self.axis is not None:
            bb,Hb,_=affine(y[:3],self.drift,ONE);total=plus(total,bb);H+=Hb
        for j in range(2):
            s,J,n,va,aa=self.pair.root(t,x,j);d=t-s
            H+=row_hessian(n,va,aa,d,J,-ONE)
            total=minus(total,scale(n,fo.f(d)/abs(J)))
        return total,H

    def slab(self,t,y,h):
        span=ZERO.union(h);initial,_=self.forces(t,y)
        pads=[h*(abs(z).upper()*1.3+A('.005')) for z in initial]
        for _ in range(8):
            vel=[z+symmetric(p) for z,p in zip(y[3:],pads)]
            xt=[z+span*v for z,v in zip(y[:3],vel)];box=xt+vel
            aa,H=self.forces(t+span,box)
            if all(v.contains_interior(z+span*f) for v,z,f in zip(vel,y[3:],aa)):break
            pads=[max(l,h*(abs(f).upper()*1.3+A('.005'))) for l,f in zip(pads,aa)]
        else:raise ValueError(f'Full coasting tube not enclosed at t={bounds(t)}, h={bounds(h)}, state={[bounds(z) for z in y]}')
        J=Mat(6,6)
        for i in range(3):
            J[i,i+3]=1
            for j in range(3):J[i+3,j]=H[i,j]
        return box,transition(J,h)

    def clocks(self,t,y):
        x,_=self.law.state(t,y)
        return [self.pair.root(t,x,j)[0] for j in range(2)]

    def observables(self,t,transport):
        whole=transport.enclosure();x,v=self.law.state(t,whole);xm,vm=self.law.state(t,transport.c)
        a,u,_=self.chart.source(t);q,p=minus(x,a),minus(v,u);qm,pm=minus(xm,a),minus(vm,u)
        axis=scale(u,1/norm(u));kin=fo.norm2(pm)/2
        g=lambda d:1/(1+fo.sq(d)).sqrt()
        def frozen(r):
            alpha=fo.norm2(u)-1;w=-dot(u,r);hh=(fo.sq(w)-alpha*fo.norm2(r)).sqrt()
            if not hh>0:raise ValueError('Tangent-line diagnostic cone not uniformly open')
            short=fo.norm2(r)/(w+hh);long=(w+hh)/alpha
            grad=zero3()
            for d in (short,long):grad=plus(grad,scale(plus(r,scale(u,d)),fo.f(d)/hh))
            return g(long)-g(short),grad
        atcenter,_=frozen(qm);_,grad=frozen(q)
        ef=kin+atcenter+transport.project(grad+p)
        young,_=self.pair.parts(t,x,v);sm=self.clocks(t,transport.c)
        ec=kin+g(t-sm[0])-g(t-sm[1])+transport.project(scale(young,-1)+p)
        jc=dot(pre.cross(qm,pm),axis)
        ji=jc+transport.project(pre.cross(p,axis)+pre.cross(axis,q))
        r,speed=radial(q,p);rc,vc=radial(qm,pm);n=scale(q,1/r)
        rr=rc+transport.project(n+zero3())
        vr=vc+transport.project(scale(minus(p,scale(n,speed)),1/r)+n)
        return {'frozen_energy':bounds(ef),'causal_energy':bounds(ec),'angular':bounds(ji),
                'gap':bounds(rr.intersection(r)),'gap_rate':bounds(vr.intersection(speed))}

    def prebirth(self,t,inlet,bins,history):
        target_h=ONE/bins;launch_bins=max(65536,bins);first_time=A(math.ceil(bounds(t)[1]*launch_bins))/launch_bins;dt=first_time-t
        y,box,c,_=pre.validated_step(self.law.field,t,inlet,dt,3)
        x,v=self.law.state(t+ZERO.union(dt),box);self.law.guard(t+ZERO.union(dt),x,v)
        def record(t,h,coords):history.append([bounds(t),bounds(h),[[bounds(v) for v in row] for row in coords]])
        cc=[]
        for i in range(3):
            z=list(c[i]);z[0]+=self.site[i]+self.drift[i]*t;z[1]+=self.drift[i];cc.append(z)
        record(t,dt,cc)
        t=first_time;transport=Doubleton(y[:6]);birth=[];steps=0;bundle=None;pieces=[]
        while t<11:
            # The nearby finite-age fold has rapidly changing third
            # derivatives. Resolve its distance in time before using the
            # ordinary mesh. The dyadic choice only sets a smaller step.
            allowed=max(1/131072,(float(t.lower())-3.83461)/256)
            h=min(target_h,A(2)**math.floor(math.log2(allowed)))
            cs=transport.c;whole=transport.enclosure();tube,M=self.slab(t,whole,h)
            end,_,_,_=pre.validated_step(self.law.field,t,cs+self.clocks(t,cs),h,3);ts=t+ZERO.union(h)
            x0,v0=self.law.state(t,whole);x,v=self.law.state(ts,tube)
            a0=self.forces(t,whole)[0];acc,jerk=self.pair.parts(ts,x,v,True)
            acc=plus(acc,fo.ancient_weak(ts,x));jerk=plus(jerk,fo.ancient_rate(ts,x,ONE,v))
            record(t,h,[[x0[i],v0[i],a0[i]/2,jerk[i]/6] for i in range(3)])
            if not norm(v)<1:
                r=birth_face(t,h,x0,v0,a0,jerk,2*dot(v,acc))
                if r:
                    et,xx,vv=r;aa,_=self.pair.parts(et,xx,vv);aa=plus(aa,fo.ancient_weak(et,xx))
                    clocks=[self.pair.root(et,xx,j)[0] for j in range(2)]
                    birth.append([et,*xx,*vv,*aa,dot(vv,aa),*clocks])
            row=[ts,*x,*v];pieces.append(row);bundle=row if bundle is None else [a.union(b) for a,b in zip(bundle,row)]
            transport.step(end[:6],M);t+=h;steps+=1
            reached=norm(self.law.state(t,transport.enclosure())[1])>1
            if steps%8==0 or reached:
                strict=bool(bundle[0].upper()<6)
                try:self.law.guard(bundle[0],bundle[1:4],bundle[4:],strict)
                except ValueError:
                    for part in pieces:self.law.guard(part[0],part[1:4],part[4:],strict)
                bundle=None;pieces=[]
            if reached:
                if not birth:raise ValueError('Increasing second wake lacks a contained time')
                merged=birth[0]
                for b in birth[1:]:merged=[a.union(d) for a,d in zip(merged,b)]
                return {'status':'strict vector birth','time':bounds(merged[0]),'position':[bounds(z) for z in merged[1:4]],
                        'velocity':[bounds(z) for z in merged[4:7]],'incoming_acceleration':[bounds(z) for z in merged[7:10]],
                        'incoming_speed_rate':bounds(merged[10]),'source_times':[bounds(z) for z in merged[11:]],'steps':steps}
        raise ValueError('Receiver did not cross wake in the claimed time range')

    def run(self,t,inlet,targets,bins,checkpoint=None,radial_window=None,separate_fronts=False):
        h=ONE/bins;first_time=A(math.ceil(bounds(t)[1]*bins))/bins
        if any(T!=ONE*round(float(T)*bins)/bins for T in targets):raise ValueError('Target times must lie on the active dyadic grid')
        seed=inlet[:6];roots=inlet[6:];dt=first_time-t
        if not dt>0:raise ValueError('Synchronization duration overlaps zero')
        y,box,_,_=pre.validated_step(self.law.field,t,inlet,dt,3)
        x,v=self.law.state(t+ZERO.union(dt),box);self.law.guard(t+ZERO.union(dt),x,v,False)
        t=first_time;transport=Doubleton(y[:6])
        S=A(math.ceil(bounds(t)[1]));results=[];bundle=None;steps=0
        final=max(targets);curvature=None;roots=[]
        while t<final:
            c=transport.c;whole=transport.enclosure();tube,M=self.slab(t,whole,h)
            cs=self.clocks(t,c);end,_,_,_=pre.validated_step(self.law.field,t,c+cs,h,3)
            ts=t+ZERO.union(h);x,v=self.law.state(ts,tube);row=[ts,*x,*v]
            if radial_window is not None and t>=radial_window[0] and t<radial_window[1]:
                a,u,ua=self.chart.source(ts);ba,_=self.forces(ts,tube)
                _,rate,dd=radial(minus(x,a),minus(v,u),minus(ba,ua))
                curvature=dd if curvature is None else curvature.union(dd)
                if not dd>0:raise ValueError(f'Possible nonconvex radial turn at {bounds(ts)}: {bounds(dd)}')
                if rate.contains(0):
                    initial=self.observables(t,transport);rd=interval(initial['gap_rate']);radius=interval(initial['gap'])
                    event=radial_event(t,h,radius,rd,dd)
                    if event is not None:roots.append(event)
            transport.step(end[:6],M)
            bundle=row if bundle is None else [a.union(b) for a,b in zip(bundle,row)]
            t+=h;steps+=1
            if steps%4==0 or any(t==T for T in targets):
                self.law.guard(bundle[0],bundle[1:4],bundle[4:7],False);bundle=None
            if any(t==T for T in targets):
                state=transport.enclosure();x,v=self.law.state(t,state)
                a,u,_=self.chart.source(t);early=self.chart.source(S)[0][0]-S
                _,ubuf,_=self.chart.source(S.union(t))
                results.append({'time':bounds(t),'position':[bounds(z) for z in x],'velocity':[bounds(z) for z in v],
                                'leader_position':[bounds(z) for z in a],'leader_velocity':[bounds(z) for z in u],
                                'source_times':[bounds(z) for z in self.clocks(t,state)],'early_end':float(S),
                                'early_front_upper':max(bounds(self.site[0])[1],bounds(early)[1]),'leader_vx_lower_after_early_end':bounds(ubuf[0])[0],
                                'leader_speed_upper_after_early_end':bounds(norm(ubuf))[1],'steps':steps})
                # Only the leader emits the two recent rays. Its front and
                # speed buffer may start before the trailer's final self join.
                if separate_fronts:
                    earlier=A(5);xa,_,_=self.chart.source(earlier)
                    _,bounds5,_=self.chart.source(earlier.union(t))
                    results[-1].update(leader_early_end=5.,leader_early_front_upper=max(2.3,bounds(xa[0]-earlier)[1]),
                                       leader_vx_lower_after_5=bounds(bounds5[0])[0],
                                       leader_speed_upper_after_5=bounds(norm(bounds5))[1])
                results[-1].update(self.observables(t,transport))
                if radial_window is not None and t>=radial_window[1]:
                    if curvature is None or not roots:raise ValueError('Requested transient radial event has no included root')
                    when,where=roots[0]
                    for tt,rr in roots[1:]:when=when.union(tt);where=where.union(rr)
                    results[-1]['convex_radial_event']={'window':[float(z) for z in radial_window],'time':bounds(when),'gap':bounds(where),
                                                        'gap_second_derivative':bounds(curvature)}
                if checkpoint:checkpoint(results)
        return results


def known():
    rr,rv,ra=radial([A(3),ZERO,ZERO],[ZERO,A(2),ZERO],[-ONE,ZERO,ZERO])
    assert rr.contains(3) and rv.contains(0) and ra.contains(ONE/3)
    t_min,r_min=radial_event(A(9),ONE,A(3)+ONE/16,-ONE/2,A(2))
    assert t_min.contains(A('9.25')) and r_min.contains(3)
    u=[ONE*3/5,ONE*4/5,ZERO];a=scale(u,ONE/8);v0=scale(u,A(31)/32);span=ONE/2
    t,xx,vv=birth_face(A(7),span,zero3(),v0,a,zero3(),(A(31)/128).union(A(33)/128))
    assert t.contains(A('7.25')) and all(z.contains(r) for z,r in zip(vv,u))
    h=ONE/8;J=Mat([[0,1],[-1,0]]);T=transition(J,h)
    C=Mat([[h.cos(),h.sin()],[-h.sin(),h.cos()]])
    assert all(T[i,j].contains(C[i,j]) for i in range(2) for j in range(2))
    c=[ZERO,ZERO];G=ident(2);w=[symmetric(ONE/4),symmetric(ONE/16)]
    for _ in range(8):c,G,w=recenter(c,T,G,w)
    box=vec(G*col(w));exact=[abs(ONE.cos())/4+abs(ONE.sin())/16,abs(ONE.sin())/4+abs(ONE.cos())/16]
    assert all(v.contains(z) and v.contains(-z) for v,z in zip(box,exact))
    centered=Doubleton([symmetric(ONE/4),symmetric(ONE/16)])
    for _ in range(8):centered.step([ZERO,ZERO],T)
    assert all(v.contains(z) and v.contains(-z) for v,z in zip(centered.enclosure(),exact))
    # Project the rotated diagonal directly in the transported basis.
    form=centered.project([ONE,ONE])
    size=abs(ONE.cos()-ONE.sin())/4+abs(ONE.cos()+ONE.sin())/16
    assert form.contains(size) and form.contains(-size)
    # Independent radial Hessian for a stationary ray at (2,0,0).
    F,H,d=affine([A(2),ZERO,ZERO],zero3(),ONE)
    assert H[0,0].overlaps(-7/(A(5)**A('2.5'))) and H[1,1].overlaps(1/A(5)**A('1.5')) and H[2,2].overlaps(H[1,1])
    a=ONE;b=A(3)**(A(2)/3);gap=(a*b*(a+b)).sqrt();cells=[];hh=ONE/32
    for k in range(450):
        s=k*hh;cells.append(fo.Cell(s,hh,[[2*s,A(2)],[ZERO],[ZERO]],ZERO.union(A(15))))
    chart=fo.Fold(cells,[[-gap,A(2)],[ZERO],[ZERO]],A(9).union(A(11)))
    t=A(10);w=pre.DRIFTS[0][0];ss=[t-gap,t-gap/3]
    law=Coast(chart,pre.SITES[0],pre.DRIFTS[0],[ONE,ZERO,ZERO],ss)
    data=law.run(t,[(2-w)*t-gap,ZERO,ZERO,2-w,ZERO,ZERO,*ss],[A(12)],64,separate_fronts=True)
    assert 5<=data[0]['leader_early_front_upper']<5.000001 and data[0]['early_end']==11.
    assert interval(data[0]['position'][0]).contains(24-gap) and interval(data[0]['velocity'][0]).contains(2)
    exact=1/(1+gap**2).sqrt()-1/(1+(gap/3)**2).sqrt()
    assert interval(data[0]['frozen_energy']).contains(exact) and interval(data[0]['causal_energy']).contains(exact)
    assert interval(data[0]['angular']).contains(0)
    assert interval(data[0]['gap']).contains(gap) and interval(data[0]['gap_rate']).contains(0)
    return {'control':'passed','transported_harmonic_box':[bounds(v) for v in box],
            'stationary_radial_hessian':bounds(H[0,0]),'exact_translating_motion':data[0]}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=('known','run','prebirth'))
    for name in ('output','control','atlas','entry'):p.add_argument('--'+name,type=Path)
    p.add_argument('--bins',type=int,default=128);p.add_argument('--targets',type=float,nargs='+',default=[18,20,22,24])
    p.add_argument('--radial-window',type=float,nargs=2)
    p.add_argument('--history',type=Path)
    a=p.parse_args()
    if a.mode=='known':result=known()
    else:
        if json.loads(a.control.read_text()).get('control')!='passed':raise ValueError('Run known controls first')
        source,B,early=fo.load_atlas(a.atlas);chart=fo.Fold(source,B,A('3.5').union(A('4.1')),early)
        data=json.loads(a.entry.read_text())
        if a.mode=='prebirth':
            start=data['outgoing'];axis=None;t=interval(start['reception']);m=interval(start['source_center']);q=interval(start['halfwidth']);ss=[m-q,m+q]
        else:
            start=data
            if start['status']!='affine self join':raise ValueError('No completed second self join')
            axis=interval_vector(start['birth_axis']);ss=interval_vector(start['source_times']);t=interval(start['time'])
        law=Coast(chart,pre.SITES[1],pre.DRIFTS[1],axis,ss)
        y=interval_vector(start['initial_line_position_defect']+start['initial_line_velocity_defect'])+ss
        def save(rows):
            a.output.write_text(json.dumps({'entry':str(a.entry),'atlas':str(a.atlas),'targets':rows},indent=2,allow_nan=False)+'\n')
        if a.mode=='prebirth':
            hist=[];result=law.prebirth(t,y,a.bins,hist);result.update({'entry':str(a.entry),'atlas':str(a.atlas)})
            if a.history:a.history.write_text(json.dumps(hist,separators=(',',':'))+'\n')
        else:result={'entry':str(a.entry),'atlas':str(a.atlas),'targets':law.run(t,y,[A(i) for i in a.targets],a.bins,save,a.radial_window,True)}
    a.output.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n');print(json.dumps(result,indent=2))


if __name__=='__main__':main()
