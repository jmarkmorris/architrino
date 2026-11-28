"""Independent full-vector verification and mode search for long-separated two-circle balances."""
import argparse
from concurrent.futures import ProcessPoolExecutor,as_completed
import json
import numpy as np
from scipy.optimize import brentq,root
from modes import ledger,modal_matrix,controls as mode_controls
from search import OUT


def scan(rec):
    order=rec['n'];c=np.array(rec['cyl']);q=np.array(rec['signs']);w=float(rec['omega']);R=c[0,0]
    rows=[ledger(c,q,w,i) for i in range(4)]
    wanted=np.tile([-w*w*R,0,0],(4,1))
    defect=np.array([a for a,row in rows])-wanted
    pairs=[]
    for k in [0,1]:
        m=modal_matrix(k,2,w,[0,2],[rows[0][1],rows[2][1]])
        # Reflection through the midpoint interchanges planes and flips z, leaving
        # both parity combinations of the two 3D ring vectors. Treat each as 3x3.
        for parity in [1,-1]:
            G=parity*np.diag([1.,1.,-1.])
            def matrix(l):
                M=m(l)
                return M[:,:3,:3]+M[:,:3,3:]@G
            def det(l):return np.linalg.det(matrix(l))
            found={}
            def insert(z):
                if z.real<1e-10 or z.real>2 or abs(z.imag)>6: return
                M=matrix(z)[0];_,s,vh=np.linalg.svd(M)
                if s[-1]>5e-9: return
                v=vh[-1].conj();v*=np.exp(-1j*np.angle(v[np.argmax(abs(v))]))
                key=(round(z.real,9),round(z.imag,7))
                found[key]=dict(lam_re=float(z.real),lam_im=float(z.imag),smin=float(s[-1]),
                    local_re=np.array([v,G@v]).real.tolist(),local_im=np.array([v,G@v]).imag.tolist(),
                    ring_normal_fraction=float(np.linalg.norm(v[[0,2]])/np.linalg.norm(v)))
            scales=np.geomspace(1e-10,2,760)
            fd=det(scales).real
            for idx in np.flatnonzero(fd[:-1]*fd[1:]<0):
                val=brentq(lambda a:det(a)[0].real,scales[idx],scales[idx+1],xtol=1e-14)
                insert(complex(val))
            # Oscillatory roots may approach imaginary multiples of the circular frequency.
            base=[0,.25,.5,.75,1.,1.25,1.5,1.75,2.,2.5,3.]
            for fr in base:
                for offs in [-.06,.002,.065]:
                    for alpha in [max(1e-6,R),.06,.27]:
                        def f(p):
                            z=complex(*p)
                            if z.real<-.5 or abs(z.imag)>9:return [1e3,1e3]
                            dz=det(z)[0]
                            return [dz.real,dz.imag]
                        sol=root(f,[alpha,w*fr+offs],tol=2e-11)
                        if sol.success:insert(complex(*sol.x))
            pairs.append(dict(k=k,parity=parity,roots=sorted(found.values(),key=lambda v:v['lam_re'],reverse=True)))
    return dict(n=order,radius=R,omega=w,full_relative_defect=float(np.max(np.linalg.norm(defect,axis=1))/(w*w*R)),
                absolute_components=np.max(abs(defect),axis=0).tolist(),sectors=pairs)


def controls():
    mode_controls()
    # A rectangular, prescribed static pair of diameters at +/-h is reflection-invariant.
    # Its full determinant must factor into the two parity determinants at any frequency.
    c=np.array([[.4,0.,.7],[.4,np.pi,.7],[.4,0.,-.7],[.4,np.pi,-.7]])
    q=np.array([1,-1,-1,1]);rows=[ledger(c,q,0.,i)[1] for i in [0,2]]
    M=modal_matrix(1,2,0.,[0,2],rows)(.41+1.23j)[0]
    S=np.diag([1.,1.,-1.])
    product=np.linalg.det(M[:3,:3]+M[:3,3:]@S)*np.linalg.det(M[:3,:3]-M[:3,3:]@S)
    error=abs(product-np.linalg.det(M))/abs(product)
    assert error<1e-13
    print(json.dumps(dict(controls='pass',parity_determinant_factorization=float(error))),flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','scan'])
    p.add_argument('--orders',type=int,default=12);p.add_argument('--workers',type=int,default=6)
    args=p.parse_args();controls()
    if args.mode=='controls':return
    records=[json.loads(l) for l in (OUT/'separated-32.jsonl').open() if json.loads(l)['n']<=args.orders]
    with ProcessPoolExecutor(max_workers=args.workers) as ex,(OUT/f'separated-modes-{args.orders}.jsonl').open('w',buffering=1) as dest:
        fs=[ex.submit(scan,r) for r in records]
        for i,f in enumerate(as_completed(fs)):
            rec=f.result();dest.write(json.dumps(rec)+'\n');print(i+1,len(fs),rec['n'],flush=True)


if __name__=='__main__':main()
