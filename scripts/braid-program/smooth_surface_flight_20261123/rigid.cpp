// Subwake rigid rotation, K=c_f=1. The delay residual increases strictly.
#include <algorithm>
#include <cmath>
#include <limits>
extern "C" int field(int n,const double* cyl,const double* signs,double omega,double core,double* acc,double* diagnostics) {
    double min_d=std::numeric_limits<double>::infinity(),max_g=0,min_sep=min_d;
    int hits=0;
    for (int i=0;i<n;++i) {
        const double ri=cyl[3*i],pi=cyl[3*i+1],zi=cyl[3*i+2];
        double ar=0,at=0,az=0;
        for (int j=0;j<n;++j) {
            if (i==j) continue;
            const double rj=cyl[3*j],phase=cyl[3*j+1]-pi,dz=zi-cyl[3*j+2];
            if (std::abs(omega)*rj>=1) return 1;
            double lo=0,hi=std::hypot(ri+rj,dz);
            const double current=std::hypot(std::hypot(ri-rj*std::cos(phase),rj*std::sin(phase)),dz);
            if (!(current>1e-13)) return 2;
            min_sep=std::min(min_sep,current);
            double t=current,x=0,y=0,d=0,D=0,g=0;
            for (int k=0;k<=80;++k) {
                double angle=phase-omega*t,s=std::sin(angle),c=std::cos(angle);
                x=ri-rj*c; y=-rj*s; d=std::hypot(std::hypot(x,y),dz);
                if (!(d>0)) return 3;
                D=1.+omega*rj*(x*s-y*c)/d;
                g=t-d;
                if (std::abs(g)<6e-15*std::max({1.,t,ri,rj})) break;
                if (k==80) return 4;
                if (g>0) hi=t; else lo=t;
                const double next=t-g/D;
                t=(next>lo&&next<hi)?next:(lo+hi)/2;
            }
            const double denom=d*d+core*core,f=signs[i]*signs[j]/(denom*std::sqrt(denom)*D);
            ar+=f*x; at+=f*y; az+=f*dz;
            min_d=std::min(min_d,D); max_g=std::max(max_g,std::abs(g)); ++hits;
        }
        acc[3*i]=ar;acc[3*i+1]=at;acc[3*i+2]=az;
    }
    diagnostics[0]=min_d;diagnostics[1]=max_g;diagnostics[2]=hits;diagnostics[3]=min_sep;
    return 0;
}
