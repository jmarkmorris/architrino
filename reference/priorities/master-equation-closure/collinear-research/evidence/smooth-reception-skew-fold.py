"""Enclose the first partner tangency of the dyadic skew release from validated source cells."""
import argparse
import bisect
import json
import math
from pathlib import Path

from flint import arb as A
from flint import ctx


ctx.prec=112
ZERO,ONE=A(0),A(1)
LEADER_DRIFT=A('.98828125')


def bounds(x):
    return [math.nextafter(float(x.lower()),-math.inf),math.nextafter(float(x.upper()),math.inf)]


def interval(z):
    return A(z[0]).union(A(z[1]))


def dot(a,b):return sum((x*y for x,y in zip(a,b)),ZERO)
def minus(a,b):return [x-y for x,y in zip(a,b)]
def sq(x):
    lo,hi=x.lower(),x.upper()
    return (ZERO if lo<=0<=hi else min(lo*lo,hi*hi)).union(max(lo*lo,hi*hi))
def norm2(x):return sum((sq(z) for z in x),ZERO)
def norm(x):return norm2(x).nonnegative_part().sqrt()
def plus(x,y):return [a+b for a,b in zip(x,y)]
def scale(x,a):return [a*b for b in x]
def f(d):return d/((1+sq(d))*(1+sq(d)).sqrt())
def df(d):return (1-2*sq(d))/((1+sq(d))**2*(1+sq(d)).sqrt())
def poly(c,z):
    acc=c[-1]
    for v in reversed(c[:-1]):acc=acc*z+v
    return acc


def derivative(c):
    return [i*v for i,v in enumerate(c) if i] or [ZERO]


class Cell:
    def __init__(self,t,h,position,phase):
        self.t0=t;self.h=h;self.c=position
        self.vel=[derivative(c) for c in position]
        self.acc=[derivative(c) for c in self.vel]
        self.jerk=[derivative(c) for c in self.acc]
        self.s=(t+ZERO.union(h)).intersection(phase)
        self.witness=t.mid()+h.mid()/2
        self.covers_witness=bool(t.upper()<self.witness<t.lower()+h.lower()
                                 and phase.contains(self.witness))
        self.x,self.v,self.a=self.eval(self.s)
        dt=(self.s-self.t0).intersection(ZERO.union(self.h));self.jv=[poly(c,dt) for c in self.jerk]
        self.mid_state=self.eval(self.witness)[0] if self.covers_witness else None

    def eval(self,s):
        dt=(s-self.t0).intersection(ZERO.union(self.h))
        return tuple([poly(c,dt) for c in group] for group in (self.c,self.vel,self.acc))


def hullvectors(groups):
    merged=[list(v) for v in groups[0]]
    for group in groups[1:]:
        merged=[[a.union(b) for a,b in zip(old,new)] for old,new in zip(merged,group)]
    return merged


