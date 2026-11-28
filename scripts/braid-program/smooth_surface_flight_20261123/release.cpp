// Free three-dimensional sharp-reception evolution at K=c_f=ell=1.
// Fourth-order Runge-Kutta on disjoint delay stages with C1 cubic Hermite history.
// Stop before a step whose recorded derivative cannot certify the subwake chart.
#include "paths.hpp"
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdio>
#include <cmath>
#include <limits>
#include <vector>

struct Vec {
    double x=0,y=0,z=0;
    Vec operator+(Vec b) const {return {x+b.x,y+b.y,z+b.z};}
    Vec operator-(Vec b) const {return {x-b.x,y-b.y,z-b.z};}
    Vec operator*(double s) const {return {s*x,s*y,s*z};}
};
double dot(Vec a,Vec b) {return a.x*b.x+a.y*b.y+a.z*b.z;}
double norm(Vec a) {return std::sqrt(dot(a,a));}
struct State {Vec x,v;};
struct History {
    int n,done=0;
    const double *cyl,*signs,*kick;
    double w,gamma,h, minD=1.,maxResidual=0.,maxV=0,minTau=1e30;
    long long nroots=0,npositivePast=0;
    int capacity,curve_kind;
    const double* curve;
    double curve_radius,curve_rate;
    std::vector<State> archive;
    History(int count,const double* c,const double* s,double omega,const double* p,double g,double dt,int steps,int kind,const double* paths,double radius,double rate,double retention):
        n(count),cyl(c),signs(s),kick(p),w(omega),gamma(g),h(dt),
        capacity(retention>0?std::min(steps+1,static_cast<int>(std::ceil(retention/dt))+3):steps+1),
        curve_kind(kind),curve(paths),curve_radius(radius),curve_rate(rate),archive(static_cast<size_t>(count)*capacity) {}
    State& stored(int step,int j) { return archive[static_cast<size_t>(step%capacity)*n+j]; }
    const State& stored(int step,int j) const { return archive[static_cast<size_t>(step%capacity)*n+j]; }
    State past(int j,double t) const {
        const double r=cyl[3*j],a=cyl[3*j+1]+w*t,z=cyl[3*j+2],c=std::cos(a),s=std::sin(a);
        const Vec dx={kick[3*j],kick[3*j+1],kick[3*j+2]};
        double amp=std::exp(gamma*t);
        if(curve_kind==-3) {
            Vec imag={curve[10*j],curve[10*j+1],curve[10*j+2]};
            double phase=curve_rate*t,cp=std::cos(phase),sp=std::sin(phase);
            Vec d=dx*cp-imag*sp;
            Vec v=d*gamma+((dx*(-sp))-(imag*cp))*curve_rate;
            double cw=std::cos(w*t),sw=std::sin(w*t);
            Vec o={cw*d.x-sw*d.y,sw*d.x+cw*d.y,d.z};
            Vec ov={cw*v.x-sw*v.y-w*o.y,sw*v.x+cw*v.y+w*o.x,v.z};
            return {Vec{r*c,r*s,z}+o*amp,Vec{-w*r*s,w*r*c,0}+ov*amp};
        }
        if(curve_kind==-2) {
            double cr=std::cos(w*t),sr=std::sin(w*t);
            Vec offset={cr*dx.x-sr*dx.y,sr*dx.x+cr*dx.y,dx.z};
            Vec spin={-w*offset.y,w*offset.x,0.};
            return {Vec{r*c,r*s,z}+offset*amp,Vec{-w*r*s,w*r*c,0}+(offset*gamma+spin)*amp};
        }
        if(curve_kind>=0 || curve_kind==-5) {
            auto u=curve_point(curve_kind==-5?0:curve_kind,curve+10*j,curve_rate*t/curve_radius);
            return {Vec{u.x[0],u.x[1],u.x[2]}*curve_radius+dx*amp,
                    Vec{u.v[0],u.v[1],u.v[2]}*curve_rate+dx*(gamma*amp)};
        }
        return {Vec{r*c,r*s,z}+dx*amp,Vec{-w*r*s,w*r*c,0}+dx*(gamma*amp)};
    }
    State sample(int j,double t) const {
        if (t<=0) return past(j,t);
        const int k=std::min(done-1,static_cast<int>(std::floor(t/h)));
        if(k<0) return archive[j];
        if(k<std::max(0,done-capacity+1)) throw 5;
        const double u=std::clamp(t/h-k,0.,1.),a=1.-u;
        auto &p=stored(k,j),&q=stored(k+1,j);
        auto d=q.x-p.x;
        return {p.x+d*(u*u*(3-2*u))+p.v*(h*u*a*a)-q.v*(h*u*u*a),
                d*(6*u*a/h)+p.v*(a*(1-3*u))+q.v*(u*(3*u-2))};
    }
    int rhs(double t,const std::vector<State>& input,std::vector<State>& output) {
        const double oldestNew=t-done*h;
        for(int i=0;i<n;++i) {
            Vec a{};
            if (norm(input[i].v)>=1.) return 1;
            for(int j=0;j<n;++j) {
                if(i==j) continue;
                const Vec x=input[i].x;
                const double closest=norm(x-stored(done,j).x);
                // All source evaluations stay within already available history.
                double lo=std::max(0.,oldestNew);
                if(closest<=lo+1e-13) return 2;
                double hi=std::max(2*closest,lo+2*h);
                for(int k=0;hi<norm(x-sample(j,t-hi).x);++k) {
                    hi*=2;
                    if(k>65) return 3;
                }
                double tau=std::clamp(closest,lo,hi),rmag=0,D=0,g=0;
                Vec r{};
                for(int k=0;k<=80;++k) {
                    auto source=sample(j,t-tau);
                    r=x-source.x;
                    rmag=norm(r);
                    if(rmag<1e-15) return 2;
                    D=1-dot(r,source.v)/rmag;
                    if(!(D>0)) return 1;
                    g=tau-rmag;
                    if(std::abs(g)<5e-14*std::max(1.,rmag)) break;
                    if(k==80) return 3;
                    if(g>0) hi=tau; else lo=tau;
                    double next=tau-g/D;
                    tau=next>lo&&next<hi?next:(lo+hi)/2;
                }
                const double d2=1.+rmag*rmag;
                a=a+r*(signs[i]*signs[j]/(d2*std::sqrt(d2)*D));
                minD=std::min(minD,D);
                minTau=std::min(minTau,tau);
                maxResidual=std::max(maxResidual,std::abs(g));
                ++nroots;
                if(t-tau>0.) ++npositivePast;
            }
            output[i]={input[i].v,a};
        }
        return 0;
    }
};
static int simulate(int n,const double* cyl,const double* signs,double w,const double* kick,
    double gamma,double dt,int steps,int stride,double* samples,double* times,double* initialA,double* diag,
    int kind,const double* curve,double radius,double rate,double speed_bound,double retention,double stop_tube){
    History hist(n,cyl,signs,w,kick,gamma,dt,steps,kind,curve,radius,rate,retention);
    std::vector<State> s(n),tmp(n),k1(n),k2(n),k3(n),k4(n);
    for(int j=0;j<n;++j){
        const Vec p={kick[3*j],kick[3*j+1],kick[3*j+2]};
        double perturbation=(gamma+(kind==-2?std::abs(w):0.))*norm(p);
        if(kind==-3){
            Vec imag={curve[10*j],curve[10*j+1],curve[10*j+2]};
            perturbation=(gamma+std::abs(w)+std::abs(rate))*(norm(p)+norm(imag));
        }
        hist.maxV=std::max(hist.maxV,((kind>=0||kind==-5)?speed_bound:std::abs(w*cyl[3*j]))+perturbation);
        hist.archive[j]=s[j]=hist.past(j,0.);
    }
    if(hist.maxV>=1.) return 4;
    int written=0;
    auto write=[&](){
        times[written]=hist.done*dt;
        for(int j=0;j<n;++j){
            size_t k=(static_cast<size_t>(written)*n+j)*6;
            auto [x,v]=s[j];
            samples[k]=x.x;samples[k+1]=x.y;samples[k+2]=x.z;
            samples[k+3]=v.x;samples[k+4]=v.y;samples[k+5]=v.z;
        }
        ++written;
    };
    write();
    auto stage=[&](const std::vector<State>& d,double hh){
        for(int j=0;j<n;++j) tmp[j]={s[j].x+d[j].x*hh,s[j].v+d[j].v*hh};
    };
    int status=0;
    auto heartbeat=std::chrono::steady_clock::now();
    try {
    for(int k=0;k<steps;++k){
        if(k%2048==0 && std::chrono::steady_clock::now()-heartbeat>=std::chrono::seconds(30)){
            std::fprintf(stderr,"surface release members=%d accepted=%d/%d time=%.9g checked-rows=%lld\n",
                         n,k,steps,k*dt,hist.nroots);
            std::fflush(stderr);
            heartbeat=std::chrono::steady_clock::now();
        }
        double t=k*dt;
        if((status=hist.rhs(t,s,k1))) break;
        if(k==0) for(int j=0;j<n;++j) {
            initialA[3*j]=k1[j].v.x;initialA[3*j+1]=k1[j].v.y;initialA[3*j+2]=k1[j].v.z;
        }
        stage(k1,dt/2);
        if((status=hist.rhs(t+dt/2,tmp,k2))) break;
        stage(k2,dt/2);
        if((status=hist.rhs(t+dt/2,tmp,k3))) break;
        stage(k3,dt);
        if((status=hist.rhs(t+dt,tmp,k4))) break;
        double maxv=0;
        for(int j=0;j<n;++j){
            Vec dx=(k1[j].x+k2[j].x*2+k3[j].x*2+k4[j].x)*(dt/6);
            Vec dv=(k1[j].v+k2[j].v*2+k3[j].v*2+k4[j].v)*(dt/6);
            tmp[j]={s[j].x+dx,s[j].v+dv};
            // Three Bernstein coefficients bound the speed throughout the cubic.
            Vec mid=(tmp[j].x-s[j].x)*(3/dt)-s[j].v-tmp[j].v;
            maxv=std::max({maxv,norm(mid),norm(tmp[j].v)});
        }
        if(maxv>=1.) {status=1;break;}
        hist.maxV=std::max(hist.maxV,maxv);
        s.swap(tmp);
        ++hist.done;
        for(int j=0;j<n;++j) hist.stored(hist.done,j)=s[j];
        if(hist.done%stride==0) write();
        if((kind==-4 || kind==-5) && stop_tube>0) {
            for(int j=0;j<n;++j){
                if(std::abs(norm(s[j].x)/radius-1)>=stop_tube){
                    status=6;break;
                }
            }
            if(status==6) break;
        }
        if((kind==-2||kind==-3) && stop_tube>0) {
            for(int j=0;j<n;++j){
                auto x=s[j].x; double r=cyl[3*j];
                if(std::hypot(std::hypot(x.x,x.y)-r,x.z-cyl[3*j+2])/r>=stop_tube){
                    status=6;break;
                }
            }
            if(status==6) break;
        }
        if(kind==1 && stop_tube>0) {
            for(int j=0;j<n;++j){
                auto x=s[j].x;
                double tube=radius*curve[10*j+4];
                if(std::abs(std::hypot(std::hypot(x.x,x.y)-radius,x.z)/tube-1)>=stop_tube){
                    status=6;break;
                }
            }
            if(status==6) break;
        }
    }
    } catch(int failure) { status=failure; }
    if(hist.done%stride) write();
    diag[0]=hist.done;diag[1]=written;diag[2]=hist.minD;diag[3]=hist.maxResidual;
    diag[4]=hist.maxV;diag[5]=hist.minTau;diag[6]=static_cast<double>(hist.nroots);
    diag[7]=static_cast<double>(hist.npositivePast);
    return status;
}

extern "C" int release(int n,const double* cyl,const double* signs,double w,const double* kick,
    double gamma,double dt,int steps,int stride,double* samples,double* times,double* initialA,double* diag){
    return simulate(n,cyl,signs,w,kick,gamma,dt,steps,stride,samples,times,initialA,diag,-1,nullptr,0,0,0,0,0);
}
extern "C" int release_paths(int n,const double* cyl,const double* signs,double w,const double* kick,
    double gamma,double dt,int steps,int stride,double* samples,double* times,double* initialA,double* diag,
    int kind,const double* curve,double radius,double rate,double speed_bound,double retention,double stop_tube){
    return simulate(n,cyl,signs,w,kick,gamma,dt,steps,stride,samples,times,initialA,diag,
                    kind,curve,radius,rate,speed_bound,retention,stop_tube);
}
