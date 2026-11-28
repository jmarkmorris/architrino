"""Independently invert historical source positions and draw the two-passage capture."""
import argparse
import csv
from decimal import Decimal, localcontext
import json
import math
from pathlib import Path
import subprocess
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from PIL import Image,ImageDraw,ImageFont

U,W,V,TC=2.5,3.75,3.625,3.
COLORS=['#a64b31','#176575','#72589a']
FG='#21353a';MUTED='#50646a';GRID='#d7dfdb';BG='#faf9f5'


def field(u,D):
    def term(v):
        d=D/v
        return d/(v*(1+d*d)**1.5)
    return term(u-1)-term(u+1)


def ode(rhs,initial,times,step=.4):
    result=solve_ivp(rhs,times,initial,method='DOP853',dense_output=True,
                     rtol=8e-13,atol=1e-14,max_step=step)
    if not result.success:raise RuntimeError(result.message)
    return result.sol


def orbit(u,initial,end):
    return ode(lambda t,z:[z[1],field(u,z[0])],initial,(0,end))


def signed_hit(receiver,t,source,n,max_age=None):
    R=receiver
    current,_=source(t)
    if R<=current:return 0.
    def residual(d):
        q,p=source(t-d)
        return (W-n)*d+q-R
    hi=(R-current)/(1 if n==1 else 3)
    if max_age is not None:
        hi=min(hi,max_age)
        if residual(hi)<0:hi=max_age
    else:
        while residual(hi)<0:hi*=2
    d=brentq(residual,0,hi,xtol=1e-14)
    _,P=source(t-d)
    return n*d/((1+d*d)**1.5*(W-P-n))


def worldlines(end):
    old_B=orbit(U,[0.,W-U],300)
    new_A=orbit(W,[0.,W-U],TC+.02)
    def A_early(t):
        if t<0:return ((W-U)*t,W-U)
        return new_A(t)
    def B(t):
        if t>=0:return (0.,0.)
        q,p=old_B(-t)
        return ((W-U)*t+q,W-U-p)
    D,P=new_A(TC)
    def before(t,z):
        return (z[1],sum(signed_hit(z[0],t,B,n)-signed_hit(z[0],t,A_early,n) for n in (-1,1)))
    pre_C=ode(before,[D,W-V],(TC,-40),.25)
    new_C=orbit(W,[D,W-V],end)
    def C(t):
        return new_C(t-TC) if t>=TC else pre_C(t)
    def after(t,z):
        return z[1],field(W,z[0])-sum(signed_hit(z[0],t,C,n,t-TC) for n in (-1,1))
    late_A=ode(after,[D,P],(TC,end),.6)
    def A(t):return A_early(t) if t<TC else late_A(t)
    return [A,B,C]


def lab(paths,t):
    z=np.array([f(t) for f in paths]);return W*t-z[:,0],W-z[:,1]


def controls():
    constant=lambda t:(4.+.25*t,.25)
    dx=10
    # The affine source has speed W-.25=3.5, and is 6 behind the virtual frame; receiver gap is 6 at t=0.
    for n in (-1,1):
        d=6/(W-.25-n)
        expected=n*d/(1+d*d)**1.5/(W-.25-n)
        assert abs(signed_hit(dx,0,constant,n)-expected)<1e-15
    assert signed_hit(4,0,constant,1)==0
    assert abs(field(3,4)-(1/(5*math.sqrt(5))-1/(4*2**1.5)))<5e-16
    print('Both unsquared affine clock inversions, causal Jacobians, zero-age boundary and signed axial response passed.')


def request(paths,binary,h,end,out):
    # Service time 0 corresponds to physical time -1. Every source sampled
    # during this forward interval is later than physical time -17.
    with localcontext() as c:
        c.prec=135
        knots=[Decimal(-16)+Decimal(i)/16 for i in range(257)]
        data=[lab(paths,float(t)-1) for t in knots]
        tracks=[]
        for j in range(3):
            segments=[]
            for k,(a,b) in enumerate(zip(knots,knots[1:])):
                dt=b-a
                q0,v0=[Decimal(str(arr[j])) for arr in data[k]]
                q1,v1=[Decimal(str(arr[j])) for arr in data[k+1]]
                slope=(q1-q0)/dt
                coeff=[q0,v0,(3*slope-2*v0-v1)/dt,(-2*slope+v0+v1)/dt**2]
                segments.append(dict(start=str(a),end=str(b),coefficients=[list(map(str,coeff)),['0']*4,['0']*4],
                                     positionErrors=['0']*3,velocityErrors=['0']*3))
            tracks.append(dict(pathId=str(j),charge=str((1,-1,1)[j]),history=dict(kind='cubic',segments=segments)))
    req=dict(schema='eom_evolution_request/v2',runId='two-collinear-passages',
             model=dict(compositionId='smooth-short-range/v1',constraint='none',speedDomain='unrestricted',boundaryPolicy='none',
                        fieldSpeed='1',coupling='1'),interval=dict(start='0',end=str(end)),
             numerics=dict(errorBoundChecking='none',initialStep=str(h),maximumStep=str(h),minimumStep=str(h),maxStepAttempts=10000),
             paths=tracks)
    proc=subprocess.run([binary,'eom-v2'],input=json.dumps(dict(operation='evolve',request=req)),text=True,capture_output=True,check=True)
    answer=json.loads(proc.stdout)
    if answer.get('status')!='completed':raise RuntimeError(str({k:v for k,v in answer.items() if k not in ('publishedExtensions','evidence')})[:1800])
    ps=sorted(answer['publishedExtensions'],key=lambda a:a['pathId'])
    errs=[];events=[];previous=[0,1,2]
    for pieces in zip(*(p['segments'] for p in ps)):
        time=float(pieces[0]['end'])-1;X,Vv=lab(paths,time);actual=[];vel=[]
        for seg in pieces:
            dt=float(Decimal(seg['end'])-Decimal(seg['start']))
            a,b,c,d=map(float,seg['coefficients'][0])
            actual.append(a+dt*(b+dt*(c+dt*d)));vel.append(b+dt*(2*c+dt*3*d))
        order=list(map(int,np.argsort(-np.array(actual))))
        if order!=previous:events.append([time,order]);previous=order
        errs.append([max(abs(X-actual)),max(abs(Vv-vel)),abs((X[1]-X[2])-(actual[1]-actual[2]))])
    rec=dict(step=h,end_time=end-1,point_max_error=np.max(errs,axis=0).tolist(),
             point_final_error=errs[-1],sampled_order_changes=events,segments_per_member=len(errs),
             status=answer['status'],history_depth=16,history_step=1/16)
    with out.open('x') as f:json.dump(rec,f,indent=2)
    print(json.dumps(rec))


