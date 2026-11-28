"""First young partner fold at the 3/16 rescaling, using only its incoming side."""
import argparse
import json
from pathlib import Path
import runpy
from flint import arb as A,arb_series as Series,ctx

core=runpy.run_path(str(Path(__file__).with_name('smooth-skew-gap-continuation.py')))
pre=core['pre'];ZERO=A(0);ONE=A(1);O=[ZERO]*3;dot=pre.dot;sq=pre.square
wA,wB=pre.DRIFTS;dw=pre.minus(wA,wB);beta=1-dot(wB,wB)
bounds=pre.bounds


def inv(x):return x.inv() if isinstance(x,Series) else 1/x


class BSource(pre.RecentB):
    """Validated local history of the subwake B emitter, s in [-.05,.78]."""
    def __init__(self):
        n=17;z0=[*pre.SITES[1],*wB];coeff=pre.coefficients(pre.B_old_field,ZERO,z0,n-1)
        high=None
        for direction,steps in ((-1,4),(1,51)):
            t=ZERO;z=z0;h=A(direction)/64
            for _ in range(steps):
                z,box,_,top=pre.validated_step(pre.B_old_field,t,z,h,n)
                block=[row[-1] for row in top[:3]]
                high=block if high is None else [a.union(b) for a,b in zip(high,block)]
                t+=h
        self.site=pre.SITES[1];self.w=wB
        position=[c+[v] for c,v in zip(coeff[:3],high)]
        self.defpos=[[ZERO,ZERO,*c[2:]] for c in position]
        self.defvel=[[ZERO,*[k*a for k,a in enumerate(c) if k>=2]] for c in position]
        self.domain=A('-.05').union(A('.78'))
        cap=pre.norm([abs(pre.polynomial(c,self.domain)).upper() for c in self.defvel])/(1-pre.norm(wB))
        print('corr',bounds(cap),[bounds(pre.polynomial(c,self.domain)) for c in self.defvel],flush=True)
        assert cap<A('.95')
        self.factor=(1-cap).union(1+cap)
        self.speed_upper=(pre.norm(wB)+cap*(1-pre.norm(wB))).upper();assert self.speed_upper<1
    def base(self,t,q):
        tc=pre.constant(t);qc=[pre.constant(a) for a in q]
        midt=tc.mid();midq=[x.mid() for x in qc]
        sm=(midt-self.affine(midt,midq,ZERO)[0]).mid()
        for _ in range(7):
            d,_,_,f,_=self.affine(midt,midq,sm)
            sm=(sm+(midt-sm-d)/f).mid()
        if not self.domain.contains(sm):raise ArithmeticError(('uncovered trial emission',bounds(sm)))
        d,_,_,_,_=self.affine(tc,qc,sm);res=tc-sm-d
        src=sm+res/self.factor
        if not self.domain.contains_interior(src):raise ArithmeticError('source extension too short for candidate tube')
        for _ in range(3):
            dd,_,_,_,_=self.affine(tc,qc,src)
            _,_,_,f,_=self.affine(tc,qc,src.union(sm))
            src=src.intersection(sm+res/f.intersection(self.factor)).intersection(tc-dd)
        _,_,_,fac,_=self.affine(tc,qc,src)
        return src,fac.intersection(self.factor)


SOURCE=None


def state(t,z,moving):
    q=z[:3];py,pz,E=z[3:6]
    own,da=pre.old_row(q,ZERO,O,wA)
    qB=pre.minus(pre.plus(q,pre.scale(dw,t)),pre.SITES[1])
    implicit=moving and len(z)==6
    if implicit:
        other,s,vb,d=SOURCE.row_relative(t,qB)
        xi=pre.minus(vb,wB)
        rel=pre.minus(qB,[pre.polynomial(c,s) for c in SOURCE.defpos])
        chord=pre.plus(rel,pre.scale(wB,d));den=(d-dot(chord,vb)).intersection(d*(1-SOURCE.speed_upper).union(1+SOURCE.speed_upper)) if not isinstance(d,Series) else d-dot(chord,vb)
    else:
        delta=z[6:9] if moving else O;xi=z[9:12] if moving else O
        rel=pre.minus(qB,delta)
        k=dot(rel,wB);rr=sum((sq(x) for x in rel),ZERO);h=(sq(k)+beta*rr).sqrt()
        d=rr*inv(h-k) if pre.constant(k)<0 else (h+k)/beta
        chord=pre.plus(rel,pre.scale(wB,d));den=h-dot(chord,xi);fac=d*inv(den)
        T=1+sq(d);other=pre.scale(chord,fac*inv(T)*inv(T.sqrt()))
    px=(2*(E-pre.kernel_g(da)+pre.kernel_g(d))-sq(py)-sq(pz)).sqrt()
    p=[px,py,pz];x=pre.plus(q,pre.scale(wA,t));v=pre.plus(p,wA)
    acc=pre.minus(own,other);s=t-d
    out=[*p,*acc[1:],dot(other,pre.minus(dw,xi))]
    if len(z)==6:return out,x,v,acc,s,d,den
    if moving:
        B=pre.plus(pre.plus(pre.SITES[1],pre.scale(wB,s)),delta)
        Bacc=pre.scale(pre.old_row(B,s,O,wA)[0],-1)
        rate=(d-dot(chord,v))*inv(den)
        out+=pre.scale([*xi,*Bacc],rate)
    else:out+=O+O
    return out,x,v,acc,s,d,den


