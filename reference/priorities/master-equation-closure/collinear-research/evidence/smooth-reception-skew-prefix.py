"""Validated regular arcs and first vector wake of the specified dyadic skew release."""
import argparse
import json
import math
from pathlib import Path

from flint import arb as A
from flint import arb_series as Series
from flint import ctx


ctx.prec=128
ZERO,ONE=A(0),A(1)
SITES=[[A(0),A(0),A(0)],[A('5.3125'),A('.4375'),A(0)]]
DRIFTS=[[A('.98828125'),A(0),A(0)],[A('.98046875'),A('-.0546875'),A('-.046875')]]


def bounds(x):
    return [math.nextafter(float(x.lower()),-math.inf),math.nextafter(float(x.upper()),math.inf)]


def constant(x):
    return x[0] if isinstance(x,Series) else x


def dot(x,y):
    return sum((a*b for a,b in zip(x,y)),0)


def square(z):
    if isinstance(z,Series):
        p=z*z
        return Series([square(z[0])]+[p[k] for k in range(1,p.prec)],prec=p.prec)
    lo,hi=z.lower(),z.upper()
    lower=ZERO if lo<=0<=hi else min(lo*lo,hi*hi)
    return lower.union(max(lo*lo,hi*hi))


def norm(x):
    return sum((square(z) for z in x),ZERO).sqrt()


def plus(x,y):return [a+b for a,b in zip(x,y)]
def minus(x,y):return [a-b for a,b in zip(x,y)]
def scale(x,s):return [a*s for a in x]
def cross(x,y):return [x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0]]


def old_row(x,t,site,drift):
    q=minus(minus(x,site),scale(drift,t))
    a=1-dot(drift,drift)
    w=dot(q,drift);q2=sum((square(z) for z in q),ZERO)
    s=(square(w)+a*q2).sqrt()
    d=q2/(s-w) if constant(w)<0 else (s+w)/a
    vector=plus(q,scale(drift,d))
    den=1+square(d)
    return scale(vector,((d/s)/den)/den.sqrt()),d


def coefficients(field,t,y,order):
    # Complete normalized derivatives: coef[k] is the k-th derivative / k!.
    coeff=[[value] for value in y]
    for k in range(order):
        jet_time=Series([t,ONE],prec=k+1)
        jets=[Series(c,prec=k+1) for c in coeff]
        rhs=field(jet_time,jets)
        for c,r in zip(coeff,rhs):
            c.append((r[k] if isinstance(r,Series) else (r if k==0 else ZERO))/(k+1))
    return coeff


def polynomial(c,x):
    acc=c[-1]
    for val in reversed(c[:-1]):acc=acc*x+val
    return acc


def validated_step(field,t,y,h,order=4,pad_floor=A('.00001')):
    span=ZERO.union(h)
    first=field(t,y)
    length=abs(h).upper()
    pads=[length*(abs(a).upper()*1.1+pad_floor) for a in first]
    for _ in range(9):
        box=[a+(-r).union(r) for a,r in zip(y,pads)]
        rhs=field(t+span,box)
        if not all(a.is_finite() for a in rhs):
            raise ArithmeticError('Picard domain crosses a singular boundary')
        if all(b.contains_interior(o+span*d) for b,o,d in zip(box,y,rhs)):
            break
        pads=[max(r, length*(abs(a).upper()*1.2+pad_floor)) for r,a in zip(pads,rhs)]
    else:raise ArithmeticError('Could not enclose Picard tube')
    c=coefficients(field,t,y,order-1)
    bound=coefficients(field,t+span,box,order)
    for line,b in zip(c,bound):
        line.append(b[-1])
    if not all(z.is_finite() for line in c for z in line):
        raise ArithmeticError('Taylor remainder not finite')
    end=[polynomial(z,h).intersection(b).intersection(v+h*d) for z,b,v,d in zip(c,box,y,rhs)]
    return end,box,c,bound


