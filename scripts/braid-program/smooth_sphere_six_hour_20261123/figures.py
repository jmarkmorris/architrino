"""Render measured Cartesian trajectories and exits from the six-hour surface investigation."""
import argparse
import json
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from prepare import DATA,ROOT

OUT=ROOT/'content/assets/images/codex-generated'
S=1.5;W=1460;H=625
BLACK='#203c45';GRAY='#58727a';GRID='#d8e3e1';PALE='#eff4f3';COL=['#157388','#bd5224','#785493'];LIGHT=['#c6e4e9','#f4d3c3','#e3d7ec']
FONTS=Path('/System/Library/Fonts/Supplemental')
im=None;draw=None
def txt(x,y,s,pt=16,c=BLACK,bold=False,anc='la'):
    font=ImageFont.truetype(str(FONTS/('Arial Bold.ttf'if bold else 'Arial.ttf')),round(pt*S))
    draw.text((S*x,S*y),s,font=font,fill=c,anchor=anc)
def line(x,c,w=1,style='solid'):
    xy=np.asarray(x);p=[(int(round(a*S)),int(round(b*S)))for a,b in xy]
    if len(p)<2:return
    if style=='dash':
        for i in range(0,len(p)-1,6):draw.line(p[i:i+4],fill=c,width=max(1,round(w*S)),joint='curve')
    else:draw.line(p,fill=c,width=max(1,round(w*S)),joint='curve')
def dot(p,r,c):
    x,y=p;draw.ellipse((S*(x-r),S*(y-r),S*(x+r),S*(y+r)),fill=c)
def area(x,lower,upper,xy,c):
    pts=np.r_[xy(x,lower),xy(x[::-1],upper[::-1])]
    draw.polygon([(round(x*S),round(y*S))for x,y in pts],fill=c)
def begin(title,subtitle):
    global im,draw
    im=Image.new('RGB',(round(W*S),round(H*S)),'#fbfcfa');draw=ImageDraw.Draw(im)
    txt(41,27,title,35,bold=True);txt(42,81,subtitle,18,GRAY)
    line([(41,119),(1415,119)],GRID);line([(41,558),(1415,558)],GRID)
def foot(s):txt(42,579,s,15,GRAY)
def save(k):im.save(OUT/(k+'.png'),optimize=True)
def panel(x,s):txt(x,137,s,21,bold=True)
def legend(x,y,text,c,dash=False):
    pts=np.column_stack((np.linspace(x,x+28,20),np.full(20,y)))
    line(pts,c,2.4,'dash' if dash else 'solid');txt(x+35,y,text,14,GRAY,anc='lm')
def graph(x0,x1,y0,y1,xmin,xmax,ymin,ymax,xt,yt,xlabel,ylab,logx=False,logy=False):
    def xy(x,y):
        xx=np.asarray(x);yy=np.asarray(y)
        X=(np.log10(xx)-np.log10(xmin))/(np.log10(xmax)-np.log10(xmin)) if logx else (xx-xmin)/(xmax-xmin)
        Y=(np.log10(yy)-np.log10(ymin))/(np.log10(ymax)-np.log10(ymin)) if logy else (yy-ymin)/(ymax-ymin)
        return np.stack(np.broadcast_arrays(x0+(x1-x0)*X,y0-(y0-y1)*Y),axis=-1)
    for v,s in yt:
        y=xy(xmin,v)[1];line([(x0,y),(x1,y)],GRID);txt(x0-9,y,s,13,GRAY,anc='rm')
    for v,s in xt:
        x=xy(v,ymin)[0];line([(x,y0),(x,y0+4)],GRAY);txt(x,y0+10,s,13,GRAY,anc='ma')
    line([(x0,y1),(x0,y0),(x1,y0)],GRAY,1.2)
    txt((x0+x1)/2,y0+36,xlabel,15,GRAY,anc='ma');txt(x0,y1-18,ylab,14,GRAY,anc='ls')
    return xy
def cam(x,center,scale,az=.45,el=.34):
    p=np.array([[np.cos(az),-np.sin(az),0],[-np.sin(az)*np.sin(el),-np.cos(az)*np.sin(el),np.cos(el)]])
    return np.array(center)+(np.asarray(x)@p.T)*[scale,-scale]
