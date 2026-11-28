"""Interval continuation of the second vector wake on the freely released skew pair."""
import argparse
import bisect
import importlib.util
import json
from pathlib import Path
from flint import arb as A


def load(name):
    path=Path(__file__).with_name('smooth-reception-skew-'+name+'.py')
    spec=importlib.util.spec_from_file_location(name,path);mod=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod);return mod


tr=load('trailer');pre=tr.pre;fo=tr.fold
ZERO,ONE=A(0),A(1)
bounds,interval,dot,plus,minus,scale,norm=fo.bounds,fo.interval,fo.dot,fo.plus,fo.minus,fo.scale,fo.norm
sym=lambda x:(-x).union(x)
vbox=lambda data:[interval(z) for z in data]


def normal(r,d):
    out=scale(r,1/d)
    for i,z in enumerate(r):
        if z>0 or z<0:
            den=(1+sum((fo.sq(r[k]/z) for k in range(3) if k!=i),ZERO)).sqrt()
            out[i]=out[i].intersection((ONE if z>0 else -ONE)/den)
    return out


class EmitterHistory:
    def __init__(self,cells,B,fold_rows,first,event):
        self.B=B;self.V=[fo.derivative(c) for c in B];self.Acc=[fo.derivative(c) for c in self.V]
        self.first=interval(first['reception']);self.join=interval(first['outgoing']['reception']);self.birth=interval(event['time'])
        self.cells=cells;self.starts=[bounds(c.s)[0] for c in cells]
        self.ends=[];m=-1
        for c in cells:m=max(m,bounds(c.s)[1]);self.ends.append(m)
        self.fold_rows=sorted((vbox(row) for row in fold_rows),key=lambda r:bounds(r[0])[0])
        self.fbeg=[];self.fend=[];m=-1
        for row in self.fold_rows:
            self.fbeg.append(bounds(row[0])[0]);m=max(m,bounds(row[0])[1]);self.fend.append(m)

    def state(self,s,need_acc=False):
        lo,hi=bounds(s);views=[]
        if s.lower()<0:
            st=s.intersection(s.lower().union(ZERO))
            views.append((plus(pre.SITES[1],scale(pre.DRIFTS[1],st)),pre.DRIFTS[1],[ZERO]*3))
        if s.upper()>=0 and s.lower()<=self.first.upper():
            st=s.intersection(ZERO.union(self.first.upper()))
            views.append(tuple([fo.poly(c,st) for c in arr] for arr in (self.B,self.V,self.Acc)))
        if s.upper()>=self.first.lower() and s.lower()<=self.join.upper():
            for row in self.fold_rows[bisect.bisect_left(self.fend,lo):bisect.bisect_right(self.fbeg,hi)]:
                if row[0].overlaps(s):
                    if need_acc:raise ValueError('Acceleration unbounded in historical partner-fold neighborhood')
                    views.append((row[1:4],row[4:7],[ZERO]*3))
        if s.upper()>=self.join.lower():
            for c in self.cells[bisect.bisect_left(self.ends,lo):bisect.bisect_right(self.starts,hi)]:
                if c.s.overlaps(s):views.append(c.eval(c.s.intersection(s)))
        if not views:raise ValueError(f'No valid receiver history for {bounds(s)}')
        return fo.hullvectors(views)

    def means(self,b,q):
        # X(b-q)=X(b)-eq+q² integral(1-z)a(b-qz) dz.
        # V(b-q)=e-q integral a(b-qz) dz. Only the smooth local history uses these averages.
        k=[ZERO]*3;l=[ZERO]*3
        for i in range(4):
            u=A(i)/4;v=u+ONE/4;z=u.union(v)
            aa=self.state(b-q*z,True)[2]
            k=plus(k,scale(aa,v-u-(v*v-u*u)/2));l=plus(l,scale(aa,v-u))
        return k,l


