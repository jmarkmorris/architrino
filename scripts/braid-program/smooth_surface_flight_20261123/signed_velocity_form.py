"""Independent finite-geometry checks on the first retardation correction."""
import json
import sys
import numpy as np
from scipy.linalg import null_space
from small_sphere import OUT,field


def form(points):
    n=len(points);L=np.zeros((n,3,n,3))
    for i,x in enumerate(points):
        for j,y in enumerate(points):
            r=x-y;d=np.linalg.norm(r)
            if d:L[i,:,j,:]=d*np.eye(3)+np.outer(r,r)/d
    return L.reshape(3*n,3*n)


def controls():
    phi=np.arange(4)*np.pi/2;p=np.column_stack((np.cos(phi),np.sin(phi),np.zeros(4)))
    v=np.column_stack((-np.sin(phi),np.cos(phi),np.zeros(4)));q=(-1.)**np.arange(4);w=q[:,None]*v
    n4=float(np.einsum('i,ij,j->',w.ravel(),form(p),w.ravel()))
    assert abs(n4-(-8-4*np.sqrt(2)))<4e-14
    a=np.array([[1.,0,0],[-1.,0,0]]);w=np.array([[0.,1.,0.],[0.,-1.,0.]])
    exact=np.einsum('i,ij,j->',w.ravel(),form(a),w.ravel())
    assert exact==-4.
    print(json.dumps(dict(controls='pass',explicit_two_site_power=exact,explicit_alternating_square=n4)),flush=True)


def test():
    rng=np.random.default_rng(1922819);rows=[]
    for n in [3,4,6,8,12,16,24]:
        tight=1e12
        for _ in range(60):
            p=rng.uniform(-.5,.5,(n,3))
            ds=np.linalg.norm(p[:,None,:]-p[None,:,:],axis=2)[np.triu_indices(n,1)]
            L=form(p);Z=null_space(np.tile(np.eye(3),(1,n)))
            energy=-np.linalg.eigvalsh(np.einsum('ai,ab,bj->ij',Z,L,Z,optimize=True))[-1]
            bound=ds.min()/(4*np.sqrt(np.pi*n));tight=min(tight,energy/bound)
        rows.append(dict(n=n,min_measured_to_analytic_coercivity_ratio=float(tight),samples=60))
    phi=np.arange(4)*np.pi/2;p=np.column_stack((np.cos(phi),np.sin(phi),np.zeros(4)));q=(-1.)**np.arange(4)
    powers=[]
    for R in [.2,.1,.05,.025,.0125,.00625,.003125,.0015625]:
        _,v,a,_,first,_=field(R,p,np.ones(4),q)
        powers.append(dict(R=R,exact_over_R=float(np.sum(v*a)/R),first_order=float(np.sum(v*first))))
    return dict(coercivity=rows,dipole_free_square=powers)


if __name__=='__main__':
    controls()
    if len(sys.argv)>1 and sys.argv[1]=='run':
        r=test();print(json.dumps(r),flush=True);(OUT/'signed-velocity-form.json').write_text(json.dumps(r,indent=2)+'\n')