def release_metric(t,z):
    q=pre.minus(pre.plus(z[:3],pre.scale(wA,t)),pre.SITES[1])
    return sq(t)-sum((sq(v) for v in q),ZERO)


def sign_mode(t,z):
    g=release_metric(t,z)
    return True if g>0 else False if g<0 else None


def both_field(t,z):
    m=sign_mode(t,z)
    if m is not None:return state(t,z,m)[0]
    return [a.union(b) for a,b in zip(state(t,z,False)[0],state(t,z,True)[0])]


def picard(t,z,h):
    span=ZERO.union(h);limit=t+span;first=both_field(t,z)
    pads=[h*(abs(d).upper()*1.15+A('.00001')) for d in first]
    for _ in range(12):
        box=[a+A(0,r.upper()) for a,r in zip(z,pads)]
        rhs=both_field(limit,box)
        if not all(a.is_finite() for a in rhs):raise ArithmeticError('nonfinite Picard range')
        if all(a.contains_interior(b+span*f) for a,b,f in zip(box,z,rhs)):return box
        pads=[max(r,h*(abs(d).upper()*1.2+A('.00001'))) for r,d in zip(pads,rhs)]
    raise ArithmeticError('Picard enclosure inconclusive')


class ACell:
    def __init__(self,t,h,box,modes,coeff):
        self.t=t;self.h=h;self.box=box;self.modes=modes;self.coeff=coeff
        self.span=t+ZERO.union(h)
    def values(self,u):
        u=u.intersection(self.span);dt=(u-self.t).intersection(ZERO.union(self.h))
        z=self.box if self.coeff is None else [pre.polynomial(c,dt).intersection(b) for c,b in zip(self.coeff,self.box)]
        vals=[state(u,z,m)[1:4] for m in self.modes]
        return vals[0] if len(vals)==1 else [[x.union(y) for x,y in zip(a,b)] for a,b in zip(vals[0],vals[1])]


def B_atlas(end,bins):
    t=ZERO;z=pre.SITES[1]+wB;h=ONE/bins;out=[];minfront=pre.SITES[1][0]
    while t<end:
        step=min(h,end-t);nxt,box,c,_=pre.validated_step(pre.B_old_field,t,z,step,9)
        assert pre.norm(box[3:])<1
        minfront=min(minfront,(box[0]-t-step).lower());out.append((t,step,c))
        t+=step;z=nxt
    return out,minfront


def bvalue(at,time):
    ls=[]
    for t,h,coeff in at:
        if not (t+ZERO.union(h)).overlaps(time):continue
        dt=(time-t).intersection(ZERO.union(h))
        ls.append([pre.polynomial(c,dt) for c in coeff])
    assert ls
    box=ls[0]
    for row in ls[1:]:box=[a.union(b) for a,b in zip(box,row)]
    return box[:3],box[3:]


