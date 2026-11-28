"""Check the production point solver against true-path interval enclosures and exact ballistic motion."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path
import runpy
import subprocess
from flint import arb, ctx, fmpq
import numpy as np

ROOT=Path(__file__).resolve().parents[2]
shared=runpy.run_path(str(ROOT/'scripts/braid-program/smooth-collection-eom.py'))
ctx.prec=180

def evolve(binary,req):
    proc=subprocess.run([binary,'eom-v2'],input=json.dumps(dict(operation='evolve',request=req)),capture_output=True,text=True,check=True)
    return json.loads(proc.stdout)

def joining(binary):
    r=shared['make_request']([[.125,0,0]],[[.5,0,0]],[1],2**53,1,.25,1e-11)
    r['paths'][0]['history']['segments'][0]['coefficients'][0][0]='-4503599627370495.875'
    result=evolve(binary,r)
    if result.get('status')!='completed':return dict(status=result.get('status'),detail=result.get('error'))
    rows=result['publishedExtensions'][0]['segments']
    for seg in rows:
        xx,v,a,b=map(F,seg['coefficients'][0])
        assert xx==F(1,8)+F(seg['start'])/2 and v==F(1,2) and a==b==0
    return dict(status='completed',verified_segments=len(rows),exact_final_x='.625')

def check_bounds(binary,reference,step):
    doc=json.loads(reference.read_text())
    p=np.array(doc['positions']);v=np.array(doc['velocities'])
    req=shared['make_request'](p,v,[1,-1],32,doc['end'],step,1e-11)
    result=evolve(binary,req)
    assert result.get('status')=='completed'
    segments={row['pathId']:{F(s['end']):s for s in row['segments']} for row in result['publishedExtensions']}
    bounds=[]
    for r in doc['bounds']:
        t=F(r['t']);upper=arb(0);lower=arb(0)
        for i,row in enumerate(r['x']):
            s=segments[str(i)][t];h=t-F(s['start'])
            for token,co in zip(row,s['coefficients']):
                val=sum(F(c)*h**k for k,c in enumerate(co))
                diff=abs(arb(token)-arb(fmpq(val.numerator,val.denominator)))
                upper=max(upper,diff.upper());lower=max(lower,diff.lower())
        bounds.append(dict(t=r['t'],max_coordinate_error_lower=max(0,np.nextafter(float(lower),-np.inf)),
                           max_coordinate_error_upper=np.nextafter(float(upper),np.inf)))
    return dict(reference=reference.name,step=step,model=result['modelDigest'],bounds=bounds)

def clouds(binary,folder):
    rows=[]
    for p in sorted(folder.glob('run-96_cloud_4_0.45_6_0.65_*.json')):
        old=json.loads(p.read_text());s=old['spec']
        x,v,q=shared['prepare'](s);depth=np.ceil(max(16,4*np.ptp(x,axis=0).sum()+4*s['end']))
        result=evolve(binary,shared['make_request'](x,v,q,int(depth),s['end'],s['step'],1e-10))
        assert result.get('status') in ('completed','halted'),str(result)[:160]
        t,pos,vel=shared['read_states'](result,x,v)
        np.savez_compressed(str(folder/('replay-'+p.stem))+'.npz',t=t,x=pos,v=vel)
        rows.append(dict(spec=s,prior_status=old['status'],new_status=result['status'],reached=float(t[-1]),
                         halt_code=result.get('halt',{}).get('code'),model=result['modelDigest']))
    return rows

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--binary',type=Path,required=True);p.add_argument('--reference',type=Path,nargs='+')
    p.add_argument('--collections',type=Path);p.add_argument('--out',type=Path)
    a=p.parse_args();case=joining(a.binary)
    if a.controls:
        assert case['status']=='completed' and case['verified_segments']==4
        print('Exact input polynomial near a canceled 2^52 term and all four ballistic joins passed.')
    else:
        r=dict(ballistic=case,skew=[check_bounds(a.binary,f,h) for f in a.reference for h in [1/16,1/32,1/64,1/128,1/256]],
               recovered_surveys=clouds(a.binary,a.collections))
        a.out.write_text(json.dumps(r,indent=2)+'\n')
        print(json.dumps(r['recovered_surveys']))