def raw_chord(q,tau,W,B,k,L):
    dn=scale(minus(B,scale(k,q*q)),1/(q+tau))
    n=plus([ONE,ZERO,ZERO],dn)
    bend=dot(dn,dn)/2
    return n,q*dot(n,L)+bend,dot(n,W)-bend


def known():
    t=ZERO;y=[ZERO,ONE];h=ONE/8
    def harm(t,y):return [y[1],-y[0]]
    for _ in range(8):
        y,_,_,_=validated_step(harm,t,y,h,5);t+=h
    assert y[0].contains(ONE.sin()) and y[1].contains(ONE.cos())
    x=[A(-2),ZERO,ZERO];w=[ONE/2,ZERO,ZERO]
    accel,d=old_row(x,ZERO,[ZERO,ZERO,ZERO],w)
    # Negative incidence gives d=2/(1+.5) and denominator 1.5.
    dref=ONE*4/3;f=dref/(1+dref*dref)**A('1.5')
    assert d.overlaps(dref) and accel[0].overlaps(-f/(ONE*3/2))
    q=ONE/8
    n,S,R=raw_chord(q,q/2,[2*q,ZERO,ZERO],[q*q/2,ZERO,ZERO],
                    [ONE/2,ZERO,ZERO],[ONE,ZERO,ZERO])
    assert S.contains(q) and R.contains(2*q) and (S/R).contains(ONE/2)
    chord_age=3*q/2;response=chord_age/(1+chord_age*chord_age)**A('1.5')
    prescribed=4-response/q
    assert (2*(2*q/R)*(S*prescribed+response)).contains(8*q)
    law=LeaderEnergy();qa=[ONE,ONE/8,-ONE/5];v=[ONE*6/5,ONE/20,ONE/40];t=ONE/2
    sa,da=old_row(qa,0,law.zero,DRIFTS[0])
    other,db=old_row(plus(minus(qa,SITES[1]),scale(law.w,t)),0,law.zero,DRIFTS[1])
    energy=dot(v,v)/2+kernel_g(da)-kernel_g(db)
    _,_,speed,_,edot=law.components(qa[0],[t,*qa[1:],*v[1:],energy])
    assert speed.contains(v[0])
    qa1=[Series([x,p],prec=2) for x,p in zip(qa,v)]
    v1=[Series([p,b],prec=2) for p,b in zip(v,minus(sa,other))]
    dt=Series([t,ONE],prec=2)
    _,dsa=old_row(qa1,0,law.zero,DRIFTS[0])
    _,dsb=old_row(plus(minus(qa1,SITES[1]),scale(law.w,dt)),0,law.zero,DRIFTS[1])
    direct=dot(v1,v1)/2+kernel_g(dsa)-kernel_g(dsb)
    assert direct[1].overlaps(edot)
    affine=object.__new__(IncomingB)
    affine.position_coeff=[[ZERO,ONE/2],[ZERO,ZERO],[ZERO,ZERO]]
    affine.velocity_coeff=[[ONE/2],[ZERO],[ZERO]];affine.speed_upper=ONE/2;affine.end=5
    test_time=Series([2,1],prec=3);origin=[ZERO,ZERO,ZERO]
    _,clock,_=RecentB(affine).row(test_time,origin)
    assert (3*clock[0]).contains(4) and (3*clock[1]).contains(2) and clock[2].contains(0)
    return {'control':'passed','harmonic':[bounds(z) for z in y],
            'opposite_incidence_affine_age':bounds(d),'opposite_incidence_acceleration':bounds(accel[0]),
            'parabolic_emission_clock_derivative':bounds(S/R),'parabolic_squared_longitudinal_derivative':bounds(8*q),
            'two_drift_primitive_energy_derivative':bounds(direct[1]),'affine_implicit_source_slope':bounds(clock[1])}


def regular_pair(t,y):
    a,_=old_row(y[0:3],t,SITES[1],DRIFTS[1])
    b,_=old_row(y[6:9],t,SITES[0],DRIFTS[0])
    return y[3:6]+scale(a,-1)+y[9:12]+scale(b,-1)


