"""Trace a certified random launch using the exact two-arrival equations and the four-path EOM."""
import argparse
import json
from pathlib import Path
import runpy
import subprocess
import numpy as np
from scipy.integrate import solve_ivp
from scipy.signal import find_peaks

HERE=Path(__file__).resolve().parent
sat=runpy.run_path(str(HERE/'smooth_superwake_flight_20261123/satellites.py'))
eom=runpy.run_path(str(HERE/'smooth-collection-eom.py'))
verify=runpy.run_path(str(HERE/'smooth-cloud-confinement.py'))['verify']

def frame(v):
    e=v/np.linalg.norm(v);b=np.eye(3)[np.argmin(abs(e))]
    b-=e*(e@b);b/=np.linalg.norm(b)
    return np.stack((e,b,np.cross(e,b)))

def controls():
    f=frame(np.array([0.,0.,2.]))
    assert np.linalg.norm(f-np.array([[0,0,1],[1,0,0],[0,1,0]]))<1e-14
    sat['test']()
    print('Permuted Cartesian coordinates and two explicit retarded rows passed.',flush=True)

def direct(witness,times):
    p=np.array(witness['x']);v=np.array(witness['v']);paths=p+times[:,None,None]*v
    rows=[]
    for pair in witness['pairs']:
        i,j=pair['leader'],pair['trailer'];U=np.linalg.norm(v[i]);F=frame(v[i])
        z=np.r_[F@(p[j]-p[i]),F@(v[j]-v[i])]
        rhs=lambda t,s:np.r_[s[3:],sat['cone_rows'](U,s[:3])[0]]
        sol=solve_ivp(rhs,[0,times[-1]],z,method='DOP853',rtol=2e-12,atol=2e-13,t_eval=times)
        assert sol.success
        rel=sol.y[:3].T;vel=sol.y[3:].T
        paths[:,j]=paths[:,i]+np.einsum('ti,ij->tj',rel,F)
        assert np.isfinite(paths[:,j]).all()
        distance=np.linalg.norm(rel,axis=1);theta=np.unwrap(np.arctan2(rel[:,2],rel[:,1]))
        E=np.array([sat['cone_rows'](U,x)[1] for x in rel])+np.sum(vel**2,axis=1)/2
        rows.append(dict(leader=i,trailer=j,angle_degrees=float(np.rad2deg(np.arctan2(np.linalg.norm(np.cross(v[i],v[j])),v[i]@v[j]))),
                         release_gap=float(distance[0]),min_gap=float(min(distance)),max_gap=float(max(distance)),
                         turns=float((theta[-1]-theta[0])/(2*np.pi)),peaks=len(find_peaks(distance,prominence=.005)[0]),
                         max_energy_drift=float(max(abs(E-E[0])))))
    return paths,rows

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--source',type=Path)
    p.add_argument('--which',choices=['one','two','three']);p.add_argument('--end',type=float);p.add_argument('--step',type=float)
    p.add_argument('--binary',type=Path);p.add_argument('--out',type=Path);a=p.parse_args()
    if a.controls:controls()
    else:
        source=json.loads(a.source.read_text());witness=source['witness'] if a.which=='three' else source['witnesses'][a.which]
        verify(witness)
        h=a.step;times=np.arange(round(a.end/h)+1)*h;assert times[-1]==a.end
        target,rows=direct(witness,times)
        extra={};summary=dict(draw=witness.get('draw',witness.get('source_draws')),step=h,end=a.end,pairs=rows)
        if a.binary:
            req=eom['make_request'](witness['x'],witness['v'],witness.get('polarities',[1,-1,1,-1]),256,a.end,h,1e-10)
            raw=subprocess.run([a.binary,'eom-v2'],input=json.dumps(dict(operation='evolve',request=req)),capture_output=True,
                               text=True,timeout=2400,check=True)
            out=json.loads(raw.stdout);assert out.get('status') in ['completed','halted'],str(out)[:260]
            t,x,v=eom['read_states'](out,np.array(witness['x']),np.array(witness['v']))
            assert np.array_equal(times[:len(t)],t)
            summary.update(eom_status=out['status'],eom_end=float(t[-1]),eom_max_component_error=float(abs(x-target[:len(t)]).max()),model=out['modelDigest'])
            extra=dict(eom=x,eom_t=t)
        np.savez_compressed(str(a.out)+'.npz',t=times,x=target,**extra)
        a.out.write_text(json.dumps(summary,indent=2)+'\n')
        print(summary,flush=True)