def figure(paths,out):
    scale=2
    im=Image.new('RGB',(1320*scale,640*scale),BG);pen=ImageDraw.Draw(im)
    regular='/System/Library/Fonts/Supplemental/Arial.ttf'
    bold='/System/Library/Fonts/Supplemental/Arial Bold.ttf'
    def text(x,y,label,size=16,color=FG,b=False,anchor='la'):
        font=ImageFont.truetype(bold if b else regular,round(size*scale))
        pen.text((x*scale,y*scale),label,font=font,fill=color,anchor=anchor,stroke_width=0)
    def line(points,color,width):
        pen.line([(int(x*scale),int(y*scale)) for x,y in points],fill=color,width=round(scale*width),joint='curve')
    text(55,34,'Three incoming paths form one linear breather',34,b=True)
    text(56,88,'All motion is along one line in free space. The negative member leads the bound pair after the passages.',18,MUTED)
    def axes(x,y,w,h,xlim,ylim,xt,yt):
        xx=lambda t:x+w*(t-xlim[0])/(xlim[1]-xlim[0]);yy=lambda v:y+h*(ylim[1]-v)/(ylim[1]-ylim[0])
        for v in yt:
            line([(x,yy(v)),(x+w,yy(v))],GRID,1);text(x-10,yy(v),str(v),14,MUTED,anchor='rm')
        for t in xt:
            line([(xx(t),y+h),(xx(t),y+h+5)],MUTED,1);text(xx(t),y+h+9,str(t),14,MUTED,anchor='ma')
        line([(x,y+h),(x+w,y+h)],MUTED,1)
        return xx,yy
    text(70,149,'Positions in the final leader’s frame',22,b=True)
    text(710,149,'Separation of the bound pair',22,b=True)
    text(73,191,'Position along the line',15,MUTED);text(713,191,'Gap',15,MUTED)
    xx,yy=axes(80,231,525,253,(-10,12),(-17,14),[-10,-5,0,5,10],[-15,-10,-5,0,5,10])
    for t in [0,3]:
        for y in range(230,484,9):line([(xx(t),y),(xx(t),y+4)],'#a7aca4',1)
    t=np.linspace(-10,12,1651)
    for f,c in zip(paths,COLORS):line([(xx(ti),yy(-f(ti)[0])) for ti in t],c,2.8)
    for t,label in [(0,'First passage'),(3,'Second passage')]:
        p=paths[0](t)[0];x,y=xx(t),yy(-p);r=4
        pen.ellipse(((x-r)*scale,(y-r)*scale,(x+r)*scale,(y+r)*scale),fill=BG,outline=FG,width=2*scale)
        text(x+(6 if t else -6),243,label,13,FG,anchor='lm' if t else 'rm')
    text(342,526,'Time from the first passage',15,MUTED,anchor='ma')
    xx,yy=axes(718,231,520,253,(3,213),(3.1,8.05),[3,38,73,108,143,178,213],[4,5,6,7,8])
    for boundary,v in [('3.6144',3.614402412622),('7.5477',7.547713538805)]:
        for x in range(718,1238,10):line([(x,yy(v)),(x+5,yy(v))],'#859b97',1)
        text(1244,yy(v),boundary,13,MUTED,anchor='lm')
    ts=np.linspace(3,213,1901)
    line([(xx(t),yy(paths[2](t)[0])) for t in ts],COLORS[2],3)
    text(978,526,'Time from the first passage',15,MUTED,anchor='ma')
    text(712,571,'One full breath takes 70.0240 time units.',17,FG,b=True)
    for x,name,c in [(62,'Original front (+)',COLORS[0]),(249,'Final leader (−)',COLORS[1]),(423,'Bound trailer (+)',COLORS[2])]:
        line([(x,581),(x+20,581)],c,3);text(x+26,581,name,14,FG,anchor='lm')
    im.resize((1650,800),Image.Resampling.LANCZOS).save(out)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--figure',type=Path)
    p.add_argument('--binary',type=Path);p.add_argument('--out',type=Path);p.add_argument('--h',type=float,default=1/64)
    p.add_argument('--T',type=float,default=76);p.add_argument('--trace',type=Path)
    a=p.parse_args()
    if a.controls:controls()
    else:
        z=worldlines(max(220.,a.T+6))
        if a.figure:figure(z,a.figure)
        if a.binary:request(z,a.binary,a.h,a.T,a.out)
        if a.trace:
            with a.trace.open('x') as f:
                w=csv.writer(f);w.writerow(['t','x0','x1','x2','v0','v1','v2'])
                for t in np.linspace(-24,215,2870):w.writerow([float(t),*lab(z,t)[0],*lab(z,t)[1]])