def first_birth(bins,order):
    h=ONE/bins;y=SITES[0]+DRIFTS[0]+SITES[1]+DRIFTS[1];t=ZERO
    high_coeff=None
    while t<ONE:
        next_y,box,c,full=validated_step(regular_pair,t,y,h,order)
        ts=t+ZERO.union(h)
        a,d1=old_row(box[:3],ts,SITES[1],DRIFTS[1]);_,d2=old_row(box[6:9],ts,SITES[0],DRIFTS[0])
        rate=-2*dot(box[3:6],a)
        if not (d1>ts and d2>ts and norm(box[9:12])<1 and rate>0):
            raise ValueError('Initial ancient-root or increasing-speed guarantee failed')
        top=[full[i][-1] for i in range(3)]
        high_coeff=top if high_coeff is None else [u.union(v) for u,v in zip(high_coeff,top)]
        if norm(next_y[3:6]).upper()>=1:
            if not norm(next_y[3:6])>1:raise ValueError('Wake time straddles end of last step')
            dt=(1-dot(y[3:6],y[3:6]))/rate
            if not (dt>0 and dt<h):raise ValueError('Last step does not isolate birth')
            # Interval Newton on the analytically continued incoming state.
            for _ in range(6):
                mid=dt.mid()
                midv=[polynomial(cc,mid) for cc in c[3:6]]
                tube=[polynomial(cc,dt) for cc in c]
                force,_=old_row(tube[:3],t+dt,SITES[1],DRIFTS[1])
                deriv=-2*dot(tube[3:6],force)
                dt=dt.intersection(mid-(dot(midv,midv)-1)/deriv)
            at=[polynomial(cc,dt) for cc in c]
            birth=t+dt
            return birth,at,coefficients(regular_pair,birth,at,order-1),high_coeff
        y,t=next_y,t+h
    raise ValueError('First birth absent')