class Partner:
    def __init__(self,chart,old=True,guess=None):
        self.chart=chart;self.old=old;self.guess=guess or [A('3.28'),A('7.29')]

    def root(self,t,x,j):
        sign=(-1,1)[j];s=self.guess[j]
        def geom(t,x,s):
            a,v,aa=self.chart.source(s);r=minus(x,a);d=norm(r);n=normal(r,d)
            return t-s-d,1-dot(n,v),n,v,aa
        for _ in range(4):
            g,J,_,_,_=geom(t.mid(),[z.mid() for z in x],s)
            s=(s+g/J).mid()
        self.guess[j]=s
        box=None
        for radius in ('.004','.012','.03','.08','.25','.6','1.0'):
            candidate=s+sym(A(radius));_,J,_,_,_=geom(t,x,candidate)
            if not sign*J>0:continue
            res,_,_,_,_=geom(t,x,s);nb=s+res/J
            if candidate.contains_interior(nb):box=nb;break
        if box is None:raise ValueError(f'Cannot enclose signed leader source {j} at t={bounds(t)}, guess {bounds(s)}')
        for _ in range(3):
            mid=box.mid();res,_,_,_,_=geom(t,x,mid);_,J,_,_,_=geom(t,x,box)
            box=box.intersection(mid+res/J)
        _,J,n,v,aa=geom(t,x,box)
        return box,J,n,v,aa

    def parts(self,t,x,v,rate=False):
        if self.old:
            acc=fo.ancient_weak(t,x);ar=fo.ancient_rate(t,x,ONE,v) if rate else [ZERO]*3
        else:acc=[ZERO]*3;ar=[ZERO]*3
        for j,sgn in enumerate((-1,1)):
            s,J,n,vs,aa=self.root(t,x,j);d=t-s
            if not d>0:raise ValueError('Young leader row has zero age')
            row=scale(n,-fo.f(d)/(sgn*J));acc=plus(acc,row)
            if rate:
                ds=(1-dot(n,v))/J;dd=1-ds
                dn=scale(minus(minus(v,scale(vs,ds)),scale(n,dd)),1/d)
                dJ=-dot(dn,vs)-dot(n,aa)*ds
                deriv=minus(scale(plus(scale(n,fo.df(d)*dd),scale(dn,fo.f(d))),-1/(sgn*J)),scale(row,dJ/J))
                ar=plus(ar,deriv)
        return acc,ar


