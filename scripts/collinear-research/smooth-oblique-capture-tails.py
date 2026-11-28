"""First-exit bounds for both infinite tails of the oblique two-passage solution."""
import argparse
import json
from pathlib import Path
import runpy

from flint import arb as A, ctx

core=runpy.run_path(str(Path(__file__).with_name('smooth-oblique-two-passages-enclosure.py')))
U,W,V,T,S=map(core.get,('U','W','V','T','S'))
axial=core['axial'];sq=core['sq'];bounds=core['bounds']


def read(path):
    data=json.loads(path.read_text())
    return data,[A(x) for x in data['state_balls']]


def row_constants(u,source_vmin,source_vy,k):
    assert 0<=k and k*u<1
    root=(1-sq(k)*(sq(u)-1)).sqrt()
    mminus=(root-sq(k)*u)/(1+sq(k)); mplus=(root+sq(k)*u)/(1+sq(k))
    assert mminus>0 and mplus>0
    jminus=1+source_vmin*mminus-source_vy*(1-sq(mminus)).sqrt()
    jplus=source_vmin*mplus-1-source_vy*(1-sq(mplus)).sqrt()
    assert jminus>0 and jplus>0
    c2=((u+1)**2/jminus,(u-mplus)**2/jplus)
    c3=(u+1)**3/jminus+(u-mplus)**3/jplus
    return c2,c3


def impulse_y(c,L,g,y,w):
    return c*(y/(2*g*L**2)+w/(2*g**2*L))


def controls():
    u=A(4);k=A(1)/8
    # The slope bounds are the exact intersections of a line and the unit circle.
    root=(1-k*k*(u*u-1)).sqrt()
    for s in [-1,1]:
        m=(root+s*k*k*u)/(1+k*k)
        assert (sq(k*(u-s*m))+sq(m)).contains(1)
    c2,c3=row_constants(A(3),A(3),A(0),A(0))
    assert c2[0].contains(4) and c2[1].contains(2) and c3.contains(20)
    # Direct integral of (4+2t)/(2+t)^3 = 2/(2+t)^2.
    assert impulse_y(A(1),A(2),A(1),A(4),A(2)).contains(1)
    print('Independent exact cone-normal intersections and integral controls passed.')


def past(z):
    t,D,p,Y,w=z[:5]
    vx=U-p
    ymax=max(A('0.0001'),2*abs(w).upper()); diff=A('.25')
    middle_max=U+(S*S+4/(S*(-t))).sqrt()
    vx_floor=middle_max+diff
    d,Q,P=z[8:11] # positive-x root
    n=(1-sq(Y/d)).sqrt()
    gap_mid=(W-n)*d
    assert gap_mid>0
    total=A(0); iy=A(0); parts=[]
    for L,g,vmin,vmax in [(D,vx_floor-U,U,U),(gap_mid,diff,W,middle_max)]:
        k=max(abs(Y).upper()/L,ymax/g)
        c2,c3=row_constants(vmax,vmin,A(0),k)
        ix=sum(c2)/(g*L);yy=impulse_y(c3,L,g,abs(Y).upper(),ymax)
        total+=ix;iy+=yy;parts.append([bounds(ix),bounds(yy)])
    assert vx-total>vx_floor and abs(w).upper()+iy<ymax
    ancient_x=vx+A(0,total);ancient_y=w+A(0,iy)
    assert ancient_y<0
    lab=((-ancient_y)/ancient_x).atan()*180/A.pi()
    relative=((-ancient_y)/(ancient_x-W)).atan()*180/A.pi()
    return dict(initial_lags=[bounds(D),bounds(gap_mid)],middle_x_speed_upper=bounds(middle_max),
                impulse_bound_by_source=parts,asymptotic_velocity=[bounds(ancient_x),bounds(ancient_y)],
                incoming_lab_degrees=bounds(lab),incoming_relative_to_B_degrees=bounds(relative))


def future(z,eps,args):
    t,D,p,Y,w=z[:5]
    Dcontact,_=axial['contact'](args)
    E=axial['potential'](W,Dcontact)+((W-V)**2+eps*eps)/2
    c=(W-1)**(A(2)/3);e=(W+1)**(A(2)/3)
    equilibrium=(c*e*(c+e)).sqrt()
    v=(2*(E-axial['potential'](W,equilibrium))).sqrt()
    cap=-2/E;yc=cap/(W*W-1).sqrt()
    assert E<0 and Y<-yc and W-v>1
    pmin=A('1.08');pmax=A('1.6'); wneg=A('.21')
    impulses=[]
    for L,ym,vmin,vy in [(D,abs(Y).upper(),W,A(0)),(D-cap,abs(Y).upper()+yc,W-v,v)]:
        k=max(ym/L,wneg/pmin)
        c2,c3=row_constants(W,vmin,vy,k)
        ix=[c/(pmin*L) for c in c2]
        iy=impulse_y(c3,L,pmin,ym,wneg)
        impulses.append([*ix,iy])
    B,C=impulses
    lower=p-B[0]-C[1];upper=p+B[1]+C[0]
    wlo=w-C[2];whi=w+B[2]
    assert lower>pmin and upper<pmax and W-pmax>1 and wlo>-wneg and whi<0
    return dict(pair_energy=bounds(E),pair_speed_excursion=bounds(v),pair_lag_upper=bounds(cap),
                pair_transverse_upper=bounds(yc),third_recession=bounds(lower.union(upper)),
                third_transverse_velocity=bounds(wlo.union(whi)),
                impulses=[[bounds(x) for x in row]for row in impulses])


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--past',type=Path)
    p.add_argument('--future',type=Path);p.add_argument('--order',type=int,default=16);p.add_argument('--out',type=Path)
    args=p.parse_args();ctx.prec=256;ctx.cap=args.order+3
    if args.controls:controls()
    else:
        first,old=read(args.past)
        r=dict(transverse=first['transverse'],past=past(old))
        if args.future:
            last,late=read(args.future)
            assert first['transverse']==last['transverse']
            r['future']=future(late,A(last['transverse']),args)
        print(json.dumps(r,indent=2),flush=True)
        if args.out:args.out.write_text(json.dumps(r,indent=2)+'\n')