class Fold:
    def __init__(self,cells,B,window,early_front=None):
        self.B=B;self.window=window
        self.vB=[derivative(c) for c in B]
        xr=self.receiver(window)[0]
        self.cells=[]
        self.atlas=sorted(cells,key=lambda c:float(c.s.lower()))
        self.starts=[bounds(c.s)[0] for c in self.atlas]
        self.ends=[]
        for c in self.atlas:self.ends.append(max(bounds(c.s)[1],self.ends[-1] if self.ends else -math.inf))
        self.blocks=[]
        for start in range(0,len(self.atlas),32):
            self.blocks.append(hullvectors([(c.x,c.v,c.a,c.jv) for c in self.atlas[start:start+32]]))
        if early_front is not None and not xr[0]-window>early_front:
            raise ValueError('Early leader arcs not excluded by the receiver front')
        for c in cells:
            if c.s.lower()>window.upper():continue
            if xr[0]-window>c.x[0]-c.s or c.x[0]+c.s>xr[0]+window:continue
            self.cells.append(c)
        if not self.cells:raise ValueError('No candidate source cell')

    def receiver(self,t):
        return [poly(c,t) for c in self.B],[poly(c,t) for c in self.vB]

    def source(self,s,with_jerk=False):
        lo,hi=bounds(s)
        first=bisect.bisect_left(self.ends,lo);last=bisect.bisect_right(self.starts,hi)
        sets=[];i=first
        while i<last:
            if i%32==0 and i+32<=last:
                block=self.blocks[i//32];sets.append(block if with_jerk else block[:3]);i+=32;continue
            c=self.atlas[i];i+=1
            if c.s.overlaps(s):
                use=c.s.intersection(s);data=list(c.eval(use))
                if with_jerk:data.append(c.jv)
                sets.append(data)
        if not sets:raise ValueError('No validated source at requested time')
        return hullvectors(sets)

    def signs(self,t):
        x,v=self.receiver(t);absent=True;present=False
        for c in self.cells:
            if c.s.lower()>t.upper():continue
            d=t-c.s
            G=sq(d)-norm2(minus(x,c.x))
            if G.upper()>=0:absent=False
            if c.covers_witness and c.witness<t.lower():
                witness=sq(t-c.witness)-norm2(minus(x,c.mid_state))
                if witness.lower()>0:present=True
        return absent,present

    def residual(self,t,s):
        b,vb=self.receiver(t);x,v,a=self.source(s);r=minus(b,x);d=t-s
        g=sq(d)-norm2(r);gs=2*(dot(r,v)-d)
        gt=2*(d-dot(r,vb));gst=2*(dot(vb,v)-1);gss=2*(1-norm2(v)+dot(r,a))
        return g,gs,gt,gst,gss

    def first(self):
        if not (self.signs(self.window.lower())[0] and self.signs(self.window.upper())[1]):
            raise ValueError('Selected times do not enclose entry into the young wake')
        out=[]
        for upper in (False,True):
            lo,hi=self.window.lower(),self.window.upper()
            for _ in range(27):
                m=(lo+hi)/2;absent,present=self.signs(m)
                if (present if upper else not absent):hi=m
                else:lo=m
            out.append(hi if upper else lo)
        t=out[0].union(out[1]);keep=[]
        b,vb=self.receiver(t)
        for c in self.cells:
            if c.s.lower()>t.upper():continue
            r=minus(b,c.x);d=t-c.s
            if (sq(d)-norm2(r)).contains(0) and (dot(r,c.v)-d).contains(0):
                keep.append(c.s)
        if not keep:raise ValueError('No first source maximizer')
        s=keep[0]
        for z in keep[1:]:s=s.union(z)
        for _ in range(5):
            _,gs,gt,gst,gss=self.residual(t,s)
            if not (gt>0 and gss<0 and t-s>0):
                raise ValueError(f'Fold is not uniformly regular at {bounds(t)}, {bounds(s)}, {bounds(gt)}, {bounds(gss)}')
            det=gt*gss-gs*gst
            tm,sm=t.mid(),s.mid();g0,gs0,_,_,_=self.residual(tm,sm)
            t=t.intersection(tm-(gss*g0-gs*gs0)/det)
            s=s.intersection(sm-(-gst*g0+gt*gs0)/det)
        _,_,gt,_,gss=self.residual(t,s)
        b,vb=self.receiver(t);x,v,a=self.source(s);d=t-s
        r=minus(b,x);n=[z/d for z in r]
        j=1-dot(n,vb);f=d/((1+d*d)*(1+d*d).sqrt())
        return {'reception':bounds(t),'emission':bounds(s),'age':bounds(d),
                'G_ss':bounds(gss),'G_t':bounds(gt),'receiver_jacobian':bounds(j),
                'incoming_receiver_position':[bounds(z) for z in b],'incoming_receiver_velocity':[bounds(z) for z in vb],
                'first_fold_emission_halfwidth_velocity_derivative':[bounds(-2*f*z/j) for z in n],
                'candidate_cell_count':len(self.cells)}

    def halfwidth_field(self,q,y,ancient,young_scale=ONE):
        t,m,*state=y;x,v=state[:3],state[3:]
        t0=t-m
        # Both roots have G=0. Integration by parts of the chord joining
        # them expresses |G_s|/q as a positive weighted curvature average.
        safety=[];signed_rows=[];in_receiver_clock=[]
        curvature=[ZERO,ZERO]
        for k in range(4):
            left=A(k)/2-1;right=left+ONE/2
            z=left.union(right);a,av,aa=self.source(m+q*z)
            common=2*(norm2(av)-1-dot(minus(x,a),aa))
            for j,sign in enumerate((-1,1)):
                mass=(right-left)+sign*(right*right-left*left)/2
                curvature[j]+=mass*common
        for j,sign in enumerate((-1,1)):
            s=m+sign*q;d=t0-sign*q
            if not d>0:raise ValueError('Nonpositive delay in the half-width chart')
            a,av,_=self.source(s);r=minus(x,a)
            # A physical solution remains on both equalities, hence each
            # delay is also the norm of its own chord throughout the tube.
            d=d.intersection(norm(r));n=scale(r,1/d)
            k=curvature[j]/(4*d)
            if q>0:k=k.intersection(sign*(1-dot(n,av))/q)
            den=(1-dot(n,v)).intersection((1-norm(v).upper()).union(1+norm(v).upper()))
            if not(k>0 and den>0):raise ValueError(f'Lost fold clock margin at q={bounds(q)}, t={bounds(t)}, k={bounds(k)}, den={bounds(den)}')
            safety.append(den/k);signed_rows.append(scale(n,f(d)/k));in_receiver_clock.append(scale(n,f(d)/den))
        total=safety[1]+safety[0]
        dt=2*q/total;dm=(safety[1]-safety[0])/total
        row1=scale(plus(*signed_rows),2/total)
        row2=plus(plus(*in_receiver_clock),scale(minus(in_receiver_clock[1],in_receiver_clock[0]),dm))
        fresh=[u.intersection(v) for u,v in zip(row1,row2)]
        return [dt,dm,*scale(v,dt),*minus(scale(ancient(t,x),dt),scale(fresh,young_scale))]

    def halfwidth_second(self,q,y,first,ancient,ancient_derivative,young_scale):
        t,m=y[:2];x,v=y[2:5],y[5:];dt,dm=first[:2];dx,dv=first[2:5],first[5:]
        K=[ZERO,ZERO];Kd=[ZERO,ZERO]
        for i in range(4):
            left=A(i)/2-1;right=left+ONE/2;z=left.union(right)
            a,av,aa,jerk=self.source(m+q*z,True);r=minus(x,a)
            val=2*(norm2(av)-1-dot(r,aa))
            deriv=2*((3*dot(av,aa)-dot(r,jerk))*(dm+z)-dot(dx,aa))
            for j,sign in enumerate((-1,1)):
                mass=right-left+sign*(right*right-left*left)/2
                K[j]+=mass*val;Kd[j]+=mass*deriv
        lam=[];dl=[];rows=[];derivs=[]
        for j,sign in enumerate((-1,1)):
            s=m+sign*q;ds=dm+sign;a,av,_=self.source(s);r=minus(x,a)
            d=(t-s).intersection(norm(r));dd=dt-ds;n=scale(r,1/d)
            dn=scale(minus(minus(dx,scale(av,ds)),scale(n,dd)),1/d)
            k=K[j]/(4*d)
            if q>0:k=k.intersection(sign*(1-dot(n,av))/q)
            dk=(Kd[j]/4-k*dd)/d
            b=(1-dot(n,v)).intersection((1-norm(v).upper()).union(1+norm(v).upper()))
            db=-dot(dn,v)-dot(n,dv);ll=b/k
            lam.append(ll);dl.append((db-ll*dk)/k)
            h=scale(n,f(d)/b);rows.append(h)
            derivs.append(scale(minus(plus(scale(n,df(d)*dd),scale(dn,f(d))),scale(h,db)),1/b))
        L=lam[0]+lam[1];dL=dl[0]+dl[1]
        ddt=(2-dt*dL)/L;ddm=(dl[1]-dl[0]-dm*dL)/L
        old=ancient(t,x);oldrate=ancient_derivative(t,x,dt,dx)
        fresh=plus(scale(minus(rows[1],rows[0]),ddm),plus(scale(derivs[1],1+dm),scale(derivs[0],1-dm)))
        return [ddt,ddm,*plus(scale(dv,dt),scale(v,ddt)),*minus(plus(scale(oldrate,dt),scale(old,ddt)),scale(fresh,young_scale))]

    def guard_outgoing(self,t,x,v):
        if not norm(v)<1:raise ValueError('Receiver may have reached wake speed')
        if not x[0]-t>A('2.3'):raise ValueError('Early source front not excluded')
        xa,va,_=self.source(t)
        if not (xa[0]>x[0] and va[0]>1):raise ValueError('Leader history may receive new trailer rays')
        possible=[]
        for c in self.atlas:
            if c.s.lower()>t.upper():break
            if x[0]-t>c.x[0]-c.s or c.x[0]+c.s>x[0]+t:continue
            d=(t-c.s).intersection(ZERO.union(t.upper()))
            if (sq(d)-norm2(minus(x,c.x))).upper()>=0:possible.append(c.s)
        if not possible:raise ValueError('All computed young source rays excluded')
        span=possible[0]
        for c in possible[1:]:span=span.union(c)
        a,av,aa=self.source(span)
        gss=2*(1-norm2(av)+dot(minus(x,a),aa))
        if not gss<0:raise ValueError(f'Additional source maximum cannot be excluded in {bounds(span)}: {bounds(gss)}')
        return gss.upper()


def ancient_weak(t,x):
    # The only old A row into B comes from the subwake affine prehistory.
    w=LEADER_DRIFT;a=1-w*w;r=[x[0]-w*t,x[1],x[2]]
    proj=r[0]*w;disc=(sq(proj)+a*norm2(r)).sqrt();d=(disc+proj)/a
    if not d>t:raise ValueError('A ancient source may have reached the release')
    ray=[r[0]+w*d,*r[1:]]
    return scale(ray,-f(d)/disc)


def ancient_rate(t,x,dt,dx):
    w=LEADER_DRIFT;a=1-w*w;r=[x[0]-w*t,x[1],x[2]]
    proj=r[0]*w;disc=(sq(proj)+a*norm2(r)).sqrt();d=(disc+proj)/a
    n=scale([r[0]+w*d,*r[1:]],1/d);jac=1-w*n[0]
    drift=[w,ZERO,ZERO];dr=minus(dx,scale(drift,dt));dd=dot(n,dr)/jac
    dn=scale(plus(dr,scale(minus(drift,n),dd)),1/d);old=scale(n,-f(d)/jac)
    return scale(minus(scale(old,w*dn[0]),plus(scale(n,df(d)*dd),scale(dn,f(d)))),1/jac)


def advance_fold(chart,event,bins,steps,ancient=ancient_weak,young_scale=ONE,ancient_derivative=ancient_rate,history=None):
    q=ZERO;h=ONE/bins;t=interval(event['reception']);m=interval(event['emission'])
    site=[c[0] for c in chart.B];w=[c[0] for c in chart.vB]
    def unpack(z):return [z[0],z[1],*plus(plus(site,scale(w,z[0])),z[2:5]),*plus(w,z[5:])]
    def field(q,z):
        raw=chart.halfwidth_field(q,unpack(z),ancient,young_scale)
        return raw[:2]+scale(z[5:],raw[0])+raw[5:]
    def project(q,z):
        # C+ and C- vanish. Keep the nonsingular pair (C+ + C-)/2,
        # (C+ - C-)/(2q), with its exact divided form at q=0.
        t,m=z[:2];offset=z[2:5]
        def terms(t,m):
            x=plus(plus(site,scale(w,t)),offset)
            src=[chart.source(m+sign*q) for sign in (-1,1)]
            d=[t-m+q,t-m-q];r=[minus(x,a[0]) for a in src]
            g=[sq(age)-norm2(ray) for age,ray in zip(d,r)]
            gt=[2*(age-dot(ray,w)) for age,ray in zip(d,r)]
            gs=[2*(dot(ray,a[1])-age) for age,ray,a in zip(d,r,src)]
            full=chart.source(m+(-q).union(q),True);vm=chart.source(m)[1]
            vmax=[]
            for i in range(3):
                err=abs(full[3][i]).upper()*sq(q)/6
                avg=(vm[i]+(-err).union(err)).intersection(full[1][i])
                if q>0:avg=avg.intersection((src[1][0][i]-src[0][0][i])/(2*q))
                vmax.append(avg)
            g1=dot(plus(r[0],r[1]),vmax)-2*(t-m)
            gss=2*(1-norm2(full[1])+dot(minus(x,full[0]),full[2]))
            return (g[0]+g[1])/2,g1,(gt[0]+gt[1])/2,(gs[0]+gs[1])/2,2*(dot(w,vmax)-1),gss
        for _ in range(3):
            _,_,a,b,c,d=terms(t,m);det=a*d-b*c
            if det.contains(0):break
            tm,mm=t.mid(),m.mid();g,hval,*_=terms(tm,mm)
            t=t.intersection(tm-(d*g-b*hval)/det)
            m=m.intersection(mm-(-c*g+a*hval)/det)
        return [t,m,*z[2:]]
    x,v=chart.receiver(t)
    # Evaluate the incoming deviations without subtracting two long coasts.
    dx=[poly([ZERO,ZERO,*c[2:]],t) for c in chart.B]
    dv=[poly([ZERO,*c[1:]],t) for c in chart.vB]
    y=[t,m,*dx,*dv];gss=None;block=None
    for step in range(steps):
        span=q+ZERO.union(h)
        der=field(q,y)
        pads=[h*(abs(d).upper()*1.2+A('.005')) for d in der]
        for _ in range(9):
            box=[z+(-r).union(r) for z,r in zip(y,pads)]
            rhs=field(span,box)
            if all(b.contains_interior(z+ZERO.union(h)*d) for b,z,d in zip(box,y,rhs)):break
            pads=[max(p,h*(abs(d).upper()*1.2+A('.005'))) for p,d in zip(pads,rhs)]
        else:raise ValueError(f'Outgoing Picard box failed at {bounds(q)}')
        physical=unpack(box);physical_rhs=chart.halfwidth_field(span,physical,ancient,young_scale)
        second=chart.halfwidth_second(span,physical,physical_rhs,ancient,ancient_derivative,young_scale)
        relative_second=second[:2]+plus(scale(physical_rhs[5:],physical_rhs[0]),scale(box[5:],second[0]))+second[5:]
        nxt=[(z+h*d).intersection(z+h*d0+h*h*dd/2) for z,d,d0,dd in zip(y,rhs,der,relative_second)]
        y=project(q+h,nxt);q+=h
        actual=unpack(box);block=actual if block is None else [z.union(b) for z,b in zip(actual,block)]
        if history is not None:history.append([bounds(z) for z in [actual[0],*actual[2:]]])
        if (step+1)%8==0 or step+1==steps:
            u=chart.guard_outgoing(block[0],block[2:5],block[5:]);gss=u if gss is None else max(gss,u);block=None
    dx,dv=y[2:5],y[5:];y=unpack(y)
    return {'halfwidth':bounds(q),'reception':bounds(y[0]),'source_center':bounds(y[1]),
            'position':[bounds(z) for z in y[2:5]],'velocity':[bounds(z) for z in y[5:]],
            'initial_line_position_defect':[bounds(z) for z in dx],
            'initial_line_velocity_defect':[bounds(z) for z in dv],
            'speed':bounds(norm(y[5:])),'global_source_concavity_upper':bounds(gss)[1],
            'steps':steps,'bins':bins}


def incoming_radial(chart,left,right,bins):
    """A unique closest approach of the pre-fold receiver on a fixed interval."""
    second_coeff=[derivative(c) for c in chart.vB]
    def values(t):
        x,v,a=chart.source(t);xb,vb=chart.receiver(t)
        ab=[poly(c,t) for c in second_coeff]
        q=minus(xb,x);p=minus(vb,v)
        return norm(q),dot(q,p),norm2(p)+dot(q,minus(ab,a))
    r0,s0,_=values(left);r1,s1,_=values(right)
    if not (s0<0 and s1>0):raise ValueError('Minimum lacks opposite endpoint gaps rates')
    slope=None
    for k in range(bins):
        lo=left+(right-left)*k/bins;hi=left+(right-left)*(k+1)/bins
        _,_,rate=values(lo.union(hi))
        if not rate>0:raise ValueError('Squared gap is not uniformly convex on stated window')
        slope=rate if slope is None else slope.union(rate)
    root=left.union(right)
    for _ in range(12):
        m=root.mid();_,s,_=values(m);_,_,sp=values(root)
        lower=max(slope.lower(),sp.lower());upper=min(slope.upper(),sp.upper())
        root=root.intersection(m-s/lower.union(upper))
    rr,_,h=values(root)
    return {'window':[float(left),float(right)],'time':bounds(root),'gap':bounds(rr),
            'gap_second_derivative_at_turn':bounds(h/rr),'squared_half_gap_curvature':bounds(slope),
            'initial_rate':bounds(s0/r0),'final_rate':bounds(s1/r1)}


def known():
    # Constant B and affine A: t(s)=s+sqrt(4(s-2)^2+1).
    cells=[];h=ONE/128
    for k in range(512):
        t=k*h;cells.append(Cell(t,h,[[2*t-4,A(2)],[ONE,ZERO],[ZERO,ZERO]],A(0).union(A(4))))
    chart=Fold(cells,[[ZERO],[ZERO],[ZERO]],A('2.5').union(A(3)))
    radial=incoming_radial(chart,A('1.75'),A('2.25'),32)
    assert interval(radial['time']).contains(2) and interval(radial['gap']).contains(1)
    assert interval(radial['gap_second_derivative_at_turn']).contains(4)
    found=chart.first()
    t=2+A(3).sqrt()/2;s=2-1/A(12).sqrt()
    assert interval(found['reception']).contains(t) and interval(found['emission']).contains(s)
    assert interval(found['G_ss']).contains(-6)
    for q in (ZERO,ONE/16,ONE/8):
        radical=(3+9*q*q).sqrt();tt=2+radical/2;mm=(8-tt)/3
        flow=chart.halfwidth_field(q,[tt,mm,*([ZERO]*6)],lambda t,x:[ZERO]*3)
        deriv=9*q/(2*radical)
        weighted=[ZERO]*3;weighted_rate=[ZERO]*3
        for sign in (-1,1):
            ss=mm+sign*q;d=tt-ss;r=[4-2*ss,-ONE,ZERO]
            weighted=plus(weighted,scale(r,-f(d)*3/(2*radical)))
            ds=-deriv/3+sign;dd=deriv-ds
            weighted_rate=plus(weighted_rate,plus(scale(r,27*q*f(d)/(2*radical**3)),
                scale(plus(scale([-2*ds,ZERO,ZERO],f(d)),scale(r,df(d)*dd)),-3/(2*radical))))
        assert flow[0].overlaps(deriv) and flow[1].overlaps(-deriv/3)
        assert all(v.overlaps(w) for v,w in zip(flow[5:],weighted))
        rate=chart.halfwidth_second(q,[tt,mm,*([ZERO]*6)],[deriv,-deriv/3,*([ZERO]*6)],
                                    lambda t,x:[ZERO]*3,lambda t,x,dt,dx:[ZERO]*3,ONE)
        assert rate[0].overlaps(27/(2*radical**3)) and rate[1].overlaps(-9/(2*radical**3))
        assert all(v.overlaps(w) for v,w in zip(rate[5:],weighted_rate))
    found['halfwidth_control']='affine clocks and both signed impulse terms at zero and two positive half widths'
    drift=A('.98828125');ref=ancient_weak(ZERO,[1-drift,ZERO,ZERO])
    assert ref[0].overlaps(-f(ONE)/(1-drift))
    aref=ancient_rate(ZERO,[1-drift,ZERO,ZERO],ONE,[ZERO]*3)
    assert aref[0].overlaps(df(ONE)*drift/(1-drift)**2)
    shifted=[]
    for k in range(512):
        t=k*h;shifted.append(Cell(t,h,[[2*t+4,A(2)],[ONE,ZERO],[ZERO,ZERO]],A(0).union(A(4))))
    shifted_chart=Fold(shifted,[[A(8)],[ZERO],[ZERO]],A('2.5').union(A(3)))
    out=advance_fold(shifted_chart,found,512,16,lambda t,x:[ZERO]*3,ZERO,lambda t,x,dt,dx:[ZERO]*3)
    q=ONE/32;t=2+(3+9*q*q).sqrt()/2
    assert interval(out['reception']).contains(t) and interval(out['source_center']).contains((8-t)/3)
    assert interval(out['speed']).contains(0) and out['global_source_concavity_upper']<0
    found['integrated_halfwidth_control']=out
    return {'control':'passed','affine_fold':found,'rectilinear_closest_approach':radial}


def load_atlas(path):
    data=json.loads(path.read_text());join=interval(data['old_join']);cells=[]
    last_t,last_h,_=data['A_old'][-1];last=interval(last_t)+interval(last_h)
    for name,phase in (('A_recent',A(-1).union(join.upper())),('A_old',join.lower().union(last.upper()))):
        for tt,hh,coords in data[name]:
            t,h=interval(tt),interval(hh)
            if not (t+ZERO.union(h)).overlaps(phase):continue
            cell=Cell(t,h,[[interval(z) for z in c] for c in coords],phase)
            if name=='A_recent' and cell.witness>join.lower() or name=='A_old' and cell.witness<join.upper():
                cell.covers_witness=False
            cells.append(cell)
    return cells,[[interval(z) for z in c] for c in data['B_old_polynomial']],A(data['pre_A_join_front_upper'])


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('action',choices=('known','fold','outgoing','incoming-radial'));p.add_argument('--atlas',type=Path)
    p.add_argument('--output',type=Path,required=True);p.add_argument('--control',type=Path)
    p.add_argument('--bins',type=int,default=512);p.add_argument('--steps',type=int,default=32)
    p.add_argument('--history',type=Path)
    args=p.parse_args()
    if args.action=='known':result=known()
    else:
        if not args.control or json.loads(args.control.read_text()).get('control')!='passed':
            raise SystemExit('Run known affine fold first')
        cells,B,front=load_atlas(args.atlas)
        chart=Fold(cells,B,A('3.5').union(A('4.1')),front)
        result=chart.first()
        if args.action=='incoming-radial':
            if not A('3.7')<interval(result['reception']):raise ValueError('Incoming window overlaps partner fold')
            if 'rectilinear_closest_approach' not in json.loads(args.control.read_text()):raise ValueError('Run radial control first')
            result['radial_minimum']=incoming_radial(chart,A('3.5'),A('3.7'),args.bins)
        if args.action=='outgoing':
            ledger=[] if args.history else None
            result['outgoing']=advance_fold(chart,result,args.bins,args.steps,history=ledger)
            if args.history:args.history.write_text(json.dumps(ledger,separators=(',',':'))+'\n')
        result['atlas']=str(args.atlas)
    args.output.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