class EventFrame:
    def __init__(self,birth,y,coeff,highest):
        self.birth=birth;self.at=y
        self.e=y[3:6];e2=[-self.e[1],self.e[0],ZERO];e2=scale(e2,1/norm(e2))
        self.frame=[self.e,e2,cross(self.e,e2)]
        self.site=self.local(minus(plus(SITES[1],scale(DRIFTS[1],birth)),y[:3]))
        self.drift=self.local(DRIFTS[1])
        incoming=[self.local([row[k] for row in coeff[:3]]) for k in range(2,len(coeff[0]))]
        incoming.append(self.local(highest))
        self.k=[[(-1)**k*c[i] for k,c in enumerate(incoming)] for i in range(3)]
        self.lv=[[(k+2)*z for k,z in enumerate(cc)] for cc in self.k]

    def local(self,x):return [dot(a,x) for a in self.frame]

    def global_vector(self,x):
        return [dot(x,[self.frame[c][i] for c in range(3)]) for i in range(3)]

    def history(self,q):
        return [polynomial(c,q) for c in self.k],[polynomial(c,q) for c in self.lv]

    def external(self,tau,B):
        pose=plus([tau,ZERO,ZERO],B)
        row,age=old_row(pose,tau,self.site,self.drift)
        return scale(row,-1),age

    def scaled(self,q,y):
        z=y[0];P=y[1:4];h=y[4:7]
        k,L=self.history(q)
        N=scale(minus(h,k),1/(1+z));n=plus([ONE,ZERO,ZERO],scale(N,q))
        bend=q*dot(N,N)/2
        S=dot(n,L)+bend;R=dot(n,P)-bend
        E,_=self.external(q*z,scale(h,q*q))
        age=q*(1+z);g=1+age*age
        return [S/R-z]+minus(scale(plus(scale(E,S),scale(n,(1+z)/(g*g.sqrt()))),1/R),P)+minus(scale(P,S/R),scale(h,2))

    def regular(self,q,y):
        tau=y[0];w0=y[1].sqrt();W=[w0,*y[2:4]];B=y[4:7]
        k,L=self.history(q);n,S,R=raw_chord(q,tau,W,B,k,L)
        E,_=self.external(tau,B);age=q+tau;g=1+age*age
        numer=plus(scale(E,S),scale(n,age/(g*g.sqrt())))
        dn=minus(n,[ONE,ZERO,ZERO])
        scaled_inverse=1/(1+(dot(dn,W)-dot(dn,dn)/2)/w0)
        return [S/R,2*scaled_inverse*numer[0]]+scale(numer[1:3],1/R)+scale(W,S/R)

    def join(self,bins,germ_bits=15):
        q0=ONE/(2**germ_bits)
        a=[c[0] for c in self.lv]
        H=(a[0]+(a[0]**2+4).sqrt())/2
        z=a[0]/H
        P=[H,z*a[1],z*a[2]]
        center=[z]+P+scale(P,z/2)
        widths=['.00006','.0005','.0002','.0002','.00008','.00003','.00003']
        germ=[v+(1024*q0)*A(r).union(-A(r)) for v,r in zip(center,widths)]
        for i,interval in enumerate(germ):
            low=list(germ);low[i]=interval.lower()
            high=list(germ);high[i]=interval.upper()
            l=self.scaled(ZERO.union(q0),low)[i];r=self.scaled(ZERO.union(q0),high)[i]
            if not(l>0 and r<0):raise ValueError(f'Scaled vector birth face {i}: {bounds(l)} / {bounds(r)}')
        qr=ZERO.union(q0)
        if not self.external(qr*germ[0],scale(germ[4:7],qr*qr))[1]>self.birth+qr*germ[0]:
            raise ValueError('Uncovered partner source at first germ')
        y=[q0*germ[0],(q0*germ[1])**2]+scale(germ[2:4],q0)+scale(germ[4:7],q0*q0)
        q=q0
        while q.upper()<self.birth.lower():
            h=min(ONE/bins,q.lower()/128)
            last=q.upper()+h.upper()>=self.birth.lower()
            if last:h=self.birth-q
            y,box,_,_=validated_step(self.regular,q,y,h,min(7,len(self.k[0])),min(A('.00001'),q.lower()/8))
            qspan=q+ZERO.union(h);k,L=self.history(qspan)
            n,S,R=raw_chord(qspan,box[0],[box[1].sqrt(),*box[2:4]],box[4:7],k,L)
            E,age=self.external(box[0],box[4:7])
            if not (S>0 and R>0 and box[1]>0 and age>self.birth+box[0]):
                raise ValueError('First curved self or partner ledger left its admissible sector')
            xA=plus(self.at[:3],self.global_vector(plus([box[0],ZERO,ZERO],box[4:7])))
            if not xA[0]<A('.25'):
                raise ValueError('Young A emission may reach the independent B prefix')
            q+=h
            if last:break
        tau=y[0]
        pos=plus(self.at[:3],self.global_vector(plus([tau,ZERO,ZERO],y[4:7])))
        vel=plus(self.e,self.global_vector([y[1].sqrt(),*y[2:4]]))
        relative=plus(minus(self.at[:3],scale(DRIFTS[0],self.birth)),
                      plus(scale(minus(self.e,DRIFTS[0]),tau),self.global_vector(y[4:7])))
        return self.birth+tau,pos,vel,relative


def kernel_g(d):
    return 1/(1+d*d).sqrt()


def B_old_field(t,y):
    at,_=old_row(y[:3],t,SITES[0],DRIFTS[0])
    return y[3:6]+scale(at,-1)


