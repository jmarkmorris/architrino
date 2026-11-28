"""Summarize matched high-speed sphere releases with represented past coverage and fold classifications."""
import json
from collections import Counter
import numpy as np
from prepare import DATA


def history_margin(t,x,v,r,depth):
    h=np.diff(t)[:,None,None]
    hull=np.stack([x[:-1],x[:-1]+h*v[:-1]/3,x[1:]-h*v[1:]/3,x[1:]])
    return float(np.min(t[:-1]+depth*r-r-np.linalg.norm(hull,axis=-1).max(axis=(0,2))))


def main():
    # A stationary receiver at radius one needs only two units of bounded spherical past.
    t=np.array([0.,1.]);x=np.array([[[1.,0,0]],[[1.,0,0]]]);v=0*x
    assert history_margin(t,x,v,1.,7.)==5.
    folder=DATA/'superwake';rows=[]
    folds={f.name.replace('.folds.json','.json'):json.loads(f.read_text())for f in (folder/'prefix').glob('*.folds.json')}
    for f in sorted(folder.glob('*-h0.0125-p0.1.json')):
        chosen=f
        repl=f.with_name(f.stem+'-D28.json')
        if repl.exists():chosen=repl
        d=json.loads(chosen.read_text())
        with np.load(chosen.with_suffix('.npz'))as z:
            margin=history_margin(z['t'],z['x'],z['v'],d['r'],d.get('depth_factor',7.))
        assert margin>0
        record=dict(seed=d['seed'],r=d['r'],w=d['w'],surface=d['surface'],status=d['status'],halt=d['halt'],
                    min_earlier_history_margin=margin,source=chosen.name,exit1=d['exit1'],
                    least_arc=d['min_arc_at_exit_or_stop'],launch_min_J=d['initial_min_J'],
                    net_at_launch_error=d['field_error'],total_launch_roots=d['initial_roots'])
        if not d['surface']:
            a=folds[f.name];assert a['unresolved_cells']==0
            record.update(preexit_folds=len(a['folds']),age_floor=a['positive_age_floor'])
        rows.append(record)
    assert len(rows)==144
    (folder/'survey-summary.json').write_text(json.dumps(rows,indent=1))
    print('72 matched histories, positive omitted-past margins throughout every accepted slab; minimum normalized margin',
          min(r['min_earlier_history_margin']/r['r']for r in rows))
    print('Cohort fold split',Counter((r['w'],bool(r['preexit_folds']))for r in rows if not r['surface']))
if __name__=='__main__':main()
