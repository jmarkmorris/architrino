// Full periodic simple-root vector residual on reflection-related meridian planes.
// Only a candidate past is prescribed. No surface projection or added acceleration.
// The independent coordinates are cylindrical radius and absolute z on member zero.
#include <algorithm>
#include <cmath>
#include <vector>
#include <limits>
constexpr int max_h=96;
constexpr double pi=3.1415926535897932384626433832795;
struct Profile {
    double x[2]={},v[2]={},a[2]={};
    double b[2*max_h+1]={},db[2*max_h+1]={},d2b[2*max_h+1]={};
};
inline void evaluate(const double* c,int H,double ph,Profile& p){
    double ct=std::cos(ph),st=std::sin(ph),ck=1,sk=0;int width=2*H+1;
    p.b[0]=1;p.db[0]=0;p.d2b[0]=0;
    for(int h=1;h<=H;++h){
        double next=ct*ck-st*sk;sk=st*ck+ct*sk;ck=next;
        p.b[2*h-1]=ck;p.b[2*h]=sk;
        p.db[2*h-1]=-h*sk;p.db[2*h]=h*ck;
        p.d2b[2*h-1]=-h*h*ck;p.d2b[2*h]=-h*h*sk;
    }
    for(int k=0;k<2;++k){
        double x=0,v=0,a=0;
        for(int j=0;j<width;++j){
            double q=c[k*width+j];
            x+=q*p.b[j];v+=q*p.db[j];a+=q*p.d2b[j];
        }
        p.x[k]=x;p.v[k]=v;p.a[k]=a;
    }
}
extern "C" int choreo(int m,int twist,int H,const double* c,double omega,int count,const double* phase,
                      int jac,double* residual,double* jacobian,double* diagnostics){
    if(H<1||H>max_h||omega<=0) return 1;
    int width=2*H+1,cols=2*width+1;
    double limit[2]={std::abs(c[0]),std::abs(c[width])};
    for(int k=0;k<2;++k) for(int j=1;j<=H;++j)
        limit[k]+=std::hypot(c[k*width+2*j-1],c[k*width+2*j]);
    double top=2*std::hypot(limit[0],limit[1])+1e-12;
    double minD=1,minSep=1e100,maxG=0;
    for(int k=0;k<count;++k){
        Profile receiver;evaluate(c,H,phase[k],receiver);
        double x[3]={receiver.x[0],0,receiver.x[1]};
        double sum[3]={};
        double* jac0=jacobian+(size_t)2*k*cols;
        if(jac) std::fill(jac0,jac0+2*cols,0.);
        for(int j=1;j<2*m;++j){
            int plane=j/2,opposite=j%2;
            double ph=phase[k]+pi*opposite;
            double ca=std::cos(2*pi*plane/m),sa=std::sin(2*pi*plane/m);
            double zs=plane%2 ? -1. : 1.;
            double sigma=(plane%2 ? twist:1)*(opposite?-1:1);
            Profile src;evaluate(c,H,ph,src);
            double d0=std::hypot(std::hypot(x[0]-ca*src.x[0],sa*src.x[0]),x[2]-zs*src.x[1]);
            if(d0<1e-12)return 2;
            minSep=std::min(minSep,d0);
            double lo=0,hi=top,t=d0,r[3],v[3],d=0,D=0,g=0;
            for(int iter=0;iter<80;++iter){
                evaluate(c,H,ph-omega*t,src);
                r[0]=x[0]-ca*src.x[0];r[1]=-sa*src.x[0];r[2]=x[2]-zs*src.x[1];
                v[0]=omega*ca*src.v[0];v[1]=omega*sa*src.v[0];v[2]=omega*zs*src.v[1];
                d=std::hypot(std::hypot(r[0],r[1]),r[2]);
                if(d<1e-14) return 2;
                double rv=r[0]*v[0]+r[1]*v[1]+r[2]*v[2];
                D=1-rv/d;g=t-d;
                if(D<=0)return 1;
                if(std::abs(g)<9e-15*std::max({1.,d,limit[0],limit[1]})) break;
                if(iter==79)return 3;
                if(g>0)hi=t;else lo=t;
                double next=t-g/D;
                t=(next>lo&&next<hi)?next:(lo+hi)/2;
            }
            minD=std::min(minD,D);maxG=std::max(maxG,std::abs(g));
            double d2=1+d*d,f=sigma/(d2*std::sqrt(d2)*D);
            for(int l=0;l<3;++l)sum[l]+=f*r[l];
            if(!jac)continue;
            double n[3]={r[0]/d,r[1]/d,r[2]/d};
            double A[3]={omega*omega*ca*src.a[0],omega*omega*sa*src.a[0],omega*omega*zs*src.a[1]};
            double nv=1-D,na=n[0]*A[0]+n[1]*A[1]+n[2]*A[2];
            double vp[3],vpv=0;
            for(int l=0;l<3;++l){vp[l]=v[l]-nv*n[l];vpv+=vp[l]*v[l];}
            for(int coord=0;coord<2;++coord){
                int i=coord==0?0:2;
                double hrow[3],wrow[3];
                for(int l=0;l<3;++l){
                    double pg=(i==l?1.:0.)-3*r[i]*r[l]/d2+(v[i]-3*r[i]*nv*d/d2)*n[l]/D;
                    hrow[l]=f*pg+f/D*r[i]*((vp[l]+vpv*n[l]/D)/d-na*n[l]/D);
                    wrow[l]=f/D*r[i]*n[l];
                }
                double* dst=jac0+coord*cols;
                for(int cc=0;cc<2;++cc){
                    double hi0=hrow[cc==0?0:2];
                    double hj=cc==0?ca*hrow[0]+sa*hrow[1]:zs*hrow[2];
                    double wj=cc==0?ca*wrow[0]+sa*wrow[1]:zs*wrow[2];
                    for(int h=0;h<width;++h)dst[cc*width+h]+=hi0*receiver.b[h]-hj*src.b[h]+wj*omega*src.db[h];
                }
                for(int l=0;l<3;++l)dst[2*width]+=(hrow[l]*t*v[l]+wrow[l]*(v[l]-t*A[l]))/omega;
            }
        }
        for(int l=0;l<2;++l){
            int comp=l==0?0:2;
            residual[2*k+l]=sum[comp]-omega*omega*receiver.a[l];
            if(jac){
                auto dst=jac0+l*cols;
                for(int h=0;h<width;++h)dst[l*width+h]-=omega*omega*receiver.d2b[h];
                dst[2*width]-=2*omega*receiver.a[l];
            }
        }
        diagnostics[3]=std::max(diagnostics[3],std::abs(sum[1]));
    }
    diagnostics[0]=minD;diagnostics[1]=minSep;diagnostics[2]=maxG;
    return 0;
}
