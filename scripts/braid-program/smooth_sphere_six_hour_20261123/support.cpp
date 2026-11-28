// Initial support on one sphere with six infinitely extended geodesic pasts.
#include <algorithm>
#include <array>
#include <cmath>
#include <limits>
namespace {
using Six=std::array<double,6>;
using Matrix=std::array<Six,6>;
constexpr double q[6]={1,-1,1,-1,1,-1};
struct Geometry{
    Matrix a,b;
    double R;
    Geometry(const double* e,const double* h,double radius):R(radius){
        for(int i=0;i<6;++i)for(int j=0;j<6;++j){
            a[i][j]=b[i][j]=0;
            for(int k=0;k<3;++k){a[i][j]+=e[3*i+k]*e[3*j+k];b[i][j]+=e[3*i+k]*h[3*j+k];}
        }
    }
    void field(const Six& w,Six& F,Matrix* jac)const{
        for(int i=0;i<6;++i){
            F[i]=w[i]*w[i];
            for(int j=0;j<6;++j){
                if(i==j){if(jac)(*jac)[i][j]=2*w[i];continue;}
                double f=a[i][j],g=b[i][j],v=w[j];
                double lo=0,hi=2,y=std::sqrt(std::max(0.,2*(1-f)));
                if(y<1e-13){if(jac)(*jac)[i][j]=0;continue;}
                double sn=0,cs=0,proj=0,J=1;
                for(int iter=0;iter<60;++iter){
                    sn=std::sin(v*y);cs=std::cos(v*y);
                    double d=std::sqrt(std::max(0.,2*(1-f*cs+g*sn)));
                    proj=f*sn+g*cs;
                    J=1-v*proj/std::max(d,1e-15);
                    if(std::abs(y-d)<2e-14)break;
                    if(y>d)hi=y;else lo=y;
                    double next=y-(y-d)/J;
                    y=(next>lo&&next<hi)?next:(lo+hi)/2;
                }
                double d=R*y,X=1+d*d;
                double P=d*d/(X*std::sqrt(X));
                F[i]+=.5*q[i]*q[j]*P/J;
                if(jac){
                    double yp=proj/J;
                    double projp=(f*cs-g*sn)*(y+v*yp);
                    double Jp=-proj/y - v*projp/y + v*proj*yp/(y*y);
                    double Pp=R*yp*d*(2-d*d)/(X*X*std::sqrt(X));
                    (*jac)[i][j]=.5*q[i]*q[j]*(Pp-P*Jp/J)/J;
                }
            }
        }
    }
};
double maxabs(const Six& f){double v=0;for(double z:f)v=std::max(v,std::abs(z));return v;}
bool solve(Matrix a,Six b,Six& out){
    for(int k=0;k<6;++k){
        int p=k;
        for(int i=k+1;i<6;++i)if(std::abs(a[i][k])>std::abs(a[p][k]))p=i;
        if(std::abs(a[p][k])<1e-11)return false;
        std::swap(a[k],a[p]);std::swap(b[k],b[p]);
        for(int i=k+1;i<6;++i){
            double c=a[i][k]/a[k][k];
            for(int j=k;j<6;++j)a[i][j]-=c*a[k][j];
            b[i]-=c*b[k];
        }
    }
    for(int i=5;i>=0;--i){
        double v=b[i];for(int j=i+1;j<6;++j)v-=a[i][j]*out[j];
        out[i]=v/a[i][i];
    }
    return true;
}
}
extern "C" void screen_support(int n,const double* sites,const double* dirs,const double* R,double* speed,int polish,double* residual){
    for(int l=0;l<n;++l){
        Geometry G(sites+18*l,dirs+18*l,R[l]);Six w,F;
        std::copy(speed+6*l,speed+6*l+6,w.begin());
        G.field(w,F,nullptr);
        if(polish)for(int i=0;i<18;++i){
            if(maxabs(F)<1e-11)break;
            Matrix m;Six corr;G.field(w,F,&m);
            if(!solve(m,F,corr))break;
            bool accepted=false;
            for(double a=1;a>=1./128;a/=2){
                Six test,trial;bool good=true;
                for(int j=0;j<6;++j){test[j]=w[j]-a*corr[j];if(test[j]<.018||test[j]>.91)good=false;}
                if(!good)continue;
                G.field(test,trial,nullptr);
                if(maxabs(trial)<maxabs(F)){w=test;F=trial;accepted=true;break;}
            }
            if(!accepted)break;
        }
        std::copy(w.begin(),w.end(),speed+6*l);std::copy(F.begin(),F.end(),residual+6*l);
    }
}
