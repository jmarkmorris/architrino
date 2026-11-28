"""Validated free trajectories for separated subwake cubic-solver comparison cases.

Method of steps with affine complete prehistory, proved speed cap, and outward
interval integration of all partner rows. The certificate stops on inadequate
interval separation, history coverage or speed control. No extrapolated tail.
"""
import argparse
from bisect import bisect_right
import json
import math
from pathlib import Path
from flint import arb, ctx

ctx.prec=160
ZERO=arb(0);ONE=arb(1)

def box(lo,hi):
    return arb(lo).union(arb(hi))

def dot(x,y):
    return sum((a*b for a,b in zip(x,y)),ZERO)

def norm(x):
    return sum(((a*a).nonnegative_part() for a in x),ZERO).nonnegative_part().sqrt()

def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))

def hull(rows):
    value=list(next(rows))
    for r in rows:value=[a.union(b) for a,b in zip(value,r)]
    return value

def state(x,v,a,h):
    return tuple(p+h*(w+h*g/2) for p,w,g in zip(x,v,a)),tuple(w+h*g for w,g in zip(v,a))

def point(a):return tuple(arb(i) for i in a)

class Past:
    def __init__(self,x,v):
        self.x,self.v=x,v
        self.cells=[]
        self.times=[]
        self.end=0.

    def add(self,t,h,x,v,a):
        self.times.append(t);self.cells.append((x,v,a));self.end=t+h

    def bounds(self,l,r):
        assert r<=self.end or self.end==0 and r==0
        def records():
            if l<=0:
                age=box(l,min(r,0))
                yield tuple(a+age*b for a,b in zip(self.x,self.v)),self.v
            if r>0:
                start=max(0,bisect_right(self.times,max(0,l))-1)
                end=min(len(self.cells)-1,bisect_right(self.times,r)-1)
                for i in range(start,end+1):
                    t=self.times[i];b=self.times[i+1] if i+1<len(self.times) else self.end
                    local=box(max(l,t)-t,min(r,b)-t)
                    yield state(*self.cells[i],local)
        rows=list(records())
        assert rows
        return hull(iter(x for x,_ in rows)),hull(iter(v for _,v in rows))

def source_row(x,absolute,past,t,sign,h):
    def residual(s):
        y,_=past.bounds(s,s)
        return norm(sub(x,y))+s-absolute
    left=min(-1.,t-1.)
    while not residual(left)<0:
        left=left*2-1
        if left< -2**25:raise ValueError('old affine prefix not cleared')
    if not residual(t)>0:raise ValueError('a reception could enter the active slab')
    leftbound=left;rightbound=t
    # Older endpoint always has strict negative residual; younger strict positive.
    for side in [0,1]:
        l,r=left,t
        for _ in range(64):
            if r-l<h/32:break
            m=(l+r)/2
            f=residual(m)
            if (side==0 and f<0) or (side==1 and not f>0):l=m
            else:r=m
        if side==0:leftbound=l
        else:rightbound=r
    y,vel=past.bounds(leftbound,rightbound)
    d=sub(x,y);radius=norm(d)
    if not radius>0:raise ValueError('uncertain positive distance')
    J=1-dot(d,vel)/radius
    if not J>0:raise ValueError('uncertain ordinary Jacobian')
    f=sign/((ONE+radius**2)**arb('1.5')*J)
    return tuple(c*f for c in d),leftbound,rightbound

def run(x,v,q,step,end,cap):
    # All input times below are small exact binary grid values, including
    # the finite search endpoints and their dyadic arithmetic.
    assert step>0 and math.frexp(step)[0]==.5 and end/step==int(end/step)
    assert end<=1024 and step>=2**-24 and 0<cap<1
    assert all(norm(a)<cap for a in v)
    old=[Past(a,b) for a,b in zip(x,v)]
    cap=arb(str(cap));factor=(len(x)-1)*2/(3*arb(3).sqrt()*(1-cap))
    broad=tuple(box(-factor,factor) for _ in range(3))
    beyond=[0]*len(x);recent=0;receipt=[]
    for k in range(round(end/step)):
        t=k*step; absolute=box(t,t+step)
        tube=[state(a,b,broad,box(0,step)) for a,b in zip(x,v)]
        # Continuity/bootstrap: each partner's radial magnitude <=2/(3 sqrt3).
        # The first potential attainment of the speed cap would contradict this
        # tube, since every earlier source path is subwake and has one root.
        if not all(norm(w)<cap for _,w in tube):raise ValueError(f'speed cap at {t}')
        a=[]
        for i,(p,w) in enumerate(tube):
            total=[ZERO]*3
            for j,past in enumerate(old):
                if i==j:continue
                row,l,r=source_row(p,absolute,past,t,q[i]*q[j],step)
                if l>=0:
                    beyond[i]+=1;recent+=1
                total=[z+b for z,b in zip(total,row)]
            a.append(tuple(total))
        for hist,xi,vi,ai in zip(old,x,v,a):hist.add(t,step,xi,vi,ai)
        new=[state(p,w,b,arb(step)) for p,w,b in zip(x,v,a)]
        x=[z[0] for z in new];v=[z[1] for z in new]
        if k+1 in {round(end/step)//4,round(end/step)//2,round(end/step)}:
            receipt.append(dict(t=t+step,x=[[c.str(32,more=True) for c in row] for row in x],
                v=[[c.str(32,more=True) for c in row] for row in v],
                max_position_radius=max(float(c.rad()) for w in x for c in w)))
    return dict(bounds=receipt,rows_emitted_after_release=recent,postrelease_by_receiver=beyond)

def controls():
    n=norm([box(-1,1),arb(1),arb(0)])
    assert n.contains(1) and n.contains(arb(2).sqrt()) and n<2
    path=Past(point([0,0,0]),point([0,0,0]))
    row,l,r=source_row(point([1,0,0]),ZERO,path,0,-1,1/64)
    assert l<=-1<=r and row[0].overlaps(-1/(2*arb(2).sqrt())) and row[1]==row[2]==0
    path.add(0,.25,point([0,0,0]),point([0,0,0]),point([2,0,0]))
    X,V=path.bounds(.125,.25)
    assert X[0].contains(arb(1)/64) and X[0].contains(arb(1)/16)
    assert V[0].contains(arb(1)/4) and V[0].contains(arb(1)/2)
    result=run([point([1,2,3])],[point(['.25','-.5',0])],[1],1/64,.5,.9)
    y=result['bounds'][-1]['x'][0]
    assert all(arb(i).contains(arb(j)) for i,j in zip(y,['1.125','1.75','3']))
    print('Unit-age signed row, accelerating dense-history endpoints and exact 3-D free trajectory passed.')

def main(a):
    x=[point([0,0,0]),point(['.25',0,0])]
    v=[point([0,'.375',0]),point([0,0,'.5'])]
    r=run(x,v,[1,-1],a.step,a.end,.95)
    r.update(step=a.step,end=a.end,precision=ctx.prec,prehistory='complete affine',positions=[[0,0,0],[.25,0,0]],
             velocities=[[0,.375,0],[0,0,.5]],polarities=[1,-1],speed_cap=.95)
    a.out.write_text(json.dumps(r,indent=2)+'\n')
    print('Certified through',a.end,'steps',int(a.end/a.step),'rows with whole age interval after release',r['rows_emitted_after_release'],
          'maximum final position radius',r['bounds'][-1]['max_position_radius'],flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--step',type=float,default=1/1024);p.add_argument('--end',type=float,default=.5)
    p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:controls()
    else:main(a)