class IncomingB:
    def __init__(self,end=5,order=10):
        seed=SITES[1]+DRIFTS[1];start=coefficients(B_old_field,ZERO,seed,order-1)
        top=None;self.minimum_front=SITES[1][0];self.speed_upper=norm(DRIFTS[1])
        for length,sign in ((end,1),(A(5),-1)):
            t=ZERO;y=seed;h=ONE*sign/16
            while abs(t)<length:
                y,box,_,coeff=validated_step(B_old_field,t,y,h,order)
                if sign==1:self.minimum_front=min(self.minimum_front,(box[0]-t-h).lower())
                self.speed_upper=max(self.speed_upper,norm(box[3:6]).upper())
                highest=[r[-1] for r in coeff[:3]]
                top=highest if top is None else [a.union(b) for a,b in zip(top,highest)]
                t+=h
        self.position_coeff=[start[i]+[top[i]] for i in range(3)]
        self.velocity_coeff=[[k*z for k,z in enumerate(c) if k] for c in self.position_coeff]
        self.end=end
        if not self.speed_upper<1:raise ValueError('Incoming B extension crossed wake')

    def eval(self,t):
        return [polynomial(c,t) for c in self.position_coeff],[polynomial(c,t) for c in self.velocity_coeff]


class RecentB:
    def __init__(self,source):
        self.source=source
        self.site=[c[0] for c in source.position_coeff]
        self.w=[c[1] for c in source.position_coeff]
        self.defpos=[[ZERO,ZERO,*c[2:]] for c in source.position_coeff]
        self.defvel=[[ZERO,*c[1:]] for c in source.velocity_coeff]
        span=A(-5).union(A(source.end))
        correction=norm([abs(polynomial(c,span)).upper() for c in self.defvel])/(1-norm(self.w))
        if not correction<A('.5'):raise ValueError('Retarded-age affine contraction is not strict')
        self.factor=(1-correction).union(1+correction)

    def affine(self,t,q,s):
        offset=[polynomial(c,s) for c in self.defpos]
        du=[polynomial(c,s) for c in self.defvel]
        rel=minus(q,offset)
        ww=dot(rel,self.w);a=1-dot(self.w,self.w);q2=sum((square(z) for z in rel),ZERO)
        disc=(square(ww)+a*q2).sqrt()
        d=q2/(disc-ww) if constant(ww)<0 else (disc+ww)/a
        r=plus(rel,scale(self.w,d));factor=1-dot(r,du)*(1/disc)
        return d,r,disc,factor,du

    def base(self,t,q):
        tc=constant(t);qc=[constant(z) for z in q]
        # A floating or midpoint guess is only a proposed location. Its
        # residual and a proven speed-defect margin enclose the actual root.
        sm=tc.mid()
        for _ in range(5):
            dd,_,_,fac,_=self.affine(tc.mid(),[x.mid() for x in qc],sm)
            sm=(sm+(tc.mid()-sm-dd)/fac).mid()
        if not A(-5)<sm<self.source.end:raise ValueError('Source-time predictor outside contraction chart')
        dd,_,_,_,_=self.affine(tc,qc,sm)
        residual=tc-sm-dd
        root=sm+residual/self.factor
        if not (root.lower()>A(-5) and root.upper()<self.source.end):
            raise ValueError(f'B source outside analytic extension {bounds(root)}')
        for _ in range(3):
            dd,_,_,_,_=self.affine(tc,qc,root)
            _,_,_,fac,_=self.affine(tc,qc,root.union(sm))
            root=root.intersection(sm+residual/fac.intersection(self.factor)).intersection(tc-dd)
        _,_,_,fac,_=self.affine(tc,qc,root)
        return root,fac.intersection(self.factor)

    def row_relative(self,t,q):
        s,factor=self.base(t,q)
        if isinstance(t,Series):
            coeff=[s]
            for k in range(1,t.prec):
                candidate=Series(coeff,prec=k+1)
                d,_,_,_,_=self.affine(t,q,candidate)
                residual=t-candidate-d
                coeff.append(residual[k]/factor)
            s=Series(coeff,prec=t.prec)
        d,r,disc,fac,du=self.affine(t,q,s)
        a=1+square(d)
        row=scale(r,(((d/disc)/fac)/a)/a.sqrt())
        return row,s,plus(self.w,du),d

    def row(self,t,x):
        row,s,v,d=self.row_relative(t,minus(minus(x,self.site),scale(self.w,t)))
        return row,s,v


