"""Complex growth rates for the free stationary family in the smooth-reception flight."""
import argparse
from collections import Counter
import json
from pathlib import Path

import numpy as np
from scipy.optimize import root

from smooth_static_flight_20261123 import geometry


def winding(fn, xmin, xmax, ymax, samples):
    vertices = [xmin-1j*ymax, xmax-1j*ymax, xmax+1j*ymax, xmin+1j*ymax]
    perimeter = np.concatenate([np.linspace(a,b,samples,endpoint=False)
                                for a,b in zip(vertices,vertices[1:]+vertices[:1])])
    values = np.concatenate([np.atleast_1d(fn(z)) for z in np.array_split(perimeter, max(1,len(perimeter)//128))])
    jumps = np.angle(np.roll(values,-1)*np.conj(values))
    return round(np.sum(jumps)/(2*np.pi)), np.max(abs(jumps))


def spectrum_triple(axis, sector):
    r = np.sqrt((2**(2/3)-1)/(4-2**(2/3)))
    radii = np.array([r,2*r])
    w = (1+radii**2)**-1.5
    h = w*(1-3*radii**2/(1+radii**2)) if axis == 'axial' else w
    b = radii*w if axis == 'axial' else np.zeros(2)
    def evaluate(z):
        z = np.atleast_1d(z)
        k1,k2 = (np.exp(-z[:,None]*radii)*(h-z[:,None]*b)).T
        d = z*z+h[0]-h[1]
        if sector == 'odd':
            return d-k2
        return (d+k2)*(z*z+2*h[0])-2*k1*k1
    return evaluate


def find_zeros(fn, xmax, ymax):
    solutions = []
    def equations(xy):
        v = fn(complex(*xy))[0]
        return [v.real,v.imag]
    for x in np.linspace(.02,xmax,8):
        for y in np.linspace(.01,ymax,19):
            result = root(equations,[x,y],tol=1e-11)
            z = complex(*result.x)
            if result.success and abs(fn(z)[0]) < 1e-8 and z.real>1e-5 and -1e-5<=z.imag<ymax and z.real<xmax:
                if all(abs(z-other)>1e-6 for other in solutions):
                    solutions.append(z)
    return sorted(solutions,key=lambda z:z.real,reverse=True)


def diagnose_triple():
    for axis in ('axial','transverse'):
        for sector in ('odd','even'):
            fn=spectrum_triple(axis,sector)
            roots=find_zeros(fn,4,4)
            counts=[winding(fn,.001,4,4,n) for n in (512,2048,8192)]
            print(axis,sector,'roots',roots,'contour',counts,flush=True)


def catalog(paths):
    tallies = Counter()
    families = {}
    for path in paths:
        for row in path.read_text().splitlines():
            try:
                block=json.loads(row)
            except json.JSONDecodeError:
                if row==path.read_text().splitlines()[-1] and not path.read_bytes().endswith(b'\n'):
                    continue
                raise
            tallies.update(block['tally'])
            for hit in block['hits']:
                key=tuple(hit['fingerprint'])
                if key not in families or families[key]['residual']>hit['residual']:
                    families[key]=hit
    return tallies,list(families.values())


def dense_matrix(points, signs):
    _,h,outer,weight,dist = geometry(points,signs)
    n,dim=points.shape
    g=weight[:,:,None,None]*outer/np.where(dist>0,dist,1)[:,:,None,None]
    def mat(z):
        z=np.atleast_1d(z)
        zz=z[:,None,None,None,None]
        a=np.exp(-zz*dist[None,:,:,None,None])*(h[None]-zz*g[None])
        a[:,np.arange(n),np.arange(n)] = z[:,None,None,None]**2*np.eye(dim)-h.sum(axis=1)
        return a.transpose(0,1,3,2,4).reshape(len(z),dim*n,dim*n)
    return mat


def chain_scan(item):
    points=np.array(item['points'])
    signs=np.array(item['charges'])
    # Principal-axis projection also handles fits carried out in several dimensions.
    axis=np.linalg.svd(points,full_matrices=False)[2][0]
    xs=points@axis
    order=np.argsort(xs); xs=xs[order]; signs=signs[order]
    R=abs(xs[:,None]-xs[None,:])
    weight=np.outer(signs,signs)/(1+R*R)**1.5
    np.fill_diagonal(weight,0)
    n=len(xs)
    found={}
    for direction in ('axial','transverse'):
        H=weight*(1-3*R*R/(1+R*R)) if direction=='axial' else weight
        g=R*weight if direction=='axial' else 0
        def matrix(z):
            zz=np.atleast_1d(z)[:,None,None]
            M=np.exp(-zz*R)*(H-zz*g)
            M[:,np.arange(n),np.arange(n)] = zz[:,0,0,None]**2-np.sum(H,axis=1)
            return M
        # Schur separation by reflection applies to the exact symmetric chains.
        # Here we search the full matrix on the fitted, possibly rounded geometry.
        determinant=lambda z:np.linalg.det(matrix(z))/(1+abs(np.atleast_1d(z)))**(2*n)
        with np.errstate(over='ignore',invalid='ignore'):
            roots=find_zeros(determinant,3.,5.)
        good=[]
        for z in roots:
            if z.real<.002:continue
            sigma=np.linalg.svd(matrix(z)[0],compute_uv=False)[-1]
            if sigma<2e-8:good.append([z.real,z.imag,float(sigma)])
        found[direction]=good
    return dict(n=n,seed=item['seed'],residual=item['residual'],roots=found)


def test():
    fn=lambda z:(z-.17)*(z-1-1.5j)*(z-1+1.5j)*(z+.2)
    count, largest=winding(fn,.001,4,4,1024)
    assert count==3 and largest<.1,(count,largest)
    got=find_zeros(lambda z:np.atleast_1d(fn(z)),4,4)
    assert len(got)==2 and all(any(abs(v-w)<1e-7 for v in got) for w in [.17,1+1.5j])
    # Two stationary same-sign points at unit distance have transverse odd
    # eigenvalue z^2-(1+exp(-z))/sqrt(8).
    points=np.array([[-.5,0.,0.],[.5,0.,0.]])
    mode=np.array([0.,1.,0.,0.,-1.,0.])
    z=.3+.9j
    residual=dense_matrix(points,np.ones(2))(z)[0]@mode - (z*z-(1+np.exp(-z))/np.sqrt(8))*mode
    assert np.max(abs(residual))<4e-15
    print('Known roots, winding number 3 and two-source transverse parity passed',flush=True)


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--controls',action='store_true')
    ap.add_argument('--triple',action='store_true')
    ap.add_argument('--survey',type=Path,nargs='+')
    ap.add_argument('--chains',type=Path,nargs='+')
    args=ap.parse_args()
    if args.controls: test()
    if args.triple: diagnose_triple()
    if args.survey:
        stats,families=catalog(args.survey)
        print('attempts',sum(stats.values()),dict(stats),'fingerprints',len(families))
        for item in sorted(families,key=lambda d:(len(d['charges']),d['rank'],d['seed'])):
            print('N',len(item['charges']),'rank',item['rank'],'seed',item['seed'],'min d',round(item['minimum'],6),'max J',round(item['static_eigenmax'],8),'positive real root',item['real_rate'])
    if args.chains:
        _,families=catalog(args.chains)
        for item in families:
            if item['rank']==1 and item['real_rate'] is None:
                print(json.dumps(chain_scan(item)),flush=True)


if __name__=='__main__':
    main()
