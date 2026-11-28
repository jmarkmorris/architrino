"""Render the 32-member fixed-torus preparation, sampled trajectories, and departures."""
from pathlib import Path
import json
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from choreo import OUT,basis

ROOT=Path(__file__).resolve().parents[3];S=1.6;L=(1420,815)
im=Image.new('RGB',tuple(round(x*S) for x in L),'#fbfcfa');dr=ImageDraw.Draw(im)
ink='#173943';soft='#4d6770';grid='#d5e1df';teal='#137664';blue='#335f9d';rose='#a84c3c';gray='#91a6a6'
def txt(x,y,s,pt=17,col=ink,bold=False,anchor='la'):
    p=Path('/System/Library/Fonts/Supplemental')/('Arial Bold.ttf' if bold else 'Arial.ttf')
    dr.text((x*S,y*S),s,font=ImageFont.truetype(str(p),round(pt*S)),fill=col,anchor=anchor)
def line(xy,col,width=1):
    dr.line([(round(float(x)*S),round(float(y)*S)) for x,y in xy],fill=col,width=max(1,round(width*S)),joint='curve')
def dot(x,y,r,col,outline=None):
    dr.ellipse(((x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S),fill=col,outline=outline,width=round(S))
def dashed(points,col,width=1):
    for j in range(0,len(points)-1,4):line(points[j:j+3],col,width)
def world(data,major,tube):
    az=-.34;el=.39;cam=np.array([[np.cos(az),-np.sin(az),0],[-np.sin(az)*np.sin(el),-np.cos(az)*np.sin(el),np.cos(el)]])
    proj=lambda p:(p@cam.T)*[12.8,-12.8]+[350.,301.]
    t=np.linspace(0,2*np.pi,241);co,si=np.cos(t),np.sin(t)
    for phi in np.arange(24)*2*np.pi/24:
        r=major+tube*co;xyz=np.column_stack([r*np.cos(phi),r*np.sin(phi),tube*si]);line(proj(xyz),'#dce6e0',.9)
    for mer in np.arange(12)*2*np.pi/12:
        r=major+tube*np.cos(mer);xyz=np.column_stack([r*co,r*si,np.full(len(t),tube*np.sin(mer))]);line(proj(xyz),'#ccd9d5',1)
    pairs=data['initial'][::2]
    for k,(x,y) in enumerate(proj(pairs)):dot(x,y,4.8,teal if pairs[k,2]>0 else blue,'white')
    kx,ky=proj(pairs)[0];line([(kx,ky),(kx+20,ky-19),(kx+74,ky-19)],teal,1.5);txt(kx+20,ky-24,'one pair',12,teal,anchor='ls')
    txt(74,448,'Each marked site holds two opposite polarities. Their separation',15,soft)
    txt(74,471,'is visible in the magnified trajectory at right.',15,soft)
def local(data,c,w,major,tube):
    x0,z0=c[:,0];wave=data['first_period_xyz'];r=np.linalg.norm(wave[:,:,:2],axis=2);z=wave[:,:,2]
    X=(r-x0)*1000;Z=(z-z0)*1000
    ph=np.linspace(0,2*np.pi,513);B=basis((len(c[0])-1)//2,ph)[0];nom=(np.einsum("nk,dk->nd",B,c)-c[:,0])*1000
    # Preserve the same scale for cylindrical radius and vertical position.
    extent=max(abs(nom).max()*1.45,1.0)
    left,right,top,bottom=860.,1280.,188.,404.;cx=(left+right)/2;cy=(top+bottom)/2;scale=(bottom-top)/(2*extent)
    def xy(x,y):return np.column_stack([cx+np.asarray(x)*scale,cy-np.asarray(y)*scale])
    tick=.5 if extent<1.8 else 1.
    for val in np.arange(-2,2.1,tick):
        if abs(val)>extent*1.65:continue
        xx=cx+val*scale;yy=cy-val*scale
        if left<=xx<=right:
            line([(xx,top),(xx,bottom)],grid,.8);txt(xx,bottom+7,f'{val:g}',12,soft,anchor='ma')
        if top<=yy<=bottom:
            line([(left,yy),(right,yy)],grid,.8);txt(left-9,yy,f'{val:g}',12,soft,anchor='rm')
    xx=np.linspace((left-cx)/scale,(right-cx)/scale,501)
    target=(np.sqrt(np.maximum(0,tube*tube-(x0+xx/1000-major)**2))-z0)*1000
    ok=np.abs(target)<extent;dashed(list(xy(xx[ok],target[ok])),gray,1.8)
    line(xy(nom[:,0],nom[:,1]),'#647e78',1.4)
    mid=len(wave)//2
    for j,col in enumerate([teal,rose]):
        pts=xy(X[:mid+1,j],Z[:mid+1,j]);line(pts,col,3.1)
        for x,y in pts[::4]:dot(x,y,2.5,col)
    for j,col in enumerate([teal,rose]):
        x,y=xy(X[:1,j],Z[:1,j])[0];dot(x,y,7,col,'white');txt(x,y,'+' if j==0 else '−',10,'white',True,'mm')
    txt((left+right)/2,bottom+29,'Cylindrical radius offset × 10³',14,soft,anchor='ma')
    txt(left-10,top-16,'Height offset × 10³',13,soft)
    txt(773,448,'Colored tracks show each member’s first half-period after release.',15,soft)
    txt(773,471,'The dashed curve is the meridian section of the fixed ring torus.',15,soft)
def graph(P):
    x0,x1,y0,y1=111.,1215.,728.,554.
    def xy(x,y):return x0+(x/260)*(x1-x0),y0-(np.log10(np.maximum(y,.001))+3)/3.16*(y0-y1)
    for value in [.001,.01,.1,1.]:
        _,yy=xy(0,value);line([(x0,yy),(x1,yy)],'#b5c5c0' if value==1 else grid,1.1)
        txt(x0-12,yy,f'{value:g}%',13,soft,anchor='rm')
    for v in np.arange(0,251,25):
        xx,_=xy(v,1);line([(xx,y0),(xx,y0+4)],soft);txt(xx,y0+8,str(v),13,soft,anchor='ma')
    for eps,col in [(1e-5,teal),(1e-6,rose)]:
        obs=np.load(OUT/f'pop-release-certified-1-17-2-{eps}-123.npz');turn=obs['t']/P;perc=100*obs['miss']
        assert np.all(np.diff(turn)>0) and perc[-1]>=1
        peaks=[]
        for j in range(int(turn[-1])+1):
            inds=np.flatnonzero((turn>=j)&(turn<j+1))
            if len(inds):
                i=inds[np.argmax(perc[inds])];peaks.append(xy(turn[i],perc[i]))
        line(peaks,col,2.5);xx,yy=xy(turn[-1],1.)
        dot(xx,yy,4,col);txt(xx+5,yy-9,f'{turn[-1]:.1f}',13,col,True)
    txt((x0+x1)/2,y0+33,'Preparation periods after the unconstrained release',15,soft,anchor='ma')
    txt(1236,xy(0,1)[1],'1% exit',14,soft,True,anchor='lm')
def main():
    data=np.load(OUT/'population-trajectory-certified-17-2-1e-05-123.npz');P=float(data['period']);major=float(data['major']);tube=float(data['tube'])
    rec=json.loads(Path(__file__).with_name('population_32_waveform.json').read_text())
    c,w=np.array(rec['c'],float),float(rec['w']);assert len(data['initial'])==32 and abs(2*np.pi/w-P)<1e-13
    txt(62,32,'Thirty-two free members near a fixed ring torus',36,ink,True)
    txt(64,86,'The first member reaches a distance of 1% of the tube radius after 216 preparation periods.',19,soft)
    line([(62,119),(1356,119)],grid)
    txt(74,140,'The whole assembly at release',22,ink,True);txt(773,140,'One paired site, magnified',22,ink,True)
    world(data,major,tube);local(data,c,w,major,tube)
    line([(62,507),(1356,507)],grid);txt(73,520,'Largest distance from the fixed surface',21,ink,True)
    for xx,lab,col in [(724,'1 in 100,000',teal),(967,'1 in 1,000,000',rose)]:
        line([(xx,535),(xx+26,535)],col,3);txt(xx+34,535,lab,15,col,anchor='lm')
    graph(P);line([(62,777),(1356,777)],grid)
    txt(63,788,'Selected smooth sharp-root variant in normalized units. The plot shows one-period maxima. Perturbations are fractions of the local oscillation amplitude.',14,soft)
    target=ROOT/'content/assets/images/codex-generated/smooth-reception-32-member-torus-release.png';im.save(target,optimize=True);print(target)
if __name__=='__main__':main()