class LeaderEnergy:
    def __init__(self):
        self.w=minus(DRIFTS[0],DRIFTS[1])
        self.zero=[ZERO,ZERO,ZERO]

    def components(self,qx,y):
        t,ypos,zpos,py,pz,energy=y
        qa=[qx,ypos,zpos]
        selfrow,da=old_row(qa,0,self.zero,DRIFTS[0])
        other,db=old_row(plus(minus(qa,SITES[1]),scale(self.w,t)),0,self.zero,DRIFTS[1])
        p=((energy-kernel_g(da)+kernel_g(db))*2-py*py-pz*pz).sqrt()
        x=plus(qa,scale(DRIFTS[0],t));v=plus([p,py,pz],DRIFTS[0])
        return x,v,p,minus(selfrow,other),dot(other,self.w)

    def field(self,qx,y):
        x,v,p,acc,edot=self.components(qx,y)
        return scale([ONE,y[3],y[4],acc[1],acc[2],edot],1/p)


def emission_release(frame,jt,jv,jrelative,bins):
    source=IncomingB(order=14)
    law=LeaderEnergy();p0=minus(jv,DRIFTS[0])
    qb=plus(minus(jrelative,SITES[1]),scale(law.w,jt))
    _,db=old_row(qb,0,law.zero,DRIFTS[1])
    y=[jt,*jrelative[1:],*p0[1:],dot(p0,p0)/2+kernel_g(jt)-kernel_g(db)]
    q=jrelative[0]
    def metric(qx,y):
        x,v,px,_,_=law.components(qx,y)
        axis=minus(x,SITES[1]);length=norm(axis)
        return y[0]-length,(1-dot(axis,v)/length)/px
    while q<5:
        h=min(ONE/bins,q.lower()/256)
        nxt,box,c,_=validated_step(law.field,q,y,h,7)
        qs=q+ZERO.union(h);x,v,px,_,_=law.components(qs,box)
        if not (dot(frame.e,v)>1 and x[0]-box[0]<source.minimum_front and v[0]>1
                and ((box[0]-norm(x)).upper()<0 or dot(x,v)/norm(x)>1)):
            raise ValueError('Leader left ancient-only evolution sector')
        event,rate=metric(qs,box)
        if not rate>0:raise ValueError('B release front does not increase')
        if metric(q+h,nxt)[0].upper()>=0:
            initial=metric(q,y)[0];delta=-initial/rate
            if not delta>0:raise ValueError('Partner event bracket starts beyond source edge')
            if not delta<h:
                broad=2*max(delta.upper(),h)
                _,wide,c,_=validated_step(law.field,q,y,broad,7)
                delta=-initial/metric(q+ZERO.union(broad),wide)[1]
                if not (delta>0 and delta<broad):raise ValueError('Partner event outside enlarged step')
            for _ in range(5):
                mid=delta.mid();ym=[polynomial(z,mid) for z in c];yd=[polynomial(z,delta) for z in c]
                delta=delta.intersection(mid-metric(q+mid,ym)[0]/metric(q+delta,yd)[1])
            end=[polynomial(z,delta) for z in c]
            x,v,_,_,_=law.components(q+delta,end)
            xb,vb=source.eval(end[0])
            state=[q+delta,*end[1:]]
            return end[0],(x,v,xb,vb),state,source
        y,q=nxt,q+h
    raise ValueError('B release source was not reached')


