"""Conditional single-ray energy and transverse estimates up to the next wake birth."""
import argparse
import json
from pathlib import Path
import runpy
from flint import arb as A,ctx

base=runpy.run_path(str(Path(__file__).with_name('smooth-skew-gap-outgoing.py')))
fold,pre=base['fold'],base['pre'];I=fold.interval;bounds=fold.bounds
ZERO,ONE=A(0),A(1);dot=pre.dot;sq=fold.sq;norm=fold.norm


def g(d):return 1/(1+sq(d)).sqrt()


def orth(a,e):return pre.minus(a,pre.scale(e,dot(e,a)))


def enclose(U,d0,s0,t0,E0,z0,apar,aper,stop=12):
    delta=(sq(apar-U)+sq(aper)).sqrt().upper();Jmax=(1+(sq(apar)+sq(aper)).sqrt()).upper()
    D=d0.lower();E=E0.upper();z=z0.upper();s=s0.upper();t=t0.upper();hi=ONE/128
    max_angle=ZERO;max_speed=ZERO;initial_constraint=sq(U-1)/2;min_sig=None
    time_lower=t0.lower();last_absent_time=t0.lower();absence_so_far=True
    while D<stop:
        span=D+ZERO.union(hi);rhog=(g(span)**3/(1+U)).sqrt()
        rmin=(span*rhog).lower();kroot=rhog.upper();f=(span*g(span)**3).upper()
        # One-step bootstrap caps the otherwise implicit Z derivative.
        trial=(z+A('.002')).upper();m=(trial/rmin).upper()
        if not m<ONE:raise ValueError(('lost longitudinal hemisphere',bounds(D),bounds(z),bounds(m)))
        C=(1-sq(m)).sqrt().lower()
        # Kinetic energy bounds the possible longitudinal velocity in each
        # age slab. A preliminary work allowance covers the full step.
        sig=(C*(apar.lower()-1)-m*(trial+aper)).lower()
        if not sig>0:raise ValueError(('lost monotone age',bounds(D),bounds(sig),bounds(m)))
        drift=(hi*f*delta/sig).upper()
        Emin=E0.lower()-(E-E0.upper())-drift
        wmin=2*(Emin+g(span).lower())-sq(trial)
        gapmin=U-1 if wmin<=0 else max(U-1,wmin.sqrt().lower())
        gapmax=(2*(E+drift+g(span).upper())).sqrt().upper()
        sig=(C*(apar.lower()-U+gapmin)-m*(trial+aper)).lower()
        sigmax=(apar.upper()-U+gapmax+m*(trial+aper)).upper()
        Jmin=(1+C*apar.lower()-m*aper).lower()
        eps=abs((1+U)/Jmin.union(Jmax)-1).upper()
        highZ=(eps*kroot*Jmax*trial/2+2*kroot*aper)/sig
        nextz=(z+hi*highZ).upper();assert nextz<trial
        E=(E+hi*f*delta/sig).upper();s=(s+hi*2/sig).upper();t=(t+hi*Jmax/sig).upper()
        if D>d0.upper():time_lower=(time_lower+hi*Jmin/sigmax).lower()
        if absence_so_far and gapmin>U-(1-sq(trial)).sqrt():last_absent_time=time_lower
        else:absence_so_far=False
        z=nextz;D+=hi;max_angle=max(max_angle,m);max_speed=max(max_speed,trial)
        min_sig=sig if min_sig is None else min(sig,min_sig)
        if D>d0.upper() and E+g(D)<initial_constraint:
            assert (1-sq(max_angle)).sqrt()*(1-sq(max_speed)).sqrt()-max_angle*max_speed>0
            cc=(1-sq(max_angle)).sqrt();long_v=(1-sq(max_speed)).sqrt()
            Emin=E0.lower()-(E-E0.upper());gmax=(1+sq(U)-2*U*long_v)/2-Emin
            dlo=(1/sq(gmax)-1).sqrt().lower()
            # f decreases over the relevant age range, so use endpoints.
            assert dlo>ONE
            amin=(D*g(D)**3)*(cc*long_v-max_angle*max_speed)/Jmax
            amax=(dlo*g(dlo)**3)/(1+cc*apar.lower()-max_angle*aper)
            a=amin.lower().union(amax.upper());H=(a+(sq(a)+4).sqrt())/2
            return dict(age_lower=bounds(dlo)[0],age_upper=bounds(D)[1],emission_upper=bounds(s)[1],
                        reception_lower=bounds(last_absent_time)[0],reception_upper=bounds(t)[1],
                        gap=bounds((dlo*(apar.lower()+cc)).lower().union((D*(1+(sq(apar)+sq(aper)).sqrt())).upper())),
                        incoming_speed_derivative=bounds(a),outgoing_parallel_acceleration=bounds(H+1/a),
                        transverse_velocity_upper=bounds(max_speed)[1],transverse_direction_upper=bounds(max_angle)[1],
                        minimum_age_denominator=bounds(min_sig)[0],initial_work_energy=bounds(E0),last_energy_upper=bounds(E)[1])
    raise ValueError(('energy does not reach a mandatory wake by tested age',bounds(D),bounds(E),bounds(z)))


