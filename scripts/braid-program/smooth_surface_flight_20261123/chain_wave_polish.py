"""Refine the verified waveform and the reported Floquet modes in double precision."""
from pathlib import Path
import argparse
import json
import numpy as np
from chain_breather import refine,controls as field_controls
from chain_wave_floquet import selected,Floquet,weights,polish,controls as mode_controls
from chain_wave_free import shape
from search import OUT


def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['controls','wave','modes']);p.add_argument('--degree',type=int,default=72);args=p.parse_args()
    field_controls();mode_controls()
    if args.mode=='controls':return
    rec=selected();K=args.degree
    if args.mode=='wave':
        r=refine(rec,[K])['refinements'][0]
        (OUT/f'chain-wave-series-{K}.json').write_text(json.dumps(r)+'\n')
        print('H',K,'held-out relative RMS',r['relative_rms'],'peak',r['max_residual'],flush=True)
    else:
        c=shape(np.array(rec['c']));w=rec['w'];m=len(c)//2;Q=4*K+77
        table=weights(c,w,Q)
        rs=[json.loads(l) for l in (OUT/'chain-wave-floquet.jsonl').open()]
        with (OUT/f'chain-wave-mode-series-{K}.jsonl').open('w',buffering=1) as dest:
            for r in rs:
                for mode in r['modes']:
                    e=Floquet(table,w,m,K,r['direction'],r['parity'])
                    z,s,v=polish(e,complex(*mode['root']))
                    i=m+(r['parity']=='odd');axis=2 if r['direction']=='axial' else 0
                    y=v[i:,:,axis];g=y*(z+1j*w*e.F)**2;pivot=np.unravel_index(np.argmax(abs(g)),g.shape)
                    y/=g[pivot]
                    rec1=dict(direction=r['direction'],parity=r['parity'],K=K,w=w,rate=[z.real,z.imag],
                              pivot=[int(pivot[0]),int(e.F[pivot[1]])],real=y.real.tolist(),imag=y.imag.tolist())
                    dest.write(json.dumps(rec1)+'\n')
                    print(r['direction'],r['parity'],z,'Fourier edge',max(abs(y[:,[0,-1]]).flat),flush=True)


if __name__=='__main__':main()
