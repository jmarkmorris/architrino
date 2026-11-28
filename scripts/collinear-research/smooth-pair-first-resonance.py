"""Small-amplitude 1:1 transverse instability of the freely translating pair."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import importlib.util
import json
from pathlib import Path
from flint import arb as R, arb_series as S, ctx

ctx.prec=100
ctx.cap=7


def ratio(u):
    t=((u+1)/(u-1))**(R(2)/3)
    return 2*u*(t*t+t+1)/(3*(t*t-1))


def coefficients(w2,k0,a,b,k1,k2):
    w=w2.sqrt()
    h0=-a/(2*w2);h2=a/(6*w2)
    nu=3*b/(8*w)-5*a*a/(12*w**3)
    q=k1/w2
    base=(k1*h0+k2/4)/w2-2*nu*k0/w**3
    harmonic=(k1*h2+k2/4)/w2
    even=5*q*q/12-harmonic/2
    odd=-q*q/12+harmonic/2
    return base,even,odd


def controls():
    # Mathieu potential y''+(a+e*q*cos(phi))y=0 has second periodic
    # characteristic values 1+5*q^2*e^2/12 and 1-q^2*e^2/12.
    base,even,odd=coefficients(R(1),R(1),R(0),R(0),R(2),R(0))
    assert base.is_zero() and even.contains(R(5)/3) and odd.contains(-R(1)/3)
    # No first Fourier harmonic, only b*cos(2phi): opposite half-amplitude shifts.
    base,even,odd=coefficients(R(1),R(1),R(0),R(0),R(0),R(4))
    assert base.contains(1) and even.contains(-R(1)/2) and odd.contains(R(1)/2)
    print('Pure first harmonic and pure second harmonic periodic splitting controls passed.')


def constants():
    lo=R('1.17');hi=R('1.19')
    for _ in range(65):
        mid=(lo+hi)/2
        if ratio(mid)<1:lo=mid
        elif ratio(mid)>1:hi=mid
        else:raise ArithmeticError('inconclusive frequency comparison')
    u=lo.union(hi)
    p=u-1;m=u+1
    d0=((p*m)**(R(2)/3)*(p**(R(2)/3)+m**(R(2)/3))).sqrt()
    d=S([d0,1])
    V=p/(p*p+d*d).sqrt()-m/(m*m+d*d).sqrt()
    k=p*p/(p*p+d*d)**R('1.5')+m*m/(m*m+d*d)**R('1.5')
    w2=2*V[2]
    base,even,odd=coefficients(w2,k[0],3*V[3],4*V[4],k[1],2*k[2])
    rp=ratio(S([u,1]))[1]
    assert rp>0
    bounds=sorted(((even-base)/rp,(odd-base)/rp),key=float)
    assert bounds[0]<bounds[1]
    return dict(speed=u,gap=d0,axial_frequency=w2.sqrt(),frequency_derivative=rp,
                offset=base,even=even,odd=odd,lower_speed_coefficient=bounds[0],
                upper_speed_coefficient=bounds[1],middle=(bounds[0]+bounds[1])/2,
                peak_exponent=w2.sqrt()*abs(even-odd)/4)


def validate(job):
    control,u,fraction,steps=job
    path=Path(__file__).with_name('smooth-pair-return-twist.py')
    spec=importlib.util.spec_from_file_location('physical_time_return',path)
    instrument=importlib.util.module_from_spec(spec);spec.loader.exec_module(instrument)
    trial=None if control else instrument.period_guess(float(u),float(fraction))
    columns=[instrument.shot((control,steps,18,*initial,u,fraction,trial)) for initial in ((1,0),(0,1))]
    tr=R(columns[0][0])+R(columns[1][1])
    period=R(columns[0][4])
    if control:
        assert tr.contains(2*(2*R.pi()*R('.7')).cos())
        print('Independent physical-time oscillator trace passed.')
    scaled=None
    if tr>2:scaled=str((tr/2).acosh()/period)
    return dict(speed=u,fraction=fraction,period=str(period),trace=str(tr),growth=scaled)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--out',type=Path)
    p.add_argument('--return-control',action='store_true');p.add_argument('--validate',action='store_true')
    args=p.parse_args()
    if args.controls:controls()
    elif args.return_control:validate((True,'2','.1',256))
    elif args.validate:
        c=constants()
        jobs=[]
        for e in (.08,.04,.02,.01):
            for detune in (float(c['middle']),-.1,-.012):
                u=float(c['speed'])+detune*e**2
                frac=(float(c['axial_frequency'])*e/(u-1))**2
                jobs.append((False,str(u),str(frac),512))
        with ProcessPoolExecutor(9) as pool,args.out.open('x') as out:
            for v in pool.map(validate,jobs):
                print(json.dumps(v),file=out,flush=True)
    else:
        vals={k:str(v) for k,v in constants().items()}
        print(vals)
        if args.out:
            with args.out.open('x') as f:json.dump(vals,f,indent=2)