def controls():
    U=A('1.5');d=A('1.4');E=A('.5')-g(d)
    expected=(1/sq(sq(U-1)/2-E)-1).sqrt()
    rec=enclose(U,d,A(3),A('4.4'),E,ZERO,U,ZERO,12)
    assert rec['age_upper']>=float(expected.upper()) and rec['age_upper']<float(expected.upper())+.008
    print('Axial single-ray crossing agrees with the independently conserved coasting energy.')


def run(args):
    chart=base['build_chart'](json.loads(args.atlas.read_text()));record=json.loads(args.entry.read_text())
    T=I(record['common_end_time']);x=list(map(I,record['common_end_position']));v=list(map(I,record['common_end_velocity']))
    s=I(record['short_emission']);Ulab=list(map(A,('1.452','.101','.0158')));U=norm(Ulab);e=pre.scale(Ulab,1/U)
    for _ in range(4):
        xm,va,_=chart.source(s);r=pre.minus(x,base['unshift'](xm));n=pre.scale(r,1/norm(r));J=1-dot(n,va)
        mid=s.mid();r0=pre.minus(x,base['unshift'](chart.source(mid)[0]));s=s.intersection(mid+(T-mid-norm(r0))/J)
    xm,_,_=chart.source(s);r=pre.minus(x,base['unshift'](xm));d=(T-s).intersection(norm(r));assert dot(r,e)<0 and dot(v,e)>0
    # Cross products supply tight enclosures of transverse magnitudes,
    # including the independent component uncertainties in the release box.
    k=(g(d)**3)/(1+U);perpr=norm(pre.cross(e,r));perpv=norm(pre.cross(e,v));z=(sq(perpv)+k*sq(perpr)).sqrt()
    E=fold.norm2(pre.minus(v,Ulab))/2-g(d)
    apar=None;aper=ZERO
    for cell in chart.atlas:
        if cell.s.upper()<s.lower():continue
        V=cell.v;component=dot(e,V);other=norm(pre.cross(e,V))
        apar=component if apar is None else apar.union(component);aper=max(aper,other.upper())
    print('bounds U, incoming E,Z,d, source parallel, perpendicular',*(bounds(q) for q in (U,E,z,d,apar,aper)),flush=True)
    result=enclose(U,d,s,T,E,z,apar,aper)
    assert result['reception_upper']<chart.atlas[-1].s.lower()
    result.update(reference_velocity=[bounds(a) for a in Ulab],initial_age=bounds(d),initial_transverse_energy_sqrt=bounds(z),
                  source_parallel=bounds(apar),source_transverse_upper=bounds(aper)[1])
    print(json.dumps(result,indent=2));args.out.write_text(json.dumps(result,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true');p.add_argument('--entry',type=Path)
    p.add_argument('--atlas',type=Path);p.add_argument('--out',type=Path);a=p.parse_args();ctx.prec=192
    if a.controls:controls()
    else:run(a)
