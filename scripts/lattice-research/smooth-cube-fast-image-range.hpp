#pragma once
// Conservatively enumerate images whose affine emissions can reach a receiver.
struct Ages { double lo,hi; };
// Intersect ages with the coordinate inequalities |d+v*age| <= age.
static void clip(double d,double v,Ages& a,double margin=0){
    for(auto [p,q]:{std::pair{v-1,margin-d},std::pair{-v-1,margin+d}}){
        if(p>0)a.hi=std::min(a.hi,q/p+2e-14);
        if(p<0)a.lo=std::max(a.lo,q/p-2e-14);
        if(p==0 && q<0)a.hi=-1;
    }
}
struct Images {int first,last;};
static Images images(double d,double v,Ages a,double L,double margin=0){
    double lower=d-margin+std::min((v-1)*a.lo,(v-1)*a.hi);
    double upper=d+margin+std::max((v+1)*a.lo,(v+1)*a.hi);
    return {int(std::ceil(lower/L-1e-12)),int(std::floor(upper/L+1e-12))};
}

