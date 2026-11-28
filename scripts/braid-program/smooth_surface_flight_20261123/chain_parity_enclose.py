"""Interval certificates for unstable odd-chain modes on enclosed equilibrium geometries."""
import argparse
import json
from concurrent.futures import ProcessPoolExecutor, as_completed
import numpy as np
import mpmath as mp
from chain_parity import OUT,charge

iv=mp.iv
iv.dps=55


def coefficients(geo,direction):
    size=geo['m'];width=iv.mpf(geo['box_half_width'])
    x=[iv.mpf(v)+width*iv.mpf([-1,1]) for v in geo['positions']]
    xs=[-v for v in reversed(x)]+[iv.mpf(0)]+x
    rows=[]
    for idx,r in enumerate(x):
        diag=iv.mpf(0);terms=[]
        for j in range(-size,size+1):
            if idx+1==j:continue
            d=abs(r-xs[size+j]);w=charge(idx+1)*charge(j)/(1+d*d)**iv.mpf('1.5')
            h=w*(1-3*d*d/(1+d*d)) if direction=='axial' else w
            b=w*d if direction=='axial' else iv.mpf(0)
            diag+=h
            if j:terms.append((abs(j)-1,1 if j>0 else -1,d,h,b))
        rows.append((diag,terms))
    return rows


def pencil(rows,z):
    size=len(rows);M=iv.matrix(size);der=iv.matrix(size)
    for i,(diag,terms) in enumerate(rows):
        M[i,i]=z*z-diag;der[i,i]=2*z
        for j,parity,d,h,b in terms:
            arrival=parity*iv.exp(-d*z)
            M[i,j]+=arrival*(h-z*b)
            der[i,j]+=arrival*(-b-d*(h-z*b))
    return M,der


def point(z):
    return iv.mpc(iv.mpf(str(z.real)),iv.mpf(str(z.imag)))


def contraction(matrix_function,z,v,eps=2e-8):
    n=len(v);pivot=int(np.argmax(abs(v)));v=v/v[pivot]
    other=[j for j in range(n) if j!=pivot]
    centres=[point(z)]+[point(v[j]) for j in other]
    step=iv.mpf(str(eps))*iv.mpf([-1,1]);width=iv.mpc(step,step)
    def system(u):
        vec=iv.matrix(n,1);vec[pivot]=1
        for j,vj in zip(other,u[1:]):vec[j]=vj
        M,dM=matrix_function(u[0])
        J=iv.matrix(n,n)
        col=dM*vec
        for i in range(n):
            J[i,0]=col[i]
            for k,j in enumerate(other,1):J[i,k]=M[i,j]
        return M*vec,J
    F,J=system(centres)
    approx=np.array([[complex(float(J[i,j].real.mid),float(J[i,j].imag.mid)) for j in range(n)] for i in range(n)])
    inverse=np.linalg.inv(approx)
    B=iv.matrix([[point(inverse[i,j]) for j in range(n)] for i in range(n)])
    _,whole=system([u+width for u in centres]);G=iv.eye(n)-B*whole
    shifted=-B*F+G*iv.matrix([width]*n)
    norm=max(float(sum(abs(G[i,j].real)+abs(G[i,j].imag) for j in range(n)).b) for i in range(n))
    ratio=max(float(max(abs(entry.real).b,abs(entry.imag).b))/eps for entry in shifted)
    return dict(contraction=norm,inclusion=ratio,half_width=eps,certified=norm<1 and ratio<1)


def controls():
    z=.25+.6j;Z=point(z)
    def test(lam):return iv.matrix([[lam-Z,iv.mpf(0)],[iv.mpf(0),lam+1]]),iv.eye(2)
    good=contraction(test,z,np.array([1.,0.]));bad=contraction(test,z+.001,np.array([1.,0.]))
    assert good['certified'] and not bad['certified']
    print(json.dumps(dict(controls='pass',explicit_root=good,wrong_box=bad)),flush=True)


def certify(geo,rec,mode):
    rows=coefficients(geo,rec['direction'])
    z=complex(mode['real'],mode['imag'])
    vector=np.array(mode['vector_re'])+1j*np.array(mode['vector_im'])
    result=contraction(lambda q:pencil(rows,q),z,vector)
    assert result['certified'] and z.real>result['half_width']
    return dict(n=geo['n'],direction=rec['direction'],growth=[z.real,z.imag],**result)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('mode',choices=['controls','certify'])
    ap.add_argument('--outer',type=int,default=10);ap.add_argument('--workers',type=int,default=4)
    args=ap.parse_args();controls()
    if args.mode=='controls':return
    geometry={v['n']:v for l in (OUT/f'chain-parity-balance-{args.outer}.jsonl').open() if (v:=json.loads(l))['balance']}
    modes=[json.loads(l) for l in (OUT/f'chain-parity-modes-{args.outer}.jsonl').open()]
    with ProcessPoolExecutor(max_workers=args.workers) as pool,(OUT/f'chain-parity-certificates-{args.outer}.jsonl').open('w',buffering=1) as out:
        jobs=[pool.submit(certify,geometry[r['n']],r,m) for r in modes for m in r['modes']]
        for i,f in enumerate(as_completed(jobs)):
            r=f.result();out.write(json.dumps(r)+'\n');print(i+1,len(jobs),r['n'],flush=True)


if __name__=='__main__':main()