def A_atlas(rec,bins,end,front,focus):
    (jt,),x0,v0,q=[list(map(A,vec)) for vec in rec['joint_balls']]
    e=list(map(A,rec['birth_direction']))
    P=pre.minus(v0,wA)
    rel=pre.minus(pre.plus(q,pre.scale(dw,jt)),pre.SITES[1])
    dB=pre.old_row(rel,ZERO,O,wB)[1]
    z=[*q,*P[1:],dot(P,P)/2+pre.kernel_g(jt)-pre.kernel_g(dB),*O,*O]
    # The self derivative just after the zero-time source switch is large.
    # Advance in strictly increasing comoving axial displacement on these
    # first old-only arcs. Their forward front is below q_x<.081.
    law=pre.LeaderEnergy();Q=q[0]
    hstate=[jt,*q[1:],*P[1:],z[5]]
    while Q.upper()<A('.08'):
        hh=min(ONE/bins,Q.lower()/128,A('.08')-Q)
        hstate,bb,_,_=pre.validated_step(law.field,Q,hstate,hh,8)
        qs=Q+ZERO.union(hh);xx,vv,pp,_,_=law.components(qs,bb)
        assert vv[0]>1 and dot(e,vv)>1 and pre.norm(pre.minus(xx,pre.SITES[1]))>bb[0]
        assert dot(xx,vv)>pre.norm(xx) and qs.upper()<A('.081')
        Q+=hh
    t=hstate[0];z=[Q,*hstate[1:],*O,*O]
    step=ONE/bins;cells=[];switches=[];max_emit=ZERO;last_mode=False
    alive_max=None
    while t.upper()<end:
        local_step=step if t.lower()<ONE else max(step,ONE/256)
        if t.lower()>8:local_step=max(local_step,ONE/32)
        h=min(local_step,end-t)
        if t.lower()>A('.72') and len(z)>6:z=z[:6]
        # The affine self row at its first old source varies on the tiny
        # initial comoving displacement scale.
        h=min(h,max(pre.constant(z[0]).lower()/16,A('.0000001')))
        if len(cells)%256==0:print('A step',len(cells),bounds(t),[float(x.rad()) for x in z[:6]],flush=True)
        if len(cells)>22000:raise ArithmeticError('Unresolved clock transition width')
        if h<=0:break
        while True:
            try:
                box=picard(t,z,h);u=t+ZERO.union(h);mode=sign_mode(u,box)
                if mode is None and h>ONE/2**24:h/=2;continue
                if mode is None:
                    nstate=[a+h*d for a,d in zip(z,both_field(u,box))];c=None
                    modes=(False,True)
                else:
                    cur=z if mode or len(z)==6 else z[:6]+O+O
                    rhs=lambda tt,zz:state(tt,zz,mode)[0]
                    nstate,_,c,_=pre.validated_step(rhs,t,cur,h,8)
                    modes=(mode,)
                for m in modes:
                    _,x,v,acc,ss,d,den=state(u,box,m)
                    if not(d>0 and den>0 and v[0]>1 and dot(e,v)>1 and dot(x,v)>pre.norm(x)):
                        raise ArithmeticError(('trajectory margins',bounds(d),bounds(den),bounds(v[0])))
                break
            except (ArithmeticError,ValueError):
                h/=2
                if h<ONE/2**40:
                    raise ArithmeticError(('singular or inclusion loss',bounds(t),[bounds(v) for v in z],mode if 'mode' in locals() else None))
        z=nstate
        if mode is None:switches.append(u)
        cell=ACell(t,h,box,modes,c);cells.append(cell)
        for m in modes:
            _,x,v,acc,s,d,den=state(u,box,m)
            assert d>0 and den>0 and v[0]>1 and q[0]>=0
            assert dot(x,v)>pre.norm(x) # stays outside self release sphere
            max_emit=max(max_emit,s.upper())
        t+=h
    return cells,switches,max_emit


def residual(t,xb,vb,s,cell):
    x,v,a=cell.values(s);r=pre.minus(xb,x);d=t-s
    G=sq(d)-sum((sq(q) for q in r),ZERO)
    Gs=2*(dot(r,v)-d);Gss=2*(1-dot(v,v)+dot(r,a));Gt=2*(d-dot(r,vb))
    return G,Gs,Gss,Gt


def signed_max(t,b_atlas,cells):
    xb,vb=bvalue(b_atlas,t);upper=None;lower=None
    for cell in cells:
        if cell.span.lower()>t.upper():continue
        S=cell.span.intersection(cell.span.lower().union(t.upper()));g,der,cur,rate=residual(t,xb,vb,S,cell)
        if upper is not None and g.upper()<upper:continue
        sm=S.mid()
        if not (cell.t.upper()<=sm<=(cell.t+cell.h).lower() and sm<=t.lower()):
            upper=g.upper() if upper is None else max(upper,g.upper())
            continue
        gm,gs,_,_=residual(t,xb,vb,sm,cell)
        radius=abs(S-sm).upper()
        high=min(g.upper(),(gm+abs(gs)*radius+max(ZERO,cur.upper())*sq(radius)/2).upper())
        upper=high if upper is None else max(upper,high)
        lower=gm.lower() if lower is None else max(lower,gm.lower())
    assert upper is not None and lower is not None
    return lower.union(upper)


def controls():
    core['initial'](ONE)
    t=A('1.5');q=[A('.68'),A('.01'),A('-.02')];v=[A('2.2'),A('.03'),A('-.04')]
    p=pre.minus(v,wA);own,da=pre.old_row(q,ZERO,O,wA);r=pre.minus(pre.plus(q,pre.scale(dw,t)),pre.SITES[1]);oth,db=pre.old_row(r,ZERO,O,wB)
    z=[*q,*p[1:],dot(p,p)/2+pre.kernel_g(da)-pre.kernel_g(db),*O,*O]
    out,x,vc,ac,s,d,den=state(t,z,False)
    assert all(a.overlaps(b) for a,b in zip(vc,v)) and all(a.overlaps(b) for a,b in zip(ac,pre.minus(own,oth)))
    # Source velocity and receiver age derivatives on the smooth side independently
    # preserve the oriented cone invariants when the moving B row is selected.
    out,*_=state(t,z,True)
    jets=[Series([a,b],prec=2) for a,b in zip(z,out)]
    U=Series([t,1],prec=2);_,X,V,ac,se,de,_=state(U,jets,True)
    B=pre.plus(pre.plus(pre.SITES[1],pre.scale(wB,se)),jets[6:9])
    R=pre.minus(X,B);defect=sum((v*v for v in R),ZERO)-de*de
    assert defect[0].contains(0) and defect[1].contains(0)
    print('Affine signed row and independently differentiated delayed cone identity passed.')


