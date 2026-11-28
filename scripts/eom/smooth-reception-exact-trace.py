"""Represent sampled collinear paths by exactly C1 decimal Hermite data for EOM root inspection."""
import argparse
import csv
from fractions import Fraction as F
from pathlib import Path


def decimal(x):
    n,d=x.numerator,x.denominator
    a,b=0,0
    while d%2==0:a+=1;d//=2
    while d%5==0:b+=1;d//=5
    if d!=1:raise ValueError('segment length introduces nonterminating decimal')
    k=max(a,b)
    n*=2**(k-a)*5**(k-b)
    sign='-' if n<0 else ''
    s=str(abs(n)).zfill(k+1)
    return sign+(s[:-k]+'.'+s[-k:] if k else s)


def segments(knots,dimensions=1):
    T=knots[-1][0];origin=knots[-1][1][:dimensions]
    count=len(knots[0][1])//dimensions
    if count*dimensions!=len(knots[0][1]):raise ValueError('incomplete spatial coordinate')
    start=F(-2)
    from math import isqrt
    for i in range(count):
        for j in range(count):
            vs=knots[0][2][j*dimensions:(j+1)*dimensions]
            vv=sum(v*v for v in vs)
            vmax=F(isqrt(int(vv*10**24))+1,10**12)
            if vmax>=1 or vmax*vmax<vv:raise ValueError("subwake preparation required")
            delta=sum(abs(knots[-1][1][i*dimensions+k]-knots[0][1][j*dimensions+k]) for k in range(dimensions))
            # Earlier than this lower bound the maximum source displacement is
            # strictly smaller than the available age, by the triangle inequality.
            start=min(start,F((-(delta+abs(T)+2)/(1-vmax))//1-2))
    ancient=(start,tuple(x+v*start for x,v in zip(knots[0][1],knots[0][2])),knots[0][2])
    prev=ancient
    for t,x,v in knots:
        ta,xa,va=prev
        h=t-ta
        line=[ta-T,t-T]
        for i in range(count*dimensions):
            O=origin[i%dimensions]
            sec=(x[i]-xa[i])/h
            coeff=[xa[i]-O,va[i],(3*sec-2*va[i]-v[i])/h,(va[i]+v[i]-2*sec)/(h*h)]
            assert coeff[0]+h*(coeff[1]+h*(coeff[2]+h*coeff[3]))==x[i]-O
            assert coeff[1]+h*(2*coeff[2]+3*h*coeff[3])==v[i]
            line.extend(coeff)
        yield [decimal(e) for e in line]
        prev=(t,x,v)


def main():
    p=argparse.ArgumentParser();p.add_argument('--controls',action='store_true')
    p.add_argument('--trace',type=Path);p.add_argument('--at',type=F);p.add_argument('--stride',type=int,default=1)
    p.add_argument('--spatial-dyadic',action='store_true');p.add_argument('--out',type=Path);p.add_argument('--gap',type=F,default=F(6));p.add_argument('--speed',type=F,default=F('0.995'))
    p.add_argument('--rest-sites',nargs='+',type=F,help='Stationary collinear sites, on traces with x0,vx0,... columns.')
    a=p.parse_args()
    if a.controls:
        assert F(decimal(F(-17,80)))==F(-17,80)
        # These exact endpoints are the polynomial x=t^3, y=2+t^2.
        k=[(F(t),(F(t**3),F(2+t*t)),(F(3*t*t),F(2*t))) for t in (0,1,2)]
        rec=list(segments(k))
        assert list(map(F,rec[-1][2:6]))==[F(-7),F(3),F(3),F(1)]
        assert list(map(F,rec[-1][6:]))==[F(-5),F(2),F(1),F(0)]
        half=tuple(F(i,2) for i in range(4));vel=(F(0),)*4
        held=list(segments([(F(0),half,vel),(F(1),half,vel)]))[-1]
        assert list(map(F,held[14:18]))==[F(3,2),0,0,0]
        print('Finite decimals, exact shifted cubic/quadratic coefficients, C1 joins passed');return
    if a.spatial_dyadic:
        start_x=tuple(map(F,['0','0','0','5.3125','.4375','0']))
        start_v=tuple(map(F,['.98828125','0','0','.98046875','-.0546875','-.046875']))
    elif a.rest_sites:
        start_x=tuple(a.rest_sites);start_v=(F(0),)*len(start_x)
    else:start_x=(F(0),a.gap);start_v=(a.speed,a.speed)
    knots=[(F(0),start_x,start_v)]
    with a.trace.open() as src:
        for k,r in enumerate(csv.DictReader(src),1):
            t=F(r['t'])
            if k%a.stride and t!=a.at:continue
            if a.spatial_dyadic:
                x=tuple(F(r[c+m]) for m in '01' for c in 'xyz')
                v=tuple(F(r['v'+c+m]) for m in '01' for c in 'xyz')
            elif a.rest_sites:
                x=tuple(F(r[f'x{i}']) for i in range(len(start_x)))
                v=tuple(F(r[f'vx{i}']) for i in range(len(start_x)))
            else:x=(F(r['xleft']),F(r['xright']));v=(F(r['vleft']),F(r['vright']))
            if t>a.at:
                if knots[-1][0]<a.at:
                    ta,xa,va=knots[-1];h=t-ta;u=a.at-ta
                    sec=[(b-a)/h for a,b in zip(xa,x)]
                    c=[(3*k-2*aa-b)/h for k,aa,b in zip(sec,va,v)]
                    d=[(aa+b-2*k)/(h*h) for k,aa,b in zip(sec,va,v)]
                    xf=tuple(a+u*(b+u*(k+u*l)) for a,b,k,l in zip(xa,va,c,d))
                    vf=tuple(b+u*(2*k+3*u*l) for b,k,l in zip(va,c,d))
                    knots.append((a.at,xf,vf))
                break
            knots.append((t,x,v))
    if knots[-1][0]!=a.at:raise ValueError('missing requested time')
    with a.out.open('x') as out:
        for row in segments(knots,3 if a.spatial_dyadic else 1):out.write(' '.join(row)+'\n')


if __name__=='__main__':main()
