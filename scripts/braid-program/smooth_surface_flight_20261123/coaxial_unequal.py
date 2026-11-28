"""Real-axis numerical witnesses and caustic checks for the unequal-rate exclusion."""
import argparse
import json

import numpy as np
from scipy.optimize import brentq

from search import OUT


def phase_width(radius,source,height):
    diameter=np.hypot(height,radius+source)
    near=np.hypot(height,radius-source)
    return .5*(diameter-near)


def simple_rows(radius,source,height,omega,phases):
    phases=np.asarray(phases)
    if abs(omega)*phase_width(radius,source,height)>=1.:
        raise ValueError('Full relative cycle includes a transmitter caustic.')
    bound=np.hypot(height,radius+source)
    shape=phases.shape
    tau=np.empty(phases.size)
    for j,phase in enumerate(phases.ravel()):
        def gap(t):
            theta=phase-omega*t
            d=np.hypot(np.hypot(height,radius-source),2*np.sqrt(radius*source)*np.sin(theta/2))
            return t-d
        tau[j]=brentq(gap,0.,bound+1e-12,xtol=1e-15)
    tau=tau.reshape(shape)
    theta=phases-omega*tau
    D=1+omega*radius*source*np.sin(theta)/tau
    pot=(1+tau*tau)**-.5
    tangent=-source*np.sin(theta)*pot**3/D
    return tau,D,pot,tangent


def controls():
    # A stationary source at right angles has an explicit root and vector.
    R,a,h=1.4,.8,.6
    d=np.sqrt(h*h+R*R+a*a)
    for omega in [0.,.37]:
        t,D,pot,ut=simple_rows(R,a,h,omega,[np.pi/2+omega*d])
        exact=-a/((1+d*d)**1.5*(1+omega*R*a/d))
        assert abs(t[0]-d)<1e-13 and abs(ut[0]-exact)<1e-13
    # In a common plane the maximum |d'(theta)| equals the smaller radius.
    assert abs(phase_width(3.,2.,0.)-2.)<1e-15
    try:
        simple_rows(3.,2.,0.,.5,[0.])
    except ValueError:
        pass
    else:
        raise ValueError('Tangency guard missed the known threshold.')
    print(json.dumps(dict(controls='pass',explicit_right_angle_delay=d,
                          axial_separation=h,coplanar_caustic_rate=.5)),flush=True)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('mode',choices=['controls','survey'])
    args=p.parse_args();controls()
    if args.mode=='controls':return
    R,a,h=1.15,.83,.47
    wave=2*np.pi*np.arange(1024)/1024
    results=[]
    for omega in [0.,.27,.89,1.15]:
        for m,pattern in [(2,'alternating'),(3,'positive'),(6,'alternating'),(9,'mixed')]:
            signs=(-1.)**np.arange(m) if pattern=='alternating' else np.ones(m)
            if pattern=='mixed': signs[[0,3,4,7]]=-1
            offsets=2*np.pi*np.arange(m)/m
            _,D,pot,tang=simple_rows(R,a,h,omega,wave[:,None]+offsets)
            field=np.sum(tang*signs,axis=1)
            U=np.sum(pot*signs,axis=1)
            k=np.fft.fftfreq(len(wave),1/len(wave))
            derivative=np.fft.ifft(1j*k*np.fft.fft(U)).real/R
            results.append(dict(m=m,pattern=pattern,omega=omega,source_speed=omega*a,
                                caustic_margin=1-abs(omega)*phase_width(R,a,h),
                                Dmin=float(D.min()),tangential_mean=float(np.mean(field)),
                                tangential_spread=float(np.ptp(field)),
                                potential_identity_error=float(np.max(abs(field-derivative)))))
    (OUT/'coaxial-unequal-witnesses.json').write_text(json.dumps(results,indent=2)+'\n')
    print(json.dumps(dict(cases=len(results),max_derivative_error=max(r['potential_identity_error'] for r in results),
                          minimum_tangent_spread=min(r['tangential_spread'] for r in results))),flush=True)


if __name__=='__main__':
    main()
