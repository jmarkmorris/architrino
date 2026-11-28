"""Check predicted first secular exit and the change from tuning two initial pair rates."""
import argparse
import concurrent.futures
import itertools
import json
import numpy as np
from prepare import DATA
from villarceau import coeff,run
from villarceau_drift import coefficients

def one(c):
    r,b,ph,mu,tol,mesh=c
    folder=DATA/'villarceau-optimized'
    tag=f'R{r:g}_b{b:g}_ph{ph:g}_mu{mu:g}_delta{tol:g}_n{mesh}'
    out=folder/(tag+'.json')
    if out.exists():return
    slope,center,_=coefficients(b,ph,mu)
    pred=tol/(np.pi*r*slope)
    waves=coeff(ph,r*mu,r,0,1,'opposed')
    rate=run(r,b,2.,waves,mesh,np.ceil(1.35*pred+5),tol,
             save=folder/(tag+'.npz') if r==1e-5 and tol==.01 and mesh==512 else False)
    rate.update(r=r,b=b,phase=ph,mu=mu,tolerance=tol,predicted=pred,slope=slope,center_drift=center.tolist())
    out.write_text(json.dumps(rate,indent=1))
    print(tag,'exit',rate['exit_or_end'],'pred',round(pred,4),flush=True)


def main():
    p=argparse.ArgumentParser();p.add_argument('--long',action='store_true');a=p.parse_args()
    (DATA/'villarceau-optimized').mkdir(exist_ok=True)
    if a.long:
        jobs=[(r,.5,0.,mu,.01,n) for r,mu,n in itertools.product([1e-7,3e-8],[-.2146771,0.],[256,512])]
    else:
        jobs=[]
        for r,b,ph,tol,n in itertools.product([3e-5,1e-5,3e-6],[.25,.5,.75],[0.,np.pi/2],
                                             [.0025,.005,.01],[256,512]):
            _,c,_=coefficients(b,ph,0.)
            mu=-.5*(c@np.array([-np.sin(ph),np.cos(ph)]))
            jobs += [(r,b,ph,q,tol,n)for q in [0,mu]]
    with concurrent.futures.ProcessPoolExecutor(2) as pool:list(pool.map(one,jobs))
if __name__=='__main__':main()
