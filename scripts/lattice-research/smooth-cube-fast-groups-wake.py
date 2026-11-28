"""Independent local audit around the first apparent D=0 seed-202 descent toward wake speed.

If an isolated wake event admits finite nonzero entering and outgoing speed slopes
-p,-b, the leading longitudinal wake equation for a new central self return from
s=-u to t>0 is p*u**2=b*t**2. Its age/|J| approaches 1/p+1/sqrt(p*b).
A continuous background with longitudinal projection -p therefore requires
b+1/sqrt(p*b)=p-1/p, hence p>=2 (in K=ell=cf=1 units). This checks the
transverse-in-time class in any spatial dimension. Finite mesh slopes cannot
certify the hypotheses at a true event of the full state-dependent delay system.
"""
import argparse
import json
from pathlib import Path
from runpy import run_path

import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss

OUT=Path('.local-data/smooth-fast-cube/groups')
read=run_path(str(Path(__file__).with_name('smooth-cube-fast-groups.py')))['read']
L=.15


def point_roots(R,vs,age,half):
    # w is source time from the midpoint of this one source slab.
    A=np.sum(vs*vs,axis=1)-1
    B=age-np.sum(R*vs,axis=1);C=np.sum(R*R,axis=1)-age**2
    disc=B*B-A*C
    Q=-B-np.copysign(np.sqrt(np.maximum(0.,disc)),B)
    with np.errstate(divide='ignore',invalid='ignore'):
        ws=np.stack([np.where(A!=0,Q/A,np.where(B!=0,-C/(2*B),np.nan)),np.where((A!=0)&(Q!=0),C/Q,np.nan)])
    branch,site=np.where((disc>0)[None]&(ws>=-half)&(ws<half)&(ws<age))
    w=ws[branch,site];d=age-w;chord=R[site]-w[:,None]*vs[site];J=1-np.sum(chord*vs[site],axis=1)/np.linalg.norm(chord,axis=1)
    return site,chord/(np.abs(J)*(1+d*d)**1.5)[:,None],np.abs(J)


def background(T,t,p,x,i,L):
    if not t[0]<=T<=t[-1]:raise ValueError('receiver outside history')
    k=min(np.searchsorted(t,T,side='right')-1,len(t)-2)
    speed=(x[k+1]-x[k])/(t[k+1]-t[k]);receiver=x[k,i]+(T-t[k])*speed[i]
    rows=0;smallest=np.inf;sw=0;net=np.zeros(3);vertices=np.inf
    # Finite rest replacement; periodic frozen acceleration has the independently
    # established norm <1.4e-11 in this seed's cell.
    r=receiver-x[0];r-=L*np.rint(r/L)
    norm=np.linalg.norm(r,axis=1);inside=norm<T
    if T+np.max(np.linalg.norm(np.diff(x,axis=0),axis=2))>=L/2:raise ValueError('multi-image audit required')
    net-=np.sum(p[i]*p[inside,None]*r[inside]/(1+norm[inside]**2)[:,None]**1.5,axis=0)
    for j in range(k+1):
        end=min(t[j+1],T)
        if end<=t[j]:continue
        V=(x[j+1]-x[j])/(t[j+1]-t[j]);half=(end-t[j])/2;ago=T-(t[j]+half)
        R=receiver-(x[j]+half*V);R-=L*np.rint(R/L)
        distance=np.linalg.norm(R,axis=1)
        active=distance<=ago+half*(1+np.linalg.norm(V,axis=1))+1e-13
        # The strictly forward projection test separately excludes the entire central
        # self line; no returning self image can enter the tiny reception cone here.
        active[i]=False
        site,field,J=point_roots(R[active],V[active],ago,half)
        source=np.flatnonzero(active)[site]
        rows+=len(source);sw+=int(np.sum(source==i))
        if len(J):smallest=min(smallest,float(J.min()))
        net+=np.sum((p[i]*p[source])[:,None]*field,axis=0)
        ends=receiver-x[j];ends-=L*np.rint(ends/L)
        e=np.abs(np.linalg.norm(ends,axis=1)-(T-t[j]));e[i]=np.inf;vertices=min(vertices,float(e.min()))
    return dict(t=float(T),acceleration=net.tolist(),projection=float(net@speed[i]/np.linalg.norm(speed[i])),partner_rows=rows,
                smallest_abs_J=smallest, min_source_vertex_sphere_gap=vertices,
                outside_periodic_field_abs_bound=1.4e-11,central_postrelease_self=sw)


