"""Exclude half-periodic transverse eigenfunctions throughout a certified exponent disk."""
import argparse
import json
import math
from pathlib import Path
from flint import arb as R, acb as C, acb_mat as Mat, ctx
ctx.prec = 112


def read(x):
    return C(R(x[0]), R(x[1]))


def up(x):
    return math.nextafter(float(x.abs_upper()), math.inf)


def down(x):
    return math.nextafter(float(x.lower()), -math.inf)


def frob(m):
    return sum(abs(m[i,j])**2 for i in range(m.nrows()) for j in range(m.ncols())).sqrt()


def columns(m, keep):
    return Mat([[m[i,j] for j in keep] for i in range(m.nrows())])


def evaluate(coeff,z):
    value=coeff[-1]
    for m in reversed(coeff[:-1]):
        value=value*z+m
    return value


def injective(coeff, error, bins, allowed):
    """Return a uniform positive gain lower bound on the selected column set."""
    sub=[columns(m,allowed) for m in coeff]
    remainder=sorted(set(range(coeff[0].ncols()))-set(allowed))
    rest=[columns(m,remainder) for m in coeff]
    gap=None
    inv_top=R(0)
    ratio=R(0)
    h=R(1)/bins
    # Cells are square and cover the unit disk. Integration along a straight
    # chord from square center (possibly outside the disk) costs the larger
    # radius 1+sqrt(2)/bins in the polynomial slope bound.
    rad=R(2).sqrt()*h
    dp=sum(R(i)*frob(m)*(1+rad)**(i-1) for i,m in enumerate(sub) if i)
    other_dp=sum(R(i)*frob(m)*(1+rad)**(i-1) for i,m in enumerate(rest) if i)
    for i in range(bins):
        for j in range(bins):
            x=R(2*i+1-bins)/bins;y=R(2*j+1-bins)/bins
            if max(abs(x)-h,R(0))**2+max(abs(y)-h,R(0))**2>1:continue
            z=C(x,y)
            a=evaluate(sub,z)
            star=a.conjugate().transpose()
            left=(star*a).inv()*star
            size=frob(left)
            lower=1/size-error-dp*rad
            gap=lower if gap is None else min(gap.lower(),lower.lower())
            inv_top=max(inv_top,size.upper())
            denom=1-size*(error+dp*rad)
            if denom>0:
                cap=(frob(left*evaluate(rest,z))+size*(error+other_dp*rad))/denom
                ratio=max(ratio,cap.upper())
    return gap,inv_top,dp,ratio


def controls():
    # The first two columns of this rectangular test carry the fixed diagonal
    # 2,1 regardless of z. The third is deliberately zero and omitted.
    a=Mat([[2,0,0],[0,1,0],[0,0,0]])
    b=Mat([[0,0,0],[0,0,0],[0,R(1)/8,0]])
    gap,invtop,_,ratio=injective([a,b],R('.01'),4,[0,1])
    assert 0<gap<1 and invtop<2
    assert 0<ratio<1
    print("The known full-rank rectangular pencil remains injective throughout its disk.")


def run(path,receipt,bins):
    data=json.loads(path.read_text());audit=json.loads(receipt.read_text())
    assert (audit["channel"]=="transverse" and audit["real"]==".05418" and audit["imag"]==".09166"
            and audit["radius"]==".032" and audit["polynomial_count"]==1 and audit["schur_error"]<.00065)
    n=len(data);degree=len(data[0]["rows"]);coeff=[]
    for m in range(degree):
        mat=Mat([[read(row["rows"][m]["low"][i]) for row in data] for i in range(n)])
        for j,row in enumerate(data):
            mat[j,j]+=read(row["diagonal"][m])
        coeff.append(mat)
    even=[j for j,row in enumerate(data) if row["k"]%2==0]
    correction=R('.00065')
    gap,inv,dp,ratio=injective(coeff,correction,bins,even)
    result=dict(bins=bins,even_columns=len(even),low_rows=n,worst_left_inverse_frobenius=up(inv),
                slope=up(dp),restricted_schur_gain=down(gap))
    if gap>0:
        cross=R(audit['high_from_low']);tail=R(audit['high_defect'])
        high_ratio=cross/(1-tail)
        k=max(abs(row['k']) for j,row in enumerate(data) if j not in even)
        norm_odd=1/((1+ratio**2)*(1+high_ratio**2)).sqrt()
        result.update(low_even_to_odd_ratio_upper=up(ratio),low_odd_norm_lower=down(norm_odd),
                      offset_difference_lower=down(2*norm_odd/k**2))
    print(json.dumps(result),flush=True)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--controls",action="store_true");p.add_argument("--columns",type=Path)
    p.add_argument("--growth",type=Path);p.add_argument("--bins",type=int,default=8);p.add_argument("--out",type=Path)
    a=p.parse_args()
    if a.controls:controls()
    else:
        out=run(a.columns,a.growth,a.bins)
        if a.out:a.out.write_text(json.dumps(out,indent=2)+"\n")