class RecentLeader:
    def __init__(self,source):
        self.B=RecentB(source);self.zero=[ZERO,ZERO,ZERO]

    def parts(self,t,y):
        q=y[:3];py,pz,energy=y[3:]
        x=plus(q,scale(DRIFTS[0],t))
        own,da=old_row(q,0,self.zero,DRIFTS[0])
        qB=plus(minus(q,SITES[1]),scale(minus(DRIFTS[0],DRIFTS[1]),t))
        other,s,vb,d=self.B.row_relative(t,qB)
        px=(2*(energy-kernel_g(da)+kernel_g(d))-py*py-pz*pz).sqrt()
        v=plus([px,py,pz],DRIFTS[0]);acc=minus(own,other)
        return x,v,s,[px,py,pz,acc[1],acc[2],dot(other,minus(DRIFTS[0],vb))]

    def field(self,t,y):return self.parts(t,y)[3]


def both_ancient_again(frame,t,y,source,bins):
    law=RecentLeader(source)
    h=ONE/bins;smax=ZERO;clear=t.lower();clear_open=True
    def metric(t,y):
        x,v,_,_=law.parts(t,y);r=minus(x,SITES[1])
        return t-norm(r),1-dot(r,v)/norm(r)
    segments=[];exits=[]
    while t<7:
        h=ONE/bins
        for attempt in range(6):
            try:
                nxt,box,c,_=validated_step(law.field,t,y,h,5)
                metric(t+h,nxt)
                break
            except (ValueError,ArithmeticError) as exc:
                if attempt==5:
                    raise ValueError(f'Young A trajectory could not advance at {bounds(t)}; state {[bounds(z) for z in y]}') from exc
                h/=2
        ts=t+ZERO.union(h)
        x,v,s,_=law.parts(ts,box)
        smax=max(smax,s.upper())
        if not (dot(frame.e,v)>1 and v[0]>1 and norm(x)>ts):
            raise ValueError('Self or forward-velocity sector lost during B emissions')
        if clear_open:
            if not ts<source.end:raise ValueError('Old-only front prefix exceeds the historical enclosure')
            xb,vb=source.eval(ts)
            if xb[0]>x[0] and xb[0]-ts>A('.25'):clear=(t+h).lower()
            else:clear_open=False
        event,derivative=metric(ts,box)
        segments.append((t,h,c))
        if event.contains(0) and derivative.contains(0):raise ValueError('Unresolved tangency at the source switch')
        if event.contains(0) and derivative<0:
            delta=ZERO.union(h);active=True
            for _ in range(5):
                mid=delta.mid();ym=[polynomial(z,mid).intersection(b) for z,b in zip(c,box)]
                value=t+mid-norm(minus(plus(ym[:3],scale(DRIFTS[0],t+mid)),SITES[1]))
                estimate=mid-value/derivative
                if not delta.overlaps(estimate):active=False;break
                delta=delta.intersection(estimate)
            if active:
                end=[polynomial(z,delta).intersection(b) for z,b in zip(c,box)]
                exits.append([t+delta,*end])
        if exits and metric(t+h,nxt)[0].upper()<0:
            merged=[xs[0] for xs in zip(*exits)]
            for entry in exits[1:]:merged=[a.union(b) for a,b in zip(merged,entry)]
            et,*end=merged
            xx=plus(end[:3],scale(DRIFTS[0],et))
            _,da=old_row(end[:3],0,law.zero,DRIFTS[0])
            px=(2*(end[5]-kernel_g(da)+kernel_g(et))-square(end[3])-square(end[4])).sqrt()
            vv=plus([px,end[3],end[4]],DRIFTS[0])
            if not smax<clear:raise ValueError(f'B receiving arrived before the latest B source: {bounds(smax)}, {bounds(clear)}')
            return et,end,xx,vv,smax,clear,segments
        y,t=nxt,t+h
    raise ValueError('B source did not return to its affine past')


