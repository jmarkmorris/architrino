"""EOM solver point evolution. Pair geometry and preparation match the research survey."""
import argparse
import gzip
import json
import os
import math
import time
import subprocess
import numpy as np
from prepare import ROOT, DATA, draw, history_segments

BINARY = os.environ.get('ARCHITRINO_SIX_SPHERE_EOM',str(ROOT/'.tmp/eom-native-dev/eom_borg_shadow_cli'))


def run(kind, radius, speed, seed, surface, duration, step, velocity='independent', phase_step=.18, save=None):
    x,v,q = draw(kind,radius,speed,seed,velocity)
    paths = [dict(pathId=f'p{i}',charge=str(q[i]),history=dict(kind='cubic',segments=segments))
             for i,segments in enumerate(history_segments(x,v,radius,phase_step))]
    return run_paths(kind,radius,paths,surface,duration,step,save)


def run_paths(kind,radius,paths,surface,duration,step,save=None,geometry=None):
    model = dict(compositionId='smooth-short-range-surface/v1' if surface else 'smooth-short-range/v1',
                 constraint='surface' if surface else 'none',speedDomain='unrestricted',boundaryPolicy='none',
                 fieldSpeed='1',coupling='1')
    if surface:
        model.update(geometry=geometry or dict(kind='sphere',radius=str(radius)))
    req = dict(schema='eom_evolution_request/v2',runId='six-sphere-'+kind,model=model,paths=paths,
               interval=dict(start='0',end=str(duration)),
               numerics=dict(errorBoundChecking='none',initialStep=str(step),maximumStep=str(step),
                             rootTolerance='1e-11',maxStepAttempts=max(10000,math.ceil(duration/step)+4)),resources=dict(memoryBytes=2147483648))
    start = time.monotonic()
    p = subprocess.run([BINARY,'eom-v2'],input=json.dumps(dict(operation='evolve',request=req)),capture_output=True,text=True)
    out = json.loads(p.stdout)
    if save:
        with gzip.open(DATA/(save+'.json.gz'),'wt') as f:
            json.dump(dict(request=req,result=out),f,separators=(',',':'))
    if 'publishedExtensions' not in out:
        raise ValueError(str(out)[:1000])
    count = out['acceptedStepCount']
    a = np.empty((0,len(paths),3))
    states = np.empty((0,len(paths),3))
    velocities = states.copy()
    if count:
        cs = np.array([[r['coefficients'] for r in path['segments']] for path in out['publishedExtensions']],float).transpose(1,0,2,3)
        ss = out['publishedExtensions'][0]['segments']
        dt = np.array([float(s['end'])-float(s['start']) for s in ss])[:,None,None]
        states = np.concatenate([cs[:1,:,:,0],cs[:,:,:,0]+dt*(cs[:,:,:,1]+dt*(cs[:,:,:,2]+dt*cs[:,:,:,3]))])
        velocities = np.concatenate([cs[:1,:,:,1],cs[:,:,:,1]+dt*(2*cs[:,:,:,2]+3*dt*cs[:,:,:,3])])
        a = 2*cs[:,:,:,2]
    if save and count:
        np.savez_compressed(DATA/(save+'.npz'),x=states,v=velocities,a=a)
    return out,states,velocities,a,time.monotonic()-start


def controls():
    rows = []
    for kind,r,speed,mode in [('one',1.,.2,False),('one',1.,.2,True),('antipodes',1.,0.,False),('antipodes',1.,0.,True)]:
        out,x,v,a,clock=run(kind,r,speed,1,mode,.02,.01,save='control-'+kind+'-'+str(mode))
        assert out['status']=='completed' and out['evidence']['numericalAcceptance']=='display-only',out.get('halt')
        expected = -2/5**1.5 if kind=='antipodes' else 0
        if mode:
            diag = out['surfaceDiagnostics'][0]
            assert abs(float(diag['netInteraction'][0][0])-expected)<1e-9
            assert abs(float(diag['support'][0][0])+expected+speed**2/r)<1e-9
            assert np.max(abs(np.linalg.norm(x,axis=-1)-r))<1e-12
        else:
            assert abs(a[0,0,0]-expected)<1e-9
            if kind=='one':
                assert np.max(abs(x[-1,0]-[1,.004,0]))<1e-12
        rows.append([kind,mode,clock,expected])
    (DATA/'eom-controls.json').write_text(json.dumps(rows,indent=2))
    print('Passed independent single-particle tangent line, constrained geodesic support, and static antipodal pair field/support controls.',rows,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--controls',action='store_true')
    p.add_argument('--case',nargs=8,metavar=('KIND','R','SPEED','SEED','SURFACE','T','H','VELOCITY'))
    p.add_argument('--save')
    args=p.parse_args()
    if args.controls:
        controls()
    elif args.case:
        k,r,s,z,m,t,h,v=args.case
        out,x,vv,a,clock=run(k,float(r),float(s),int(z),bool(int(m)),float(t),float(h),v,save=args.save)
        print(out['status'],out.get('halt'),out['acceptedStepCount'],clock,
              np.max(abs(np.linalg.norm(x[-1],axis=1)-float(r))) if len(x) else None)
