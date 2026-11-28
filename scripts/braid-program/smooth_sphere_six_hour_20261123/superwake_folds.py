"""Enclose two-time fold events on the represented cubic histories of a randomly prepared release."""
import argparse
import gzip
import json
import numpy as np
from scipy.optimize import root
from flint import arb as A,ctx
from prepare import DATA
ctx.prec=128


def eval_piece(piece,t):
    start,coeff=piece
    u=t-start
    x=[a+u*(b+u*(c+u*d))for a,b,c,d in coeff]
    v=[b+u*(2*c+u*3*d)for a,b,c,d in coeff]
    acc=[2*c+6*d*u for a,b,c,d in coeff]
    return x,v,acc


def inner(a,b):return sum(x*y for x,y in zip(a,b))


def evaluate(rec,src,t,s):
    x,v,_=eval_piece(rec,t);y,w,aw=eval_piece(src,s)
    r=[a-b for a,b in zip(x,y)];d=t-s
    F=inner(r,r)-d*d;G=inner(r,w)-d
    return [F,G],[[2*(inner(r,v)-d),-2*G],[inner(v,w)-1,1-inner(w,w)+inner(r,aw)]]


def enclose(receiver,source,t,s,radius):
    T=A(t);S=A(s);box=[T+A(0,radius),S+A(0,radius)]
    z=[T,S];f,j=evaluate(receiver,source,T,S);_,J=evaluate(receiver,source,*box)
    det=j[0][0]*j[1][1]-j[1][0]*j[0][1]
    inv=[[j[1][1]/det,-j[0][1]/det],[-j[1][0]/det,j[0][0]/det]]
    out=[]
    for i in range(2):
        value=z[i]-inner(inv[i],f)
        for k in range(2):
            ik=(1 if i==k else 0)-sum(inv[i][h]*J[h][k]for h in range(2))
            value+=ik*(box[k]-z[k])
        assert value.lower()>box[i].lower() and value.upper()<box[i].upper()
        out.append([float(value.lower()),float(value.upper())])
    assert not J[0][0].contains(0) and not J[1][1].contains(0)
    return dict(ts=out,transverse_Ft=[float(J[0][0].lower()),float(J[0][0].upper())],
                fold_Gs=[float(J[1][1].lower()),float(J[1][1].upper())])


def controls():
    # A stationary receiver and affine speed-two source: for receiver (0,sqrt(3),0),
    # the earliest causal arrival at that receiver is t=1.5, from source time s=-.5.
    z=[A(0)]*4
    source=(A(0),[[A(0),A(2),A(0),A(0)],z,z])
    receiver=(A(0),[z,[A(3).sqrt(),A(0),A(0),A(0)],z])
    ans=enclose(receiver,source,1.5,-.5,1e-6)
    assert ans['ts'][0][0]<=1.5<=ans['ts'][0][1] and ans['ts'][1][0]<=-.5<=ans['ts'][1][1]
    print('Known affine cone tangency, nonsingular double-time Jacobian, and closed times passed.')


def solve(file):
    with gzip.open(file,'rt')as f:data=json.load(f)
    folder=file.parent
    free=json.loads(file.with_name(file.name.replace('-paths.json.gz','.json')).read_text())
    end=free['exit1'];out=[]
    curves=[p['history']['segments']+e['segments'] for p,e in zip(data['preparation'],data['extensions'])]
    ends=[np.array([float(v['end'])for v in c]) for c in curves]
    as_float=[[(float(v['start']),np.array(v['coefficients'],float).tolist())for v in c]for c in curves]
    def piece(i,s):
        k=int(np.clip(np.searchsorted(ends[i],s),0,len(ends[i])-1));return k,as_float[i][k]
    for i,j in [(0,3),(3,0)]:
        def fun(q,jac=False):
            t,s=q
            return evaluate(piece(i,t)[1],piece(j,s)[1],t,s)[int(jac)]
        found=[]
        for t in np.linspace(0,end,4):
            for s in np.linspace(-4.1,-.02,32):
                guess=root(fun,[t,s],jac=lambda q:fun(q,True),tol=1e-11)
                t1,s1=guess.x
                if not guess.success or t1<0 or t1>end or s1>=0 or any(abs(t1-a)<1e-7 for a,b in found):continue
                found.append((t1,s1))
                rec,src=(curves[h][piece(h,q)[0]]for h,q in zip([i,j],[t1,s1]))
                rad=min(1e-7,.25*min(t1-float(rec['start']),float(rec['end'])-t1,
                                     s1-float(src['start']),float(src['end'])-s1))
                assert rad>0
                as_arb=lambda v:(A(v['start']),[[A(a)for a in c]for c in v['coefficients']])
                checked=enclose(as_arb(rec),as_arb(src),t1,s1,rad)
                checked.update(receiver=i,source=j);out.append(checked)
    assert len(out)>=2
    dest=file.with_name(file.name.replace('-paths.json.gz','-folds.json'))
    dest.write_text(json.dumps(dict(first_1percent_exit=end,events=out),indent=1))
    print(dest.name,[(a['receiver'],a['source'],a['ts'][0])for a in out],flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--control',action='store_true');args=p.parse_args()
    if args.control:controls()
    else:
        for f in sorted((DATA/'superwake').glob('R2-U2.6-s27402-m0-*-paths.json.gz')):solve(f)
