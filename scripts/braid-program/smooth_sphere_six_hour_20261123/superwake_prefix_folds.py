"""Two-time interval exclusion or validation of folds along the represented free trajectories until 1% exit."""
import argparse
import concurrent.futures
import gzip
import json
import numpy as np
from flint import arb as A,ctx
from prepare import DATA
from superwake_folds import controls as affine_controls,inner,eval_piece

ctx.prec=100


def overlaps(a,b):return a.overlaps(b)


def width(a):return float(a.rad())


class Piece:
    def __init__(self,p):
        self.t0=A(p['start']);self.t1=A(p['end']);self.range=self.t0.union(self.t1)
        self.coeff=(self.t0,[[A(s)for s in row]for row in p['coefficients']])
        self.full=self.bound(self.range)
    def at(self,t):return eval_piece(self.coeff,t)
    def bound(self,t):
        m=t.mid();h=t-m;x,v,a=self.at(m);c3=[row[3]for row in self.coeff[1]]
        return [[z+h*(w+h*(k/2+h*j))for z,w,k,j in zip(x,v,a,c3)],
                [w+h*(k+3*h*j)for w,k,j in zip(v,a,c3)],[k+6*h*j for k,j in zip(a,c3)]]


def evaluate(r,s,delta,jac=False):
    x,v,_=r;y,w,aw=s;ch=[a-b for a,b in zip(x,y)]
    G=inner(ch,w)-delta
    if jac:return [[2*(inner(ch,v)-delta),-2*G],[inner(v,w)-1,1-inner(w,w)+inner(ch,aw)]]
    return [sum(z*z for z in ch)-delta*delta,G]


def locate(rec,src,T,S,rb,sb,age_floor,depth=0):
    d=T-S
    if d.upper()<age_floor:return [],0
    f=evaluate(rb,sb,d)
    if not f[0].contains(0) or not f[1].contains(0):return [],0
    t=T.mid();s=S.mid()
    rv=rec.at(t);sv=src.at(s)
    F=evaluate(rv,sv,t-s);j=evaluate(rv,sv,t-s,True)
    J=evaluate(rb,sb,d,True)
    det=j[0][0]*j[1][1]-j[0][1]*j[1][0]
    if not det.contains(0):
        inv=[[j[1][1]/det,-j[0][1]/det],[-j[1][0]/det,j[0][0]/det]]
        cur=[T,S];m=[t,s];out=[]
        for i in range(2):
            z=m[i]-inner(inv[i],F)
            for k in range(2):
                gain=(1 if i==k else 0)-sum(inv[i][a]*J[a][k]for a in range(2))
                z+=gain*(cur[k]-m[k])
            if not overlaps(z,cur[i]):return [],0
            out.append(z)
        if all(out[i].lower()>cur[i].lower() and out[i].upper()<cur[i].upper()for i in range(2)):
            if (out[0]-out[1]).lower()>age_floor and rec.t0<out[0]<rec.t1 and src.t0<out[1]<src.t1 and not J[0][0].contains(0) and not J[1][1].contains(0):
                return [(float(out[0].lower()),float(out[0].upper()),float(out[1].lower()),float(out[1].upper()))],0
        narrowed=[a.intersection(b)for a,b in zip(out,cur)]
        if max(width(a)for a in narrowed)<.7*max(width(T),width(S)) and depth<45:
            a,b=narrowed
            return locate(rec,src,a,b,rec.bound(a),src.bound(b),age_floor,depth+1)
    if depth>=45:return [],1
    if width(T)>=width(S):
        halves=[T.lower().union(T.mid()),T.mid().union(T.upper())]
        results=[locate(rec,src,a,S,rec.bound(a),sb,age_floor,depth+1)for a in halves]
    else:
        halves=[S.lower().union(S.mid()),S.mid().union(S.upper())]
        results=[locate(rec,src,T,a,rb,src.bound(a),age_floor,depth+1)for a in halves]
    return results[0][0]+results[1][0],results[0][1]+results[1][1]


def centres(v):return np.array([float(z.mid())for z in v])


def one(file):
    dest=file.with_suffix('').with_suffix('.folds.json')
    if dest.exists():return
    with gzip.open(file,'rt')as f:data=json.load(f)
    n=len(data['preparation']);r=A(data['r']);edge=A('1e-7')*r
    curves=[[Piece(u)for u in pr['history']['segments']+ext['segments']]for pr,ext in zip(data['preparation'],data['extensions'])]
    offset=len(data['preparation'][0]['history']['segments']);events=[];ambig=0
    for i,path in enumerate(curves):
        # Project every intervening represented velocity on this launch tangent.
        # Include a bound on the sum of position jumps at the decimal Hermite joins.
        vel=np.array(data['extensions'][i]['segments'][0]['coefficients'],float)[:,1]
        e=[A(float(z))for z in vel/np.linalg.norm(vel)];norm=inner(e,e).sqrt()
        proj=[inner(seg.full[1],e)/norm for seg in path]
        joins=[abs(inner([a-b for a,b in zip(path[k].at(path[k].t1)[0],path[k+1].at(path[k+1].t0)[0])],e))/norm for k in range(len(path)-1)]
        for k,rec in enumerate(path[offset:],offset):
            for j,curve in enumerate(curves):
                cross_bound=A(0)
                for l in range(k,-1,-1):
                    src=curve[l]
                    if i==j:
                        if l==k:forward=proj[l].lower()
                        else:
                            forward=forward.min(proj[l].lower())
                            cross_bound+=joins[l]
                        if (forward-1)*edge>cross_bound:continue
                    hits,unc=locate(rec,src,rec.range,src.range,rec.full,src.full,edge)
                    ambig+=unc
                    events.extend(dict(receiver=i,source=j,t=[a,b],s=[c,d])for a,b,c,d in hits)
    result=dict(radius=data['r'],speed=data['w'],seed=data['seed'],end=data['exit1'],
                positive_age_floor=float(edge.upper()),unresolved_cells=ambig,folds=sorted(events,key=lambda ev:ev['t'][0]))
    dest.write_text(json.dumps(result,separators=(',',':')))
    print(file.name,len(events),ambig,flush=True)


def controls():
    affine_controls()
    z=['0']*4
    # Rational target (0,3,0), source speed 5/3 along x, gives unique fold
    # at t=2.4, s=-1.35; perform independent substitution through the certified equations.
    rr=Piece(dict(start='0',end='4',coefficients=[z,['3','0','0','0'],z]))
    ss=Piece(dict(start='-3',end='0',coefficients=[['-5.000000000000001','1.666666666666667','0','0'],z,z]))
    # Direct formula for y=3 at speed u: t=3 sqrt(u²-1)/u, s=-3/(u sqrt(u²-1)).
    ev,u=locate(rr,ss,rr.range,ss.range,rr.full,ss.full,A('1e-7'))
    assert u==0 and len(ev)==1 and ev[0][0]<2.4<ev[0][1] and ev[0][2]<-1.35<ev[0][3],ev
    far=Piece(dict(start='0',end='.1',coefficients=[z,['3','0','0','0'],z]))
    ev,u=locate(far,ss,far.range,ss.range,far.full,ss.full,A('1e-7'))
    assert not ev and u==0
    print('Whole-box inclusion of the unique affine fold and exclusion on an earlier slab passed.')


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--controls',action='store_true');parser.add_argument('--first',type=int,default=72)
    args=parser.parse_args()
    if args.controls:controls()
    else:
        files=sorted((DATA/'superwake'/'prefix').glob('*.json.gz'))[:args.first]
        with concurrent.futures.ProcessPoolExecutor(4)as pool:list(pool.map(one,files))
