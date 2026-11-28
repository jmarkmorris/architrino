"""Fixed-time spatial normal modes and long-time ellipse growth for a small free pair."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_trapezoid,solve_ivp
from scipy.special import roots_legendre


def parallel(q, axis):
    return np.dot(q,axis)*axis


def modes(t,Q,P,W):
    c=1-np.dot(W,W)
    axis=W/max(np.linalg.norm(W),1e-300)
    wp=np.sqrt(2*(2-c))/c;wt=np.sqrt(2/c)
    qs,ps=parallel(Q,axis),parallel(P,axis)
    X=np.outer(np.cos(wp*t),qs)+np.outer(np.sin(wp*t)/wp,ps)
    V=np.outer(-wp*np.sin(wp*t),qs)+np.outer(np.cos(wp*t),ps)
    X+=np.outer(np.cos(wt*t),Q-qs)+np.outer(np.sin(wt*t)/wt,P-ps)
    V+=np.outer(-wt*np.sin(wt*t),Q-qs)+np.outer(np.cos(wt*t),P-ps)
    dot=np.einsum('ij,j->i',X,W)
    size=np.sqrt(dot*dot+c*np.einsum('ij,ij->i',X,X))
    drift=-X*(dot/(c*np.maximum(size,1e-300)))[:,None]-np.outer((dot*dot+size*size)/(c*c*np.maximum(size,1e-300)),W)
    return X,V,drift


nodes,weights=roots_legendre(48)
c2=np.cos((nodes+1)*np.pi/4)**2
s2=1-c2
weights=weights/2


def secular(t,a,b):
    def rhs(_,axes):
        A,B=axes
        R=np.sqrt(A*A*c2+B*B*s2)
        return A*np.dot(weights,R*c2),B*np.dot(weights,R*s2)
    return solve_ivp(rhs,(0,t),[a,b],rtol=3e-13,atol=3e-14,method='DOP853').y[:,-1]


def axes(q,p):
    q,p=np.asarray(q),np.asarray(p)
    gram=np.array([[q@q,q@p/np.sqrt(2)],[q@p/np.sqrt(2),p@p/2]])
    return np.sqrt(np.maximum(0,np.linalg.eigvalsh(gram)[::-1]))


def controls():
    t=np.array([0.,np.pi/(2*np.sqrt(2))]);W=np.zeros(3);q=np.array([1.,0,0]);p=np.array([0.,np.sqrt(2),0])
    X,V,d=modes(t,q,p,W)
    assert np.max(abs(X-[[1,0,0],[0,1,0]]))<4e-15 and np.max(abs(d))==0
    assert np.max(abs(axes([1.,0,0],p)-1))<2e-15
    assert np.max(abs(secular(.5,1,1)-[4/3,4/3]))<2e-12
    assert abs(secular(.5,1,0)[0]-1/(1-2/(3*np.pi)))<2e-12
    print('Known harmonic quarter-turn, isotropic ellipse axes, circular growth and radial growth passed')


def read(path):
    raw=np.genfromtxt(path,delimiter=',',names=True)
    def vec(i,p=''):
        return np.column_stack([raw[p+c+str(i)] for c in 'xyz'])
    return raw['t'],np.stack([vec(0),vec(1)],axis=1),np.stack([vec(0,'v'),vec(1,'v')],axis=1)


def check_core(case,folder):
    e=case['D'];W=(np.array(case['v0'])+case['v1'])/2;P=(np.array(case['v1'])-case['v0'])/e
    t,x,v=read(folder/(case['id']+'.csv'));T=np.linspace(0,max(t),max(4097,2*len(t)+1))
    _,_,F=modes(T,np.array([1,0,0]),P,W)
    dV=cumulative_trapezoid(F,T,axis=0,initial=0)
    dV=np.column_stack([np.interp(t,T,dV[:,i]) for i in range(3)])
    Q,DQ,_=modes(t,np.array([1,0,0]),P,W)
    dq=(x[:,1]-x[:,0])/e;dp=(v[:,1]-v[:,0])/e
    actual=(v.mean(axis=1)-W)/e
    return dict(epsilon=e,source=folder.name,Q_err=float(np.max(np.linalg.norm(dq-Q,axis=1))),
                P_err=float(np.max(np.linalg.norm(dp-DQ,axis=1))),center_velocity_err=float(np.max(np.linalg.norm(actual-dV,axis=1))),
                final_drift_dot=float(np.dot(actual[-1],W)),predicted_drift_dot=float(np.dot(dV[-1],W)))


def check_secular(case,folder):
    t,x,v=read(folder/(case['id']+'.csv'))
    e=case['D'];ratio=np.linalg.norm(np.array(case['v1'])-case['v0'])/(np.sqrt(2)*e)
    final=axes((x[-1,1]-x[-1,0])/e,(v[-1,1]-v[-1,0])/e)
    expected=secular(e*t[-1],1,ratio)
    return dict(epsilon=e,initial_ratio=ratio,sigma=e*t[-1],axes=final.tolist(),expected=expected.tolist(),
                error=float(max(abs(final-expected))))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--secular',action='store_true')
    p.add_argument('--cases',type=Path);p.add_argument('--folder',type=Path);p.add_argument('--out',type=Path)
    a=p.parse_args()
    if a.controls:controls()
    else:
        evaluate=check_secular if a.secular else check_core
        with a.out.open('x') as f:
            for case in map(json.loads,a.cases.read_text().splitlines()):
                print(json.dumps(evaluate(case,a.folder)),file=f)