def run(a):
    rec=json.loads(a.join.read_text());n,d=rec['scale'];assert (n,d)==(3,16)
    core['initial'](A(n)/d)
    global SOURCE
    SOURCE=BSource()
    T=A('.868');b_atlas,front=B_atlas(T,256)
    ac,switches,maxemit=A_atlas(rec,a.bins,T,front,None)
    assert front>A('.8') and maxemit<A('.74')
    # Until .74 the B source consulted by the auxiliary solution stays
    # outside every young A front, whenever that source is actually used.
    print('auxiliary source cells',len(ac),'B front',bounds(front),'latest B emission',bounds(maxemit),flush=True)
    lo=A('.865');hi=A('.867')
    gl=signed_max(lo,b_atlas,ac);gh=signed_max(hi,b_atlas,ac)
    print('brackets',bounds(gl),bounds(gh),flush=True);assert gl<0 and gh>0
    # All B paths are subwake here, so a positive young cone first arrives at
    # the earliest t for which its maximum is zero. Limit the source census
    # to emissions no later than reception; later emissions are excluded below.
    for _ in range(24):
        mid=(lo+hi)/2;g=signed_max(mid,b_atlas,ac)
        if g<0:lo=mid
        elif g>0:hi=mid
        else:break
    tw=lo.union(hi);xb,vb=bvalue(b_atlas,tw);sw=None;kbox=None;rbox=None
    for c in ac:
        S=c.span
        if S.lower()>tw.upper():continue
        G,Gs,Gss,Gt=residual(tw,xb,vb,S,c)
        if G.contains(0) and Gs.contains(0):
            sw=S if sw is None else sw.union(S)
    assert sw is not None
    for c in ac:
        if not c.span.overlaps(sw):continue
        _,_,k,r=residual(tw,xb,vb,c.span.intersection(sw),c)
        kbox=k if kbox is None else kbox.union(k);rbox=r if rbox is None else rbox.union(r)
    assert kbox<0 and rbox>0 and tw>sw and sw>maxemit
    def equations(T,S):
        Xb,Vb=bvalue(b_atlas,T);rows=[]
        for cell in ac:
            if not cell.span.overlaps(S):continue
            u=cell.span.intersection(S)
            g,gs,gss,gt=residual(T,Xb,Vb,u,cell)
            va=cell.values(u)[1]
            rows.append((g,gs,gt,gss,2*(dot(va,Vb)-1)))
        assert rows
        out=rows[0]
        for row in rows[1:]:out=[a.union(b) for a,b in zip(out,row)]
        return out
    for _ in range(5):
        tc=tw.mid();sc=sw.mid()
        g0,gs0,*_=equations(tc,sc)
        _,gs,gt,gss,gst=equations(tw,sw)
        det=gt*gss-gs*gst
        assert not det.contains(0)
        tw=tw.intersection(tc-(gss*g0-gs*gs0)/det)
        sw=sw.intersection(sc-(gt*gs0-gst*g0)/det)
    _,_,rbox,kbox,_=equations(tw,sw)
    assert kbox<0 and rbox>0 and tw>sw
    # Early release and first self-birth arcs have |x_A(s)-s|<.25
    # on the selected example, so cannot reach the B front >.8.
    merged=[]
    for u in switches:
        if merged and merged[-1].overlaps(u):merged[-1]=merged[-1].union(u)
        else:merged.append(u)
    result=dict(time=bounds(tw),emission=bounds(sw),age=bounds(tw-sw),Gss=bounds(kbox),Gt=bounds(rbox),
                latest_B_emission=bounds(maxemit),B_front_lower=bounds(front),A_cells=len(ac),
                release_sphere_switches=[bounds(u) for u in merged],end_G_lower=bounds(gh),start_G_upper=bounds(gl))
    print(json.dumps(result,indent=2))
    if a.out:a.out.write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--join',type=Path)
    p.add_argument('--bins',type=int,default=1024);p.add_argument('--out',type=Path)
    a=p.parse_args();ctx.prec=192;ctx.cap=20
    if a.controls:controls()
    else:run(a)