class Wake:
    def __init__(self,event,history,partner):
        self.b=interval(event['time']);self.xb=vbox(event['position']);self.e=vbox(event['velocity'])
        self.a=vbox(event['incoming_acceleration']);self.history=history;self.partner=partner
        e2=[-self.e[1],self.e[0],ZERO];e2=scale(e2,1/norm(e2));self.frame=[self.e,e2,pre.cross(self.e,e2)]
    def local(self,x):return [dot(e,x) for e in self.frame]
    def globalv(self,x):return [dot(x,[e[i] for e in self.frame]) for i in range(3)]
    def state(self,y):
        tau=y[0];W=[y[1].nonnegative_part().sqrt(),*y[2:4]];B=y[4:7]
        x=plus(self.xb,self.globalv(plus([tau,ZERO,ZERO],B)));v=plus(self.e,self.globalv(W))
        return self.b+tau,x,v
    def project(self,q,y,original=False):
        if q.upper()<A('.5'):
            kk,_=self.history.means(self.b,q);height=scale(self.local(kk),fo.sq(q))
        else:
            xx=pre.SITES[1] if original else self.history.state(self.b-q)[0]
            height=plus(self.local(minus(xx,self.xb)),[q,ZERO,ZERO])
        d=y[0]+q;tr=fo.norm2(minus(y[5:7],height[1:]))
        root=(fo.sq(d)-tr).sqrt()
        if not root>0:raise ValueError('Projected self radius is not strictly forward')
        y[4]=y[4].intersection(height[0]-tr/(d+root))
        return y
    def kinematics(self,q,y,second=False):
        tau=y[0];w0=y[1].sqrt();W=[w0,*y[2:4]];B=y[4:7];d=q+tau
        if q.upper()<A('.5'):
            kk,ll=self.history.means(self.b,q);k,l=self.local(kk),self.local(ll)
            height=scale(k,fo.sq(q));source_v=minus([ONE,ZERO,ZERO],scale(l,q))
        else:
            xx,vv,_=self.history.state(self.b-q);ss=self.local(minus(xx,self.xb))
            height=plus(ss,[q,ZERO,ZERO]);source_v=self.local(vv)
        nt=scale(minus(B[1:],height[1:]),1/d);nt2=fo.norm2(nt)
        np=(1-nt2).sqrt();tilt=nt2/(1+np);n=[np,*nt];dn=[-tilt,*nt]
        if not 1+(B[0]-height[0])/d>0:raise ValueError('Self normal leaves its forward chart')
        if q.upper()<A('.5'):S=q*dot(n,l)+tilt
        else:S=(1-source_v[0]+source_v[0]*tilt-dot(nt,source_v[1:])).intersection((1-norm(vv).upper()).union(1+norm(vv).upper()))
        R=dot(n,W)-tilt
        if not (S>0 and R>0):raise ValueError(f'Self root lost regularity at q={bounds(q)}, t={bounds(tau+self.b)}, S={bounds(S)}, R={bounds(R)}, y={[bounds(z) for z in y]}')
        t,x,v=self.state(y);ext,de=self.partner.parts(t,x,v,second);E=self.local(ext)
        dt=S/R;numer=plus(scale(E,S),scale(n,fo.f(d)));dw=scale(numer,1/R)
        inverse_scaled=1/(1+(dot(dn,W)-tilt)/w0)
        first=[dt,2*inverse_scaled*numer[0],*dw[1:],*scale(W,dt)]
        if not second:return first,None
        aa=self.local(self.history.state(self.b-q,True)[2])
        vc=plus([ONE,ZERO,ZERO],W)
        dnq=scale(plus(scale(minus(vc,n),dt),minus(source_v,n)),1/d)
        dS=dot(n,aa)-dot(dnq,source_v);dR=dot(dnq,vc)+dot(n,dw)
        ddt=(dS-dt*dR)/R
        dnum=plus(plus(scale(E,dS),scale(self.local(de),S*dt)),plus(scale(n,fo.df(d)*(1+dt)),scale(dnq,fo.f(d))))
        ddw=scale(minus(dnum,scale(dw,dR)),1/R)
        return first,[ddt,2*(fo.sq(dw[0])+w0*ddw[0]),*ddw[1:],*plus(scale(dw,dt),scale(W,ddt))]

    def scaled(self,q,y):
        z=y[0];P=y[1:4];B=y[4:7]
        k,l=self.history.means(self.b,q);k,l=self.local(k),self.local(l)
        N=scale(minus(B,k),1/(1+z));n=plus([ONE,ZERO,ZERO],scale(N,q))
        bend=q*fo.norm2(N)/2;S=dot(n,l)+bend;R=dot(n,P)-bend
        t=self.b+q*z;x=plus(self.xb,self.globalv(plus([q*z,ZERO,ZERO],scale(B,fo.sq(q)))))
        v=plus(self.e,self.globalv(scale(P,q)));E=self.local(self.partner.parts(t,x,v)[0]);d=q*(1+z)
        return [S/R-z,*minus(scale(plus(scale(E,S),scale(n,(1+z)/((1+fo.sq(d))**A('1.5')))),1/R),P),
                *minus(scale(P,S/R),scale(B,2))]

    def germ(self,bits):
        q=ONE/(2**bits);a=self.local(self.a);alpha=a[0];H=(alpha+(alpha*alpha+4).sqrt())/2
        z=alpha/H;P=[H,z*a[1],z*a[2]];mid=[z,*P,*scale(P,z/2)]
        widths=[A('.002')+A('.02')*z,A('.018'),A('.008'),A('.008'),A('.002')+A('.02')*alpha,
                A('.001')+A('.006')*z,A('.001')+A('.006')*z]
        box=[v+sym(A(w)) for v,w in zip(mid,widths)];span=ZERO.union(q)
        for i in range(7):
            left=list(box);right=list(box);left[i]=box[i].lower();right[i]=box[i].upper()
            l=self.scaled(span,left)[i];r=self.scaled(span,right)[i]
            if not(l>0 and r<0):raise ValueError(f'Second-birth inward face {i} fails, {bounds(l)} / {bounds(r)}')
        return q,[q*box[0],fo.sq(q*box[1]),*scale(box[2:4],q),*scale(box[4:7],q*q)]

    def run(self,bits,bins,until,guard=None,radial_turn=False):
        q,y=self.germ(bits);steps=0;bundle=None;self_old=False;germ=tuple(y)
        turns=[];initial_gap_rate=final_gap_rate=None
        def radial_state(state):
            tt,xx,vv=self.state(state);xa,va,aa=self.partner.chart.source(tt)
            delta=minus(xx,xa);p=minus(vv,va);rr=norm(delta);nr=scale(delta,1/rr)
            return tt,rr,dot(p,nr),nr,p,aa
        if radial_turn:
            starting=[ZERO.union(z) for z in y]
            initial_gap_rate=radial_state(starting)[2]
            if not initial_gap_rate>0:raise ValueError('Initial spatial gap need not be opening at the second self birth')
        if guard:
            tau=ZERO.union(y[0]);ww=ZERO.union(y[1]);initial=[tau,ww,*[ZERO.union(z) for z in y[2:]]]
            tt,xx,vv=self.state(initial);guard(tt,xx,vv,False)
        while q.lower()<until:
            h=min(ONE/bins,q.lower()/64)
            last=until>=self.b.lower() and q.upper()+h.upper()>=self.b.lower()
            if last:h=self.b-q
            final=not last and q.upper()+h.upper()>=until
            if final:h=A(until)-q
            span=q+ZERO.union(h);d0,_=self.kinematics(q,y)
            floor=min(A('.000001'),q.lower()/20)
            pads=[h.upper()*(abs(d).upper()*1.2+floor) for d in d0]
            for _ in range(10):
                box=[z+sym(p) for z,p in zip(y,pads)];d,_=self.kinematics(span,box)
                if all(z.contains_interior(a+ZERO.union(h)*f) for z,a,f in zip(box,y,d)):break
                pads=[max(p,h.upper()*(abs(f).upper()*1.3+floor)) for p,f in zip(pads,d)]
            else:raise ValueError(f'Newborn tube fails at {bounds(q)}')
            try:_,dd=self.kinematics(span,box,True)
            except ValueError as exc:
                if 'historical partner-fold neighborhood' not in str(exc):raise
                dd=None
            candidate=[a+h*f for a,f in zip(y,d)]
            if not all(z.is_finite() for z in candidate):raise ValueError(f'Nonfinite interval Euler at {bounds(q)}, first derivatives {[bounds(z) for z in d]}')
            if dd:
                candidate=[a.intersection(z+h*f0+fo.sq(h)*der/2) if der.is_finite() and f0.is_finite() else a
                           for a,z,f0,der in zip(candidate,y,d0,dd)]
            if radial_turn:
                tt,rr,rate,nr,rel,aa=radial_state(box)
                if rate.contains(0):
                    acc=self.globalv([d[1]/(2*box[1].sqrt()*d[0]),d[2]/d[0],d[3]/d[0]])
                    second=(fo.norm2(rel)-fo.sq(rate))/rr+dot(nr,minus(acc,aa))
                    if not second<0:raise ValueError('Spatial maximum lacks a strictly inward radial acceleration')
                    turns.append((tt,rr,second))
            if not all(z.is_finite() for z in candidate):raise ValueError(f'Invalid Taylor intersection at {bounds(q)}, d0={[bounds(z) for z in d0]}, dd={[bounds(z) for z in dd]}')
            q=self.b if last else q+h;y=self.project(q,candidate,last);steps+=1
            t,xx,vv=self.state(box)
            if guard:
                phase=[t,*xx,*vv];bundle=phase if bundle is None else [a.union(b) for a,b in zip(bundle,phase)]
                if steps%64==0 or last or q.lower()>=until:
                    guard(bundle[0],bundle[1:4],bundle[4:7],False);bundle=None
            if last:self_old=True;break
            if final:break
        t,x,v=self.state(y)
        result={'status':'affine self join' if self_old else 'regular newborn self','q':bounds(q),'time':bounds(t),
                'position':[bounds(z) for z in x],'velocity':[bounds(z) for z in v],
                'state':[bounds(z) for z in y],'germ_box':[bounds(z) for z in germ],'steps':steps}
        if radial_turn:
            final_gap_rate=radial_state(y)[2]
            if not (turns and final_gap_rate<0):raise ValueError('Spatial maximum lacks endpoints of opposing radial velocity')
            tt,rr,ddot=turns[0]
            for t1,r1,a1 in turns[1:]:tt=tt.union(t1);rr=rr.union(r1);ddot=ddot.union(a1)
            result['radial_maximum']={'time':bounds(tt),'gap':bounds(rr),'gap_second_derivative_where_zero_possible':bounds(ddot),
                                      'initial_gap_rate':bounds(initial_gap_rate),'final_gap_rate':bounds(final_gap_rate)}
        if self_old:
            result['source_times']=[bounds(self.partner.root(t,x,j)[0]) for j in range(2)]
            # Retain the displacement defect without subtracting two copies of the final clock.
            tau=y[0];B=self.globalv(y[4:7]);dx=plus(minus(minus(self.xb,pre.SITES[1]),scale(pre.DRIFTS[1],self.b)),
                plus(scale(minus(self.e,pre.DRIFTS[1]),tau),B))
            result['initial_line_position_defect']=[bounds(z) for z in dx]
            result['initial_line_velocity_defect']=[bounds(z) for z in minus(v,pre.DRIFTS[1])]
            result['birth_axis']=[bounds(z) for z in self.e]
        return result


