"""Small-radius secular normal departure for an aligned four-member Villarceau preparation."""
import argparse
import itertools
import json
import numpy as np
from scipy.optimize import minimize, minimize_scalar
from prepare import DATA

def B(z):return z*np.linalg.norm(z,axis=-1,keepdims=True)
def apply_L(z,v):
    l=np.linalg.norm(z,axis=-1,keepdims=True)
    return l*v+z*(np.sum(z*v,axis=-1,keepdims=True)/np.maximum(l,1e-300))

def coefficients(b,phi,mu,n=2048):
    th=(np.arange(n)+.267)*2*np.pi/n
    u=np.stack((np.cos(th),np.sin(th)),axis=1);v=2*np.stack((-np.sin(th),np.cos(th)),axis=1)
    C=np.array([0.,b])
    ep=2*(C+u);em=2*(C-u)
    f=apply_L(2*u,v)+apply_L(2*C,v)+.5*(apply_L(ep,v)+apply_L(em,v))
    fcos=np.mean(f*np.cos(th)[:,None],axis=0);fsin=np.mean(f*np.sin(th)[:,None],axis=0)
    y=.5*(np.sin(th)[:,None]*fcos-np.cos(th)[:,None]*fsin)
    h=(B(ep)+B(em))/4
    u0=np.array([np.cos(phi),np.sin(phi)])
    h0=(B(2*(C+u0))+B(2*(C-u0)))/4
    c=np.mean(h,axis=0)-h0+2*mu*np.array([-np.sin(phi),np.cos(phi)])
    worst=0
    for side,sign in itertools.product([1,-1],[1,-1]):
        x=side*C+sign*u
        pos=np.stack((np.sqrt(1-b*b)*x[:,0],x[:,1],b*x[:,0]),axis=1)
        rho=np.hypot(pos[:,0],pos[:,1])
        grad=np.stack(((rho-1)*pos[:,0]/rho,(rho-1)*pos[:,1]/rho,pos[:,2]),axis=1)/b
        dx=side*c+sign*y
        displaced=np.stack((np.sqrt(1-b*b)*dx[:,0],dx[:,1],b*dx[:,0]),axis=1)
        rate=np.max(abs(np.sum(grad*displaced,axis=1)))/b
        worst=max(worst,rate)
    return float(worst),c,y


def controls():
    v=np.array([.4,-.8]);z=np.array([.7,-.4])
    eps=1e-5
    assert np.linalg.norm((B(z+eps*v)-B(z-eps*v))/(2*eps)-apply_L(z,v))<2e-10
    # For coincident circle centers the ideal doubled pair gives F=8 t_hat and f=2 u.
    th=np.linspace(0,2*np.pi,3001)[:-1]
    u=np.column_stack((np.cos(th),np.sin(th)));t=np.column_stack((-np.sin(th),np.cos(th)))
    f=2*apply_L(2*u,2*t)
    assert np.max(abs(f-8*t))<1e-14
    y=.5*(np.sin(th)[:,None]*np.mean(f*np.cos(th)[:,None],axis=0)
           -np.cos(th)[:,None]*np.mean(f*np.sin(th)[:,None],axis=0))
    assert np.max(abs(y-2*u))<1e-13
    print('Analytic derivative and forced isotropic oscillator secular coefficient controls passed.',flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    if p.parse_args().controls:return controls()
    rows=[]
    for b in [.15,.25,.5,.75,.85]:
        for phi in np.linspace(0,np.pi/2,9):
            fun=lambda mu:coefficients(b,phi,mu)[0]
            opt=minimize_scalar(fun,bounds=(-4,4),method='bounded',options={'xatol':1e-7})
            for mu in [0.,-.5,.5,float(opt.x)]:
                m,c,y=coefficients(b,phi,mu,4096)
                rows.append(dict(aspect=b,phase=float(phi),speed_modulation=mu,rate=m,center_drift=c.tolist(),
                                 leading_winding_coefficient=1/(np.pi*m)))
    (DATA/'villarceau-first-drift.json').write_text(json.dumps(rows,indent=1))
    print('Measured quadratures for',len(rows),'preparations',flush=True)
if __name__=='__main__':main()