def write_atlas(path,segments,et,state,bins,source,final_time,late_bins):
    law=LeaderEnergy();old=[]
    def field(t,y):
        x,v,px,a,edot=law.components(y[0],[t,*y[1:]])
        return [px,y[3],y[4],a[1],a[2],edot]
    t=et;y=state;h=ONE/bins
    while t.lower()<final_time:
        if t.lower()>5:h=ONE/late_bins
        nxt,box,c,_=validated_step(field,t,y,h,4)
        ts=t+ZERO.union(h)
        x,v,px,a,edot=law.components(box[0],[ts,*box[1:]])
        if not (v[0]>1 and dot(minus(x,SITES[1]),v)/norm(minus(x,SITES[1]))>1
                and norm(x)>ts):
            raise ValueError('Hypothetical old-sector leader lacks outward source margin')
        old.append((t,h,c));y,t=nxt,t+h
    def encode(cell):
        t,h,c=cell
        # Enclosed position Taylor coefficients. The final coefficient
        # independently bounds the derivative over the entire source cell.
        out=[]
        for w,coord in zip(DRIFTS[0],c):
            vals=list(coord);vals[0]+=w*t;vals[1]+=w;out.append([bounds(z) for z in vals])
        return [bounds(t),bounds(h),out]
    payload={'old_join':bounds(et),'A_recent':[encode(c) for c in segments],
             'A_old':[encode(c) for c in old],
             'B_old_polynomial':[[bounds(z) for z in c] for c in source.position_coeff],
             'B_speed_upper':bounds(source.speed_upper)[1],
             'pre_A_join_front_upper':2.3,'conditional_after_first_B_fold':True}
    path.write_text(json.dumps(payload,separators=(',',':'))+'\n')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('mode',choices=('known','birth','join','partner','return'))
    p.add_argument('--control',type=Path);p.add_argument('--output',type=Path,required=True)
    p.add_argument('--bins',type=int,default=256);p.add_argument('--order',type=int,default=5)
    p.add_argument('--atlas',type=Path);p.add_argument('--through',type=float,default=5.)
    p.add_argument('--late-bins',type=int,default=256);p.add_argument('--germ-bits',type=int,default=15)
    args=p.parse_args()
    if args.mode=='known':
        result=known()
    else:
        if not args.control or json.loads(args.control.read_text()).get('control')!='passed':
            raise SystemExit('Run known first')
        birth,y,coeff,high=first_birth(args.bins,args.order)
        a=[2*coeff[i][2] for i in range(3)]
        alpha=dot(y[3:6],a);H=(alpha+(alpha**2+4).sqrt())/2
        result={'time':bounds(birth),'first_state':[bounds(z) for z in y],
                'incoming_curvature':[bounds(z) for z in a],'incoming_speed_derivative':bounds(alpha),
                'outgoing_acceleration':[bounds(z) for z in plus(a,scale(y[3:6],(1+alpha/H)/alpha))],
                'highest_incoming_position_coeff':[bounds(z) for z in high],
                'order':args.order,'time_step':1/args.bins}
        if args.mode in ('join','partner','return'):
            frame=EventFrame(birth,y,coeff,high)
            jt,jx,jv,jrel=frame.join(args.bins*4,args.germ_bits)
            result['first_old_self']={'time':bounds(jt),'x':[bounds(z) for z in jx],
                                      'velocity':[bounds(z) for z in jv]}
            if args.mode in ('partner','return'):
                rt,rv,state,source=emission_release(frame,jt,jv,jrel,args.bins)
                result['first_B_release_reception']={'time':bounds(rt),'state':[[bounds(z) for z in vec] for vec in rv]}
                if args.mode=='return':
                    et,end,xx,vv,smax,clear,segs=both_ancient_again(frame,rt,state,source,args.bins)
                    result['A_final_old_rows']={'time':bounds(et),'x':[bounds(z) for z in xx],'v':[bounds(z) for z in vv],
                                                 'latest_B_emission_upper':bounds(smax)[1],'B_old_only_prefix_lower':bounds(clear)[0]}
                    if args.atlas:
                        if not (rv[0][0]-rt<A('2.3')):raise ValueError('Early A front bound fails')
                        write_atlas(args.atlas,segs,et,end,args.bins,source,args.through,args.late_bins)
    args.output.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result,indent=2))


if __name__=='__main__':main()