def known():
    b=A(3);H=(1+A(5).sqrt())/2
    class Quadratic:
        def state(self,s,need_acc=False):
            z=s-b
            return [z+fo.sq(z)/2,ZERO,ZERO],[1+z,ZERO,ZERO],[ONE,ZERO,ZERO]
        def means(self,b,q):return [ONE/2,ZERO,ZERO],[ONE,ZERO,ZERO]
    class External:
        class Reference:
            def source(self,t):
                v=1+H/256
                return [1+v*(t-b),ZERO,ZERO],[v,ZERO,ZERO],[ZERO]*3
        chart=Reference()
        def parts(self,t,x,v,rate=False):
            dt=t-b;den=1+H**4*fo.sq(dt)
            return [H*H-H/den**A('1.5'),ZERO,ZERO],[3*H**5*dt/den**A('2.5'),ZERO,ZERO]
    ev={'time':[3,3],'position':[[0,0]]*3,'velocity':[[1,1],[0,0],[0,0]],
        'incoming_acceleration':[[1,1],[0,0],[0,0]]}
    mech=Wake(ev,Quadratic(),External())
    for q in (ONE/256,ONE/16):
        exact=[q/H,fo.sq(H*q),ZERO,ZERO,fo.sq(q)/2,ZERO,ZERO]
        d,dd=mech.kinematics(q,exact,True)
        for v,r in zip(d,[1/H,2*H*H*q,ZERO,ZERO,q,ZERO,ZERO]):assert v.overlaps(r)
        for v,r in zip(dd,[ZERO,2*H*H,ZERO,ZERO,ONE,ZERO,ZERO]):assert v.overlaps(r)
    flow=mech.run(12,4096,ONE/128,radial_turn=True)
    assert interval(flow['time']).contains(b+1/(128*H)) and interval(flow['velocity'][0]).contains(1+H/128)
    assert interval(flow['radial_maximum']['time']).contains(b+1/(256*H))
    assert interval(flow['radial_maximum']['gap']).contains(1+ONE/(2*256**2))
    h=ONE/64;cells=[fo.Cell(i*h,h,[[2*i*h+4,A(2)],[ONE,ZERO],[ZERO,ZERO]],ZERO.union(A(4))) for i in range(256)]
    chart=fo.Fold(cells,[[A(8)],[ZERO],[ZERO]],A('2.5').union(A(3)))
    law=Partner(chart,False,[A('1.3'),A(2)]);x=[A(8),ZERO,ZERO];v=[ZERO]*3
    a,ar=law.parts(A(3),x,v,True);j=pre.Series([3,1],prec=2)
    m=(8-j)*A(1)/3;q=(4*(j-2)**2-3).sqrt()/3
    ref=[ZERO]*3
    for sign in (-1,1):
        s=m+sign*q;d=j-s;r=[4-2*s,-ONE,ZERO]
        denom=1-2*r[0]/d
        ref=minus(ref,scale(r,1/((1+d*d)*(1+d*d).sqrt()*(sign*denom))))
    assert all(u.overlaps(v[0]) for u,v in zip(a,ref))
    assert all(u.overlaps(v[1]) for u,v in zip(ar,ref))
    return {'control':'passed','prescribed_parabolic_self':flow,'affine_pair_acceleration':[bounds(z) for z in a],
            'affine_pair_acceleration_rate':[bounds(z) for z in ar]}


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('mode',choices=('known','run'));p.add_argument('--output',type=Path,required=True)
    for name in ('control','atlas','first','fold-history','regular-history','event'):p.add_argument('--'+name,type=Path)
    p.add_argument('--germ-bits',type=int,default=16);p.add_argument('--bins',type=int,default=512);p.add_argument('--until',type=float,default=10)
    p.add_argument('--radial-turn',action='store_true')
    a=p.parse_args()
    if a.mode=='known':out=known()
    else:
        if json.loads(a.control.read_text()).get('control')!='passed':raise ValueError('Run two geometric controls first')
        source,B,early=fo.load_atlas(a.atlas);chart=fo.Fold(source,B,A('3.5').union(A('4.1')),early)
        first=json.loads(a.first.read_text());event=json.loads(a.event.read_text());b=interval(event['time'])
        if event.get('status')!='strict vector birth':raise ValueError('Input is not an enclosed wake')
        trace=json.loads(a.regular_history.read_text());phase=interval(first['outgoing']['reception']).lower().union(b.upper())
        bcells=[]
        for tm,h,rows in trace:
            tt=interval(tm);hh=interval(h)
            if (tt+ZERO.union(hh)).overlaps(phase):bcells.append(fo.Cell(tt,hh,[vbox(row) for row in rows],phase))
        bh=EmitterHistory(bcells,B,json.loads(a.fold_history.read_text()),first,event)
        old=Partner(chart,True,[interval(s).mid() for s in event['source_times']]);mech=Wake(event,bh,old)
        guard=tr.Trailer(chart,pre.SITES[1],pre.DRIFTS[1]).guard
        out=mech.run(a.germ_bits,a.bins,A(a.until),guard,a.radial_turn)
        out.update({'atlas':str(a.atlas),'first':str(a.first),'event':str(a.event),'regular_history':str(a.regular_history),'fold_history':str(a.fold_history)})
    a.output.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n');print(json.dumps(out,indent=2))


if __name__=='__main__':main()