def sphere_grid(center,scale):
    t=np.linspace(0,2*np.pi,151);m=np.linspace(-np.pi/2,np.pi/2,100)
    for lat in np.arange(-60,61,30)*np.pi/180:
        line(cam(np.column_stack((np.cos(t)*np.cos(lat),np.sin(t)*np.cos(lat),np.full_like(t,np.sin(lat)))),center,scale),GRID)
    for az in np.arange(0,360,40)*np.pi/180:
        line(cam(np.column_stack((np.cos(m)*np.cos(az),np.cos(m)*np.sin(az),np.sin(m))),center,scale),GRID)

def latitude():
    src=DATA/'latitude-windings'
    with np.load(src/'R1e-05_z0.1_eps0_s0_n512_m0.npz')as g:t,x=g['time'],g['x']/1e-5
    turn=t*np.sqrt(6)/(2*np.pi);dev=100*(np.linalg.norm(x,axis=-1)-1)
    begin('Six free members winding around one fixed sphere','The members launch at three heights. Their collective rotation eventually carries them outside a band of ±1% in radius.')
    panel(45,'Six distinct sites');panel(483,'Radial range during each turn');panel(956,'First departure beyond 1%')
    center=(221,348);scale=150;sphere_grid(center,scale)
    for j in range(6):
        p=cam(x[turn<=.47,j],center,scale);line(p,COL[j%2],2.8);dot(p[0],4,COL[j%2])
    legend(65,515,'Positive',COL[0]);legend(197,515,'Negative',COL[1])
    xy=graph(530,890,465,231,0,83,-1.05,1.05,[(v,str(v))for v in [0,20,40,60,80]],[(v,str(v))for v in [-1,-.5,0,.5,1]],'Nominal turns after release','Radial displacement (% of sphere radius)')
    cycles=np.floor(turn).astype(int);b=np.unique(cycles)
    for j,c in [(2,0),(0,1)]:
        lo=np.array([min(dev[cycles==k,j])for k in b]);hi=np.array([max(dev[cycles==k,j])for k in b])
        area(b,lo,hi,xy,LIGHT[c]);line(xy(b,lo),COL[c],1);line(xy(b,hi),COL[c],1.5)
    legend(502,525,'Middle pair',COL[0]);legend(685,525,'Outer pairs',COL[1])
    rows=[json.loads(p.read_text())for p in src.glob('*.json')]
    xy=graph(1000,1408,465,231,.01,2e-8,.08,45000,
             [(v,l)for v,l in [(1e-2,'0.01'),(1e-4,'1e-4'),(1e-6,'1e-6'),(3e-8,'3e-8')]],
             [(v,l)for v,l in [(.1,'0.1'),(1,'1'),(100,'100'),(10000,'10,000')]],'Sphere radius / weakening length','Turns completed by every member',True,True)
    for z,c in [(.075,2),(.1,0),(.115,1)]:
        a=sorted([d for d in rows if d['height']==z and d['mesh']==512 and d['eps']==0 and not d['surface']],key=lambda d:d['r'])
        p=xy([v['r']for v in a],[v['least_wind']for v in a]);line(p,COL[c],1.8)
        for pp in p:dot(pp,2.8,COL[c])
    for j,(z,c)in enumerate([(.075,2),(.1,0),(.115,1)]):legend(955+154*j,525,f'h = {z:g}R',COL[c])
    foot('Smooth short-range variant. Left and middle use R = 1e-5 and h = 0.1R. The left panel shows the first 0.47 turn. All trajectories are free.')
    save('smooth-six-member-free-sphere-windings')

