// Exact simple retarded rows of finite spin-plus-latitude Fourier histories.
#include <algorithm>
#include <cmath>
#include <vector>
struct P3{double x,y,z;};
static P3 diff(P3 a,P3 b){return {a.x-b.x,a.y-b.y,a.z-b.z};}
static double dot(P3 a,P3 b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static double length(P3 a){return std::sqrt(dot(a,a));}
struct Curve{P3 x,v,a;};
static Curve path(int kind,int H,const double* c,double phase,double frame,double base_angle,
                  double reflection,double flatten,double w,double spin){
    int width=2*H+1;double th=c[0],ph=c[width]+frame+base_angle;
    double th1=0.,ph1=spin,th2=0.,ph2=0.,cs=1.,sn=0.,c0=std::cos(phase),s0=std::sin(phase);
    for(int h=1;h<=H;++h){
        double u=cs*c0-sn*s0;sn=sn*c0+cs*s0;cs=u;int j=2*h-1;
        double a=c[j]*cs+c[j+1]*sn,b=c[width+j]*cs+c[width+j+1]*sn;
        th+=a;ph+=b;
        th1+=w*h*(-c[j]*sn+c[j+1]*cs);ph1+=w*h*(-c[width+j]*sn+c[width+j+1]*cs);
        th2-=w*w*h*h*a;ph2-=w*w*h*h*b;
    }
    double st=std::sin(th),ct=std::cos(th),f,ft,ftt,g,gt,gtt;
    if(kind==2){f=1.+flatten*ct;ft=-flatten*st;ftt=-flatten*ct;g=flatten*st;gt=flatten*ct;gtt=-flatten*st;}
    else{f=st;ft=ct;ftt=-st;g=flatten*ct;gt=-flatten*st;gtt=-flatten*ct;}
    double ca=std::cos(ph),sa=std::sin(ph),dr=ft*th1;
    double ar=ftt*th1*th1+ft*th2-f*ph1*ph1,at=2*dr*ph1+f*ph2;
    return {{f*ca,f*sa,reflection*g},{dr*ca-f*ph1*sa,dr*sa+f*ph1*ca,reflection*gt*th1},
            {ar*ca-at*sa,ar*sa+at*ca,reflection*(gtt*th1*th1+gt*th2)}};
}
extern "C" int polar_field(int kind,int H,int n,const double* emb,const double* q,int nr,const int* rep,
           int nt,const double* phase,const double* coeff,double R,double w,double spin,double f,double* residual,
           double* required,double* output,double* diagnostics){
    double high=2.*(kind==2?1.+f:1.)+.000001,mind=1e99,minD=1e99,defect=0.;
    std::vector<Curve> now(n);
    for(int t=0;t<nt;++t){
        for(int j=0;j<n;++j)now[j]=path(kind,H,coeff,phase[t]+emb[3*j+1],0.,emb[3*j],emb[3*j+2],f,w,spin);
        for(int h=0;h<nr;++h){
            int i=rep[h];P3 sum{};auto tar=now[i];for(int j=0;j<n;++j){
                if(i==j)continue;
                double d=length(diff(tar.x,now[j].x));mind=std::min(mind,d);
                if(d<1e-9)return 2;
                double lo=0,hi=high,gap=0.,D=1.;P3 r{};
                for(int z=0;;++z){
                    auto emit=path(kind,H,coeff,phase[t]+emb[3*j+1]-w*d,-spin*d,emb[3*j],emb[3*j+2],f,w,spin);
                    r=diff(tar.x,emit.x);double b=length(r);gap=d-b;D=1.-dot(r,emit.v)/b;
                    if(!(D>.000001))return 3;
                    if(std::abs(gap)<4e-15)break;
                    if(z>=55)return 4;
                    if(gap>0)hi=d;else lo=d;double newd=d-gap/D;
                    d=lo<newd && newd<hi?newd:.5*(lo+hi);
                }
                double den=1.+R*R*d*d,scale=q[i]*q[j]*R*R/(den*std::sqrt(den)*D);
                sum.x+=scale*r.x;sum.y+=scale*r.y;sum.z+=scale*r.z;
                minD=std::min(minD,D);defect=std::max(defect,std::abs(gap));
            }
            int off=(t*nr+h)*3;double F[]={sum.x,sum.y,sum.z},A[]={tar.a.x,tar.a.y,tar.a.z};
            for(int j=0;j<3;++j){output[off+j]=F[j];required[off+j]=A[j];residual[off+j]=F[j]-A[j];}
        }
    }
    diagnostics[0]=mind;diagnostics[1]=minD;diagnostics[2]=defect;return 0;
}