def analyze(path):
    t,p,x,v=read(path);site=578;s=np.linalg.norm(v[:,site],axis=1)
    crossing=np.flatnonzero(s<=1)
    direction=v[-1,site]/s[-1];projected=np.diff(x[:,site],axis=0)@direction/np.diff(t)
    if min(projected)<=1:raise ValueError('central self exclusion requires uniform forward projection')
    if not len(crossing):return dict(file=path.name,last=float(t[-1]),min_speed=float(s.min()),min_forward_slab_projection=float(projected.min()))
    k=crossing[0]
    est=t[k-1]+(1-s[k-1])*(t[k]-t[k-1])/(s[k]-s[k-1])
    points=np.unique(np.r_[np.linspace(.03740,.03747,29),est,t[k]])
    rows=[background(T,t,p,x,site,L) for T in points if T<=t[-1]]
    # On the accepted polygonal background, integrate velocity backwards
    # from the saved endpoint to separate within-step interpolation error.
    # The source knots can generate small jumps; two quadratures test sensitivity.
    restored=[]
    for order in (4,8):
        nodes,weights=leggauss(order)
        def gap(T):
            half=(t[k]-T)/2
            times=T+half*(1+nodes)
            impulse=sum(w*np.array(background(ti,t,p,x,site,L)['acceleration']) for w,ti in zip(weights,times))*half
            return np.linalg.norm(v[k,site]-impulse)-1
        when=brentq(gap,max(t[k-1],.03740),t[k],xtol=1e-13)
        restored.append(dict(order=order,t=float(when),background=background(when,t,p,x,site,L)))
    return dict(file=path.name,restored_incoming=restored,dt=float(t[1]),last=float(t[-1]),speed0=float(s[0]),speed_before=float(s[k-1]),speed_below=float(s[k]),
        last_speed=float(s[-1]),first_bracket=t[k-1:k+1].tolist(),linear_interpolated_time=float(est),
        incoming_secant=float((s[k]-s[k-1])/(t[k]-t[k-1])),min_forward_slab_projection=float(projected.min()),
        min_segment_speed=float(np.min(np.linalg.norm(np.diff(x[:,site],axis=0),axis=1)/np.diff(t))),
        sampled_background=rows)


def control():
    # Source through x=0 at s=0 with v=2; observation x=-1,T=0. The two
    # ages 1/3,1 are represented on a source slab with midpoint s=-.75.
    i,rows,j=point_roots(np.array([[.5,0.,0.]]),np.array([[2.,0.,0.]]),.75,.75)
    assert len(i)==2 and np.allclose(sorted(j),[1,3]) and np.isclose(rows[:,0].sum(),1/2**1.5-3/10**1.5)
    # No outgoing regular slope is possible for p<2; p=2,b=1/2 is critical.
    p=2.;b=.5
    assert abs(b+1/np.sqrt(p*b)-(p-1/p))<1e-14
    (OUT/'wake-controls.txt').write_text('Known exact two-row source slab and critical wake slope passed.\n')


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--control',action='store_true');ap.add_argument('traces',type=Path,nargs='*');a=ap.parse_args()
    if a.control:control()
    else:
        if not (OUT/'wake-controls.txt').exists():raise ValueError('run controls first')
        (OUT/'seed202-wake-audit.json').write_text(json.dumps([analyze(f) for f in a.traces],indent=1)+'\n')