def staged():
    src=DATA/'staged-sphere-transport';get=lambda m:np.load(src/f'staged_R160_j0.012_s6719_m{m}_T85_h0.05_a0.5_tail1.npz')
    with get(0)as f,get(1)as c:t=np.array(f['time']);x=np.array(f['x']);xc=np.array(c['x'])
    begin('Three opposite pairs leave the sphere and keep breathing','Identical six-member histories with distinct ancient sites. Independent tangent perturbations are included at launch.')
    panel(45,'Laboratory trajectories');panel(491,'Three nonzero free gaps');panel(970,'Departure from the sphere')
    xy=lambda z:np.array([234,348])+np.asarray(z)*[106,-106]
    th=np.arange(400)*2*np.pi/399;line(xy(np.column_stack((np.cos(th),np.sin(th)))),GRID,1.5)
    for j,col in enumerate(COL):
        for i in [2*j,2*j+1]:
            line(xy(x[::10,i,:2]/160),col,1.6);line(xy(xc[::10,i,:2]/160),col,1.8,'dash')
        dot(xy(x[0,2*j,:2]/160),4,col)
    legend(65,515,'Free',BLACK);legend(183,515,'Sphere constrained',BLACK,True)
    xy=graph(528,903,465,231,0,85,1.3,4.45,[(v,str(v))for v in [0,20,40,60,80]],[(v,str(v))for v in [1.5,2,2.5,3,3.5,4]],'Time','Member separation')
    for j,col in enumerate(COL):
        gap=np.linalg.norm(x[:,2*j]-x[:,2*j+1],axis=-1)
        line(xy(t[::3],gap[::3]),col,1.65);legend(489+135*j,525,f'Pair {j+1}',col)
    xy=graph(1003,1408,465,231,0,85,0,52,[(v,str(v))for v in [0,20,40,60,80]],[(v,str(v))for v in [0,10,20,30,40,50]],'Time','Maximum radial departure (%)')
    for xx,col,style in [(x,BLACK,'solid'),(xc,COL[0],'dash')]:
        miss=np.max(abs(np.linalg.norm(xx,axis=-1)/160-1),axis=1)*100;line(xy(t[::3],miss[::3]),col,2,style)
    legend(983,525,'Free',BLACK);legend(1110,525,'Sphere constrained',COL[0],True)
    foot('Smooth short-range variant. R = 160. EOM solver point trajectories, step 0.05. The left panel uses the equatorial projection; each dot marks one pair at launch.')
    save('smooth-three-free-pairs-from-one-sphere')

def villarceau():
    src=DATA/'villarceau-optimized';f=next(p for p in src.glob('R1e-05_b0.5_ph0_mu-*_delta0.01_n512.npz'))
    with np.load(f)as g:t=g['time'];x=g['x']/1e-5
    turn=t/np.pi
    begin('Four free members on two Villarceau circles','Each pair starts on a different circle of one fixed torus. A small difference in the launch rates delays departure.')
    panel(45,'The two circle paths');panel(490,'Largest tube error');panel(970,'Changing the launch rates')
    ctr=(226,350);scale=125;t0=np.linspace(0,2*np.pi,129);b=.5
    for v in np.arange(0.,2*np.pi,np.pi/5):
        line(cam(np.c_[(1+b*np.cos(v))*np.cos(t0),(1+b*np.cos(v))*np.sin(t0),np.full_like(t0,b*np.sin(v))],ctr,scale,-.75,.80),GRID)
    for u in np.arange(0.,2*np.pi,np.pi/8):
        line(cam(np.c_[(1+b*np.cos(t0))*np.cos(u),(1+b*np.cos(t0))*np.sin(u),b*np.sin(t0)],ctr,scale,-.75,.80),GRID)
    for j in range(4):
        p=cam(x[turn<=.47,j],ctr,scale,-.75,.80);line(p,COL[j%2],3);dot(p[0],4,COL[j%2])
    legend(64,515,'Positive',COL[0]);legend(198,515,'Negative',COL[1])
    xy=graph(531,896,465,231,0,51,0,1.04,[(v,str(v))for v in [0,10,20,30,40,50]],[(v,str(v))for v in [0,.25,.5,.75,1]],'Nominal turns after release','Deviation (% of tube radius)')
    miss=np.max(abs(np.hypot(np.hypot(x[:,:,0],x[:,:,1])-1,x[:,:,2])/.5-1),axis=1)*100
    line(xy(turn,miss),COL[0],1.1)
    xy=graph(1010,1408,465,231,3.3e-5,2.7e-8,8,22000,[(1e-5,'1e-5'),(1e-6,'1e-6'),(1e-7,'1e-7'),(3e-8,'3e-8')],[(10,'10'),(100,'100'),(1000,'1,000'),(10000,'10,000')],'Major radius / weakening length','Nominal turns to 1% tube exit',True,True)
    rows=[json.loads(p.read_text())for p in src.glob('*.json')]
    for flag,col in [(True,COL[0]),(False,COL[1])]:
        a=sorted([r for r in rows if r['b']==.5 and r['phase']==0 and r['tolerance']==.01 and r['steps_per_period']==512 and bool(r['mu'])==flag],key=lambda v:v['r'])
        p=xy([r['r']for r in a],[r['exit_or_end']for r in a]);line(p,col,1.7)
        for pp in p:dot(pp,3,col)
    legend(985,525,'Tuned rates',COL[0]);legend(1170,525,'Equal launch rates',COL[1])
    foot('Smooth short-range variant. The tube radius is half the major radius. The left and middle use a major radius of 1e-5. The left panel shows the first 0.47 turn.')
    save('smooth-four-variable-rate-villarceau-windings')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('figure',choices=['latitude','staged','villarceau']);a=p.parse_args();globals()[a.figure]()
