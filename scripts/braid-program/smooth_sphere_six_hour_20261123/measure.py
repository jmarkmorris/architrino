"""Geometry diagnostics. Opposite signs are consecutive in the input, with positive first."""
import numpy as np
from prepare import MATCH

def geometry(x,v,radius):
    norms=np.linalg.norm(x,axis=2)
    positive=x[:,0::2,:]
    ds=np.linalg.norm(positive[:,:,None,:]-x[:,None,1::2,:],axis=3)
    costs=np.stack([np.sum(ds[:,np.arange(3),(p-1)//2]**2,axis=1) for p in MATCH],axis=1)
    which=np.argmin(costs,axis=1)
    p=(MATCH[which]-1)//2
    ix=np.arange(len(x))[:,None]
    i=np.arange(3)
    best=ds[ix,i,p]
    mask=np.zeros_like(ds,dtype=bool)
    mask[ix,i,p]=True
    other=np.where(mask,np.inf,ds)
    alt=np.minimum(np.min(other,axis=2),np.min(other,axis=1)[ix,p])
    ratio=best/np.maximum(alt,1e-14*radius)
    # Positions are measured in the original laboratory frame. The angular fit has no translating center.
    eye=np.eye(3)
    inertia=np.einsum('ti,ab->tab',norms**2,eye)-np.einsum('tia,tib->tab',x,x)
    moment=np.cross(x,v).sum(axis=1)
    omega=np.einsum('tab,tb->ta',np.linalg.pinv(inertia),moment)
    dw=v-np.cross(omega[:,None,:],x)
    total=np.sum(v**2,axis=(1,2))
    rotating=1-np.sum(dw**2,axis=(1,2))/np.maximum(total,1e-30)
    rotating[total<1e-26]=0
    return dict(deviation=np.max(abs(norms/radius-1),axis=1),speed=np.max(np.linalg.norm(v,axis=2),axis=1),
                which=which,ratio=ratio,matched_distance=best/radius,rotation=rotating,omega=omega)


def first(t,test):
    hit=np.flatnonzero(test)
    return None if not len(hit) else float(t[hit[0]])


def summary(t,x,v,r,support=None,net=None):
    g=geometry(x,v,r)
    # The primary window ends before any represented member reaches .95 wake speed.
    w=first(t,g['speed']>=.95)
    use=t<(w if w is not None else np.inf)
    ix=np.where(use)[0]
    def duration_fraction(condition):
        return float(np.mean(condition[:-1])) if len(condition)>1 else None
    out=dict(last=float(t[-1]),speed95=w,peak_speed=float(g['speed'].max()))
    for e in [.01,.05,.1,.5]:
        out[f'exit_{e:g}']=first(t,g['deviation']>=e)
    if not len(ix):
        return out
    which=g['which'][ix]
    ratio=g['ratio'][ix]
    out.update(pre95=float(t[ix[-1]]),first_switch=first(t[ix],which!=which[0]),
               initial_match=int(which[0]),last_match=int(which[-1]),switches=int(np.count_nonzero(np.diff(which))),
               original_matching_time=duration_fraction(which==which[0]),
               tight_matching_time=duration_fraction(np.max(ratio,axis=1)<.7),
               tight_mutual_pairs=float(np.mean(np.sum(ratio<.7,axis=1))),
               avg_chord=float(np.mean(g['matched_distance'][ix])),rotation=float(np.mean(g['rotation'][ix])),
               peak_pre95_deviation=float(np.max(g['deviation'][ix])),initial_chord=float(g['matched_distance'][0].mean()))
    if support is not None and len(support):
        j=ix[ix<len(support)]
        ss=np.linalg.norm(support[j],axis=-1)
        out.update(support0_max=float(np.max(ss[0])),support_rms=float(np.sqrt(np.mean(ss**2))),
                   interaction_rms=float(np.sqrt(np.mean(net[j]**2)*3)),
                   support_max=float(np.max(ss)))
    return out


def controls():
    p=np.column_stack((np.cos(np.arange(3)*2*np.pi/3),np.sin(np.arange(3)*2*np.pi/3),np.zeros(3)))
    q=np.column_stack((np.cos(np.arange(3)*2*np.pi/3+.05),np.sin(np.arange(3)*2*np.pi/3+.05),np.zeros(3)))
    x=np.stack([p,q],axis=1).reshape(1,6,3)
    v=np.cross([0.,0.,.7],x)
    g=geometry(x,v,1)
    assert g['which'][0]==0 and np.max(g['ratio'])<.04 and abs(g['rotation'][0]-1)<1e-14
    assert np.linalg.norm(g['omega'][0]-[0,0,.7])<1e-14
    y=x.copy()
    y[:,[1,3]]=y[:,[3,1]]
    xx=np.concatenate((x,y))
    vv=np.cross([0,0,.7],xx)
    row=summary(np.array([0.,1.]),xx,vv,1)
    assert row['first_switch']==1 and row['switches']==1 and row['exit_0.01'] is None
    print('Known synthetic rigid rotation, separated pairs, and permuted labels passed.',flush=True)
if __name__=='__main__': controls()
