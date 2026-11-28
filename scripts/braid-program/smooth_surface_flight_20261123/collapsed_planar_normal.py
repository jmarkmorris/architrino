"""Exact normal spectra of the co-located neutral-pair regular polygons."""
import argparse,json
from pathlib import Path
import numpy as np
from flint import arb as R,acb as Z,ctx
from scipy.optimize import newton
from choreo import OUT,PI
from planar_normal import rows

def coeff(m,r,l):
    data=[]
    for j in range(1,m):
        d=2*r*(R.pi()*j/m).sin();h=1/(1+d*d)**R('1.5')
        data.append((d,2*h*(2*R.pi()*j*l/m).cos()))
    return data

def field(z,table,order):
    base=z*z+2 if order==0 else 2*z
    return base+sum(a*(-d if order else 1)*(-z*d).exp() for d,a in table)

def enclosure(z,table,h):
    c=Z(R(z.real),R(z.imag));B=1/field(c,table,1).mid()
    q=Z(R(0,h),R(0,h));K=-B*field(c,table,0)+(1-B*field(c+q,table,1))*q
    return c+K if abs(K.real)<h and abs(K.imag)<h else None

def approx(table):
    ds=np.array([float(d) for d,c in table]);cs=np.array([float(c) for d,c in table])
    f=lambda z:z*z+2+np.sum(cs*np.exp(-z*ds))
    fp=lambda z:2*z-np.sum(ds*cs*np.exp(-z*ds))
    return newton(f,1j*np.sqrt(2),fprime=fp,tol=2e-14)

def run(r):
    m=r['family'][0];rad=R(r['R']);best=None
    for l in range(m//2+1):
        T=coeff(m,rad,l);z=approx(T)
        if z.real<=0:continue
        cert=enclosure(z,T,R('1e-13'))
        if cert is None or not cert.real>0:continue
        if best is None or cert.real>best[1].real:best=(l,cert)
    if best is None:return None
    l,cert=best
    return dict(m=m,R=r['R'],character=l,real=str(cert.real),imag=str(cert.imag),rate=float(cert.real),frequency=float(cert.imag))

def main():
    p=argparse.ArgumentParser();p.add_argument('mode',choices=['control','scan']);a=p.parse_args();ctx.prec=144
    h=R('1e-12');u=enclosure(1j*np.sqrt(2),[],h);assert u.real.contains(0) and u.imag.contains(R(2).sqrt())
    T=coeff(4,R(3),1)
    # Opposite square vertices alone contribute in the horizontal-wave character l=1.
    z=Z('.3','.42');actual=field(z,T,0);expect=z*z+2-2*(-6*z).exp()/(R(37)**R('1.5'))
    assert (actual-expect).contains(0)
    print('Uncoupled exact root and square one-chord reduction passed.',flush=True)
    if a.mode=='scan':
        rr=rows();out=[dict(index=i,certificate=run(r)) for i,r in enumerate(rr)];(OUT/'planar-collapsed-normal-certificates.json').write_text(json.dumps(out,indent=2)+'\n')
        print('Certified',sum(z['certificate'] is not None for z in out),'of',len(out))
if __name__=='__main__':main()
