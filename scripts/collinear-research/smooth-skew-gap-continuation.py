"""Scale only the two prepared positions of the certified below-wake skew release."""
import argparse
import importlib.util
import json
from pathlib import Path
from flint import arb as A,ctx

ROOT=Path(__file__).resolve().parents[2]
OWNER=ROOT/'reference/priorities/master-equation-closure/collinear-research/evidence'
spec=importlib.util.spec_from_file_location('skew_prefix',OWNER/'smooth-reception-skew-prefix.py')
pre=importlib.util.module_from_spec(spec);spec.loader.exec_module(pre)
bounds=pre.bounds
ONE=A(1);ZERO=A(0)


def initial(scale):
    pre.SITES[1][:]=[A(85)*scale/16,A(7)*scale/16,ZERO]
    return pre.norm(pre.SITES[1])


def known():
    pre.known()
    initial(ONE)
    t,_,_,_=pre.first_birth(4096,8)
    assert A('.20808200750426169')<t<A('.20808200750426178')
    # At the original center the original germ and the adaptive rectangle
    # must both enclose the independent published self-source release time.
    t,y,c,hi=pre.first_birth(2048,9);frame=pre.EventFrame(t,y,c,hi)
    j,_,_,_=join(frame,2048,16)
    assert j>A('.21955094') and j<A('.21955097')
    print('Affine-ray and Taylor controls and original independently published first-birth enclosure passed.')


def join(frame,bins,bits,observe=None):
    q0=ONE/2**bits
    a=[k[0] for k in frame.lv]
    H=(a[0]+(a[0]**2+4).sqrt())/2;z=a[0]/H
    P=[H,z*a[1],z*a[2]];center=[z,*P,*pre.scale(P,z/2)]
    widths=[q0*A(x) for x in ('.1','.5','.2','.2','.1','.03','.03')]
    for iteration in range(70):
        germ=[v+A(0,r.upper()) for v,r in zip(center,widths)]
        failures=[]
        for i,cell in enumerate(germ):
            lo=germ.copy();hi=germ.copy()
            lo[i]=cell.lower();hi[i]=cell.upper()
            l=frame.scaled(ZERO.union(q0),lo)[i];r=frame.scaled(ZERO.union(q0),hi)[i]
            if not(l>0 and r<0):failures.append(i)
        if not failures:break
        for i in failures:widths[i]*=A('1.3')
    else:raise ValueError(('birth enclosure',failures))
    qr=ZERO.union(q0)
    assert frame.external(qr*germ[0],pre.scale(germ[4:],qr*qr))[1]>frame.birth+qr*germ[0]
    state=[q0*germ[0],(q0*germ[1])**2,*pre.scale(germ[2:4],q0),*pre.scale(germ[4:7],q0*q0)]
    germ_x=pre.plus(frame.at[:3],frame.global_vector(pre.plus([qr*germ[0],ZERO,ZERO],pre.scale(germ[4:],qr*qr))))
    assert germ_x[0]-frame.birth< A('.25')
    if observe is not None:
        z=germ[0];P=germ[1:4];h=germ[4:];k,L=frame.history(qr)
        N=pre.scale(pre.minus(h,k),1/(1+z));n=pre.plus([ONE,ZERO,ZERO],pre.scale(N,qr))
        S=pre.dot(n,L)+qr*pre.dot(N,N)/2;T=1+pre.square(qr*(1+z))
        E=frame.external(qr*z,pre.scale(h,qr*qr))[0]
        acc=pre.plus(E,pre.scale(n,(1+z)/(S*T*T.sqrt())))
        observe(germ_x,pre.plus(frame.e,frame.global_vector(pre.scale(P,qr))),frame.global_vector(acc))
    q=q0
    while q.upper()<frame.birth.lower():
        h=min(ONE/bins,q.lower()/128)
        last=q.upper()+h.upper()>=frame.birth.lower()
        if last:h=frame.birth-q
        state,box,_,_=pre.validated_step(frame.regular,q,state,h,min(7,len(frame.k[0])),min(A('.00001'),q.lower()/8))
        qs=q+ZERO.union(h);k,L=frame.history(qs);W=[box[1].sqrt(),*box[2:4]]
        n,S,R=pre.raw_chord(qs,box[0],W,box[4:7],k,L)
        assert S>0 and R>0 and box[1]>0 and frame.external(box[0],box[4:7])[1]>frame.birth+box[0]
        oldx=pre.plus(frame.at[:3],frame.global_vector(pre.plus([box[0],ZERO,ZERO],box[4:7])))
        assert oldx[0]-frame.birth-box[0]<A('.25')
        if observe is not None:
            age=qs+box[0];T=1+pre.square(age)
            E=frame.external(box[0],box[4:7])[0];acc=pre.plus(E,pre.scale(n,age/(S*T*T.sqrt())))
            observe(oldx,pre.plus(frame.e,frame.global_vector(W)),frame.global_vector(acc))
        q+=h
        if last:break
    tau=state[0];dx=pre.plus([tau,ZERO,ZERO],state[4:7])
    pos=pre.plus(frame.at[:3],frame.global_vector(dx))
    vel=pre.plus(frame.e,frame.global_vector([state[1].sqrt(),*state[2:4]]))
    relative=pre.plus(pre.minus(frame.at[:3],pre.scale(pre.DRIFTS[0],frame.birth)),
                      pre.plus(pre.scale(pre.minus(frame.e,pre.DRIFTS[0]),tau),frame.global_vector(state[4:7])))
    return frame.birth+tau,pos,vel,relative


def run(a):
    scale=A(a.num)/a.den;delta=initial(scale)
    print('gap',bounds(delta),flush=True)
    t,state,coef,high=pre.first_birth(a.bins,a.order)
    frame=pre.EventFrame(t,state,coef,high)
    print('first',bounds(t),[bounds(z) for z in state[3:6]],flush=True)
    jt,jx,jv,jr=join(frame,a.bins,a.germ_bits)
    old_B=pre.SITES[1]+pre.DRIFTS[1];tb=ZERO
    while tb<jt.upper():
        h=min(ONE/128,jt.upper()-tb)
        old_B,box,_,_=pre.validated_step(pre.B_old_field,tb,old_B,h,8)
        assert pre.norm(box[3:])<1 and box[0]-tb-h>A('.25')
        tb+=h
    ages=[pre.old_row(pre.SITES[i],ZERO,pre.SITES[1-i],pre.DRIFTS[1-i])[1] for i in (0,1)]
    rec=dict(scale=[a.num,a.den],gap=bounds(delta),initial_ages=[bounds(x) for x in ages],first_birth=bounds(t),first_join=bounds(jt),
             birth_direction=[v.str(80) for v in frame.e],
             velocity_join=[bounds(v) for v in jv],position_join=[bounds(v) for v in jx],
             relative_join=[bounds(v) for v in jr],
             joint_balls=[[v.str(80) for v in xs] for xs in ([jt],jx,jv,jr)])
    print('self join',rec,flush=True)
    if a.out:a.out.write_text(json.dumps(rec,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--num',type=int,default=3);p.add_argument('--den',type=int,default=16)
    p.add_argument('--bins',type=int,default=4096);p.add_argument('--order',type=int,default=10);p.add_argument('--germ-bits',type=int,default=18);p.add_argument('--out',type=Path)
    a=p.parse_args();ctx.prec=192;ctx.cap=22
    if a.controls:known()
    else:run(a)
