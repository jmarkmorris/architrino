#include "paths.hpp"
#include <algorithm>
#include <limits>
extern "C" int pathfield(int n,int kind,const double* p,const double* signs,double R,double rate,
                         int phases,const double* times,double* residual,double* diagnostic) {
    double maxt=kind==0?2.000001:2.000001*(1+p[4]);
    double minD=1,minSep=std::numeric_limits<double>::infinity(),maxG=0;
    for(int k=0;k<phases;++k) for(int i=0;i<n;++i){
        auto I=curve_point(kind,p+10*i,times[k]);
        double row[3]={};
        for(int j=0;j<n;++j){
            if(i==j) continue;
            auto J=curve_point(kind,p+10*j,times[k]);
            double r[3],d0=0;
            for(int l=0;l<3;++l){r[l]=I.x[l]-J.x[l];d0+=r[l]*r[l];}
            d0=std::sqrt(d0);minSep=std::min(minSep,d0);
            if(d0<1e-12) return 2;
            double t=d0,lo=0,hi=maxt,d=0,D=0,g=0;
            for(int it=0;it<80;++it){
                auto S=curve_point(kind,p+10*j,times[k]-rate*t);
                double d2=0,nv=0;
                for(int l=0;l<3;++l){r[l]=I.x[l]-S.x[l];d2+=r[l]*r[l];nv+=r[l]*S.v[l];}
                d=std::sqrt(d2);
                if(d<1e-14) return 2;
                D=1-rate*nv/d;
                if(D<=0) return 1;
                g=t-d;
                if(std::abs(g)<1e-14) break;
                if(it==79) return 3;
                if(g>0) hi=t;else lo=t;
                double trial=t-g/D;
                t=trial>lo&&trial<hi?trial:(lo+hi)/2;
            }
            minD=std::min(minD,D);maxG=std::max(maxG,std::abs(g));
            double d2=1+R*R*d*d;
            double coeff=signs[i]*signs[j]*R*R/(rate*rate*d2*std::sqrt(d2)*D);
            for(int l=0;l<3;++l)row[l]+=coeff*r[l];
        }
        for(int l=0;l<3;++l) residual[(k*n+i)*3+l]=row[l]-I.a[l];
    }
    diagnostic[0]=minD;diagnostic[1]=minSep;diagnostic[2]=maxG;
    return 0;
}
