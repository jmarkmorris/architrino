"""Unrestricted EOM follow-up of the one Cartesian cohort preparation that reached its speed guard first."""
import argparse
import concurrent.futures
import json
import numpy as np
from prepare import DATA
from eom_runs import BINARY,run


def one(h):
    folder=DATA/'censored-release'
    result,x,v,_,elapsed=run('random',12.,.6,17005,False,6.,h,phase_step=.04)
    t=np.array([0]+[float(s['end'])for s in result['publishedExtensions'][0]['segments']])
    error=np.max(abs(np.linalg.norm(x,axis=-1)/12-1),axis=1)
    speed=np.linalg.norm(v,axis=-1).max(axis=1)
    def first(condition):
        where=np.flatnonzero(condition)
        return None if not len(where) else float(t[where[0]])
    row=dict(binary=str(BINARY),build=result['resolvedModel']['build'],step=h,history_phase_step=.04,status=result['status'],
             halt=result['halt']['code'],last=t[-1],exit1=first(error>=.01),exit5=first(error>=.05),
             first_wake=first(speed>=1),max_speed=float(speed.max()),last_error=float(error[-1]),seconds=elapsed)
    (folder/f'h{h:g}.json').write_text(json.dumps(row,indent=1))
    np.savez_compressed(folder/f'h{h:g}.npz',t=t,x=x,v=v,radial=error,speed=speed)
    print(row,flush=True)


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--control',action='store_true')
    args=parser.parse_args()
    if args.control:
        result,x,v,_,_=run('one',12.,.6,17005,False,6.,.025,phase_step=.04)
        t=np.arange(len(x))*.025
        assert result['status']=='completed'
        assert np.max(abs(x[:,0]-x[0,0]-t[:,None]*v[0,0]))<2e-10
        print('Unrestricted free tangent and independently known 1% exit passed.',flush=True)
        d=np.linalg.norm(x[:,0],axis=1)/12-1
        assert abs(t[np.flatnonzero(d>=.01)[0]]-12*np.sqrt(1.01**2-1)/.6)<.025
        return
    (DATA/'censored-release').mkdir(exist_ok=True)
    with concurrent.futures.ProcessPoolExecutor(2) as pool:
        list(pool.map(one,[.025,.0125,.00625,.003125]))
if __name__=='__main__':main()
