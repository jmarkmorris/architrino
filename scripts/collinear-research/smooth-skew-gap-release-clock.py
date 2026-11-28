"""Reach the end of the ancient A ray using its emission as the independent clock."""
import argparse
import json
from pathlib import Path
import runpy
from flint import arb as A,arb_series as Series,ctx

base=runpy.run_path(str(Path(__file__).with_name('smooth-skew-gap-outgoing.py')))
pre,fold,tr=base['pre'],base['fold'],base['trailer']
shift=base['shift'];w=pre.DRIFTS[0][0];ZERO=A(0);ONE=A(1)
dot,plus,minus,scale=pre.dot,pre.plus,pre.minus,pre.scale
bounds,interval=fold.bounds,fold.interval


def norm(q):return sum((pre.square(x) for x in q),ZERO).sqrt()


def forward(r):
    d=norm(r);corr=(pre.square(r[1])+pre.square(r[2]))/(d+r[0])
    return d,corr,[1-corr/d,r[1]/d,r[2]/d]


def kernel(d):
    k=1+pre.square(d)
    return d/k/k.sqrt()


class Clock:
    def __init__(self,chart,s0):
        self.chart=chart;self.s0=s0
        self.source=tr.Trailer(chart,[ZERO]*3,[ZERO]*3)
        self.first=chart.atlas[0].s.lower();self.last=chart.atlas[-1].s.upper()

    def emitter(self,s,index):
        ss=pre.constant(s)
        # The older newborn ray cannot use an emitter up to the first
        # self-source join: those emitters lie inside the origin release
        # sphere, while this receiver has a strict old A ray. At the
        # endpoint its observed direction also differs from the join chord.
        if index==0 and ss.lower()<self.first:
            ss=ss.intersection(self.first.union(self.last))
            if isinstance(s,Series):s=Series([ss,*[s[k] for k in range(1,s.prec)]],prec=s.prec)
            else:s=ss
        if (index!=0 and pre.constant(s).lower()<self.first) or not pre.constant(s).upper()<self.last:
            raise ArithmeticError(('outside emitter',bounds(pre.constant(s))))
        X,V=self.source.emitter(s);return [X[0]-shift,*X[1:]],V

    def components(self,k,z):
        s=self.s0*(1-k);x=z[:3];v=z[3:6];r=[x[0]-w*s,*x[1:]]
        d,corr,n=forward(r)
        t=(1-w)*s+x[0]+corr
        return s,x,v,d,corr,n,t

    def field(self,k,z):
        s,x,v,d,corr,n,t=self.components(k,z);b=1-dot(n,v)
        J=(1-w)+w*corr/d;dt=J/b
        if not(pre.constant(b)>0 and pre.constant(dt)>0):raise ArithmeticError('Ancient receiver time loses orientation')
        acc=scale(n,-kernel(d)/b);rates=[]
        for i,(sign,ss) in enumerate(zip((-1,1),z[6:])):
            X,V=self.emitter(ss,i);r=minus(x,X);D=norm(r)
            if pre.constant(r[0])>0:_,_,N=forward(r)
            else:N=scale(r,1/D)
            j=1-dot(N,V);bi=1-dot(N,v)
            if not(pre.constant(sign*j)>0 and pre.constant(bi)>0):
                raise ArithmeticError(('Regular clocks meet or escape their interval',bounds(pre.constant(s)),bounds(pre.constant(ss)),bounds(pre.constant(j))))
            acc=minus(acc,scale(N,dt*kernel(D)/(sign*j)));rates.append(dt*bi/j)
        return scale([*scale(v,dt),*acc,*rates],-self.s0)

    def project(self,k,z):
        s,x,v,d,corr,n,t=self.components(k,z);new=z[:6]
        for i,ss in enumerate(z[6:]):
            for _ in range(4):
                X,V=self.emitter(ss,i);r=minus(x,X);D=norm(r)
                N=forward(r)[2] if r[0]>0 else scale(r,1/D);J=1-dot(N,V)
                if J.contains(0):break
                mid=ss.mid();X,_=self.emitter(mid,i);r=minus(x,X)
                if r[0]>0:
                    g=(1-w)*s-mid+X[0]+corr-forward(r)[1]
                else:g=t-mid-norm(r)
                ss=ss.intersection(mid+g/J)
            new.append(ss)
        return new


def controls():
    # The signed time rate of an affine source observed by an independently
    # coasting receiver is the derivative of the affine quadratic inverse.
    source=A('-.5');x=[A(3),A('.2'),A('-.1')];v=[A('.6'),A('.1'),A('.05')]
    d,c,n=forward([x[0]-w*source,*x[1:]])
    t=(1-w)*source+x[0]+c;assert (t-source).overlaps(d)
    speed=((1-w)+w*c/d)/(1-dot(n,v))
    origin=minus(x,scale(v,t));S=Series([source,1],prec=2)
    q=plus(origin,scale(minus(v,[w,ZERO,ZERO]),S))
    _,D=pre.old_row(q,ZERO,[ZERO]*3,v)
    assert (D+S)[0].overlaps(t) and (D+S)[1].overlaps(speed)
    print('Independently differentiated exact coasting receiver clock passed.')


def run(a):
    data=json.loads(a.atlas.read_text());chart=base['build_chart'](data)
    r=json.loads(a.entry.read_text());t=interval(r['time']);x=list(map(interval,r['position_physical']));v=list(map(interval,r['velocity']));sm,sp=map(interval,r['source_times'])
    _,d0=pre.old_row(x,t,[ZERO]*3,pre.DRIFTS[0]);s0=t-d0
    law=Clock(chart,s0);guard=tr.Trailer(chart,[ZERO]*3,[ZERO]*3)
    z=[*x,*v,sm,sp];k=ZERO;h=ONE/a.bins;print('old clock start',bounds(s0),flush=True)
    while k<ONE:
        z,b,_,_=pre.validated_step(law.field,k,z,h,3)
        qq=k+ZERO.union(h);s,xx,vv,d,c,n,tt=law.components(qq,b)
        assert fold.norm(vv)<1 and n[0]>A('.99')
        if qq.upper()>A('.95'):assert n[1]>A('.01') # excludes collinear equality with first self-source join
        guard.guard(tt,[xx[0]+shift,*xx[1:]],vv,True)
        k+=h;z=law.project(k,z)
        if int(float(k)*a.bins)%512==0:print('clock',float(k),bounds(tt),bounds(vv[0]),flush=True)
    s,x,v,d,c,n,t=law.components(ONE,z)
    assert s==0 and n[1]>A('.01') and (t-d).contains(0)
    result=dict(reception=bounds(t),emission=bounds(s),position=[bounds(a) for a in x],velocity=[bounds(a) for a in v],
                speed=bounds(fold.norm(v)),young_emissions=[bounds(a) for a in z[6:]],source_direction=[bounds(a) for a in n])
    print(json.dumps(result,indent=2));a.out.write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--atlas',type=Path)
    p.add_argument('--entry',type=Path);p.add_argument('--out',type=Path);p.add_argument('--bins',type=int,default=2048)
    a=p.parse_args();ctx.prec=192;ctx.cap=16
    if a.controls:controls()
    else:run(a)
