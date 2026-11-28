// Shooting at a simple overtake: on either side the middle path sees only the affine front.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

struct State{double D,p;};
State plus(State x, State y, double h){return{x.D+h*y.D,x.p+h*y.p};}
template<class RHS>State rk(RHS f,double t,State x,double h){
    State a=f(t,x),b=f(t+h*.5,plus(x,a,h*.5)),c=f(t+h*.5,plus(x,b,h*.5)),d=f(t+h,plus(x,c,h));
    return{x.D+h*(a.D+2*b.D+2*c.D+d.D)/6,x.p+h*(a.p+2*b.p+2*c.p+d.p)/6};
}
double f(double d){double d2=1+d*d;return d/(d2*std::sqrt(d2));}
double potential(double U,double D){return 1/std::hypot(1.,D/(U-1))-1/std::hypot(1.,D/(U+1));}
double field(double U,double D){return f(D/(U-1))/(U-1)-f(D/(U+1))/(U+1);}
struct Source{
    double U,h,orientation,sign;
    std::vector<State> points;
    void ensure(size_t n){
        while(points.size()<=n){
            State p=rk([&](double,State z){return State{z.p,sign*field(U,z.D)};},0,points.back(),h);
            if(p.D<=0||U-orientation*p.p<=1)throw std::runtime_error("source geometry");
            points.push_back(p);
        }
    }
    State value(double t){
        if(t<-.00000001)throw std::runtime_error("source before coincidence");
        t=std::max(t,0.);
        auto left=size_t(t/h);ensure(left+1);
        double r=t/h-left; const auto a=points[left],b=points[left+1];double m=(b.D-a.D)/h;
        double c2=3*m-2*a.p-b.p,c3=a.p+b.p-2*m;
        return {a.D+h*r*(a.p+r*(c2+r*c3)),a.p+r*(2*c2+3*r*c3)};
    }
    double secondary(double t, State q){
        State now=value(t);double gap=q.D-now.D;
        if(gap < -1e-8)throw std::runtime_error("order swap");
        if(gap<=0)return 0.;
        double acc=0.;
        for(int n:{-1,1}){
            double lo=0,hi=orientation>0?t:std::max(1.,2*gap/(U-n-orientation*now.p));
            auto residual=[&](double d){return (U-n)*d+value(t-orientation*d).D-q.D;};
            if(orientation<0){while(residual(hi)<0)hi*=2;}
            if(residual(hi)<-3e-12*std::max(1.,gap))throw std::runtime_error("insufficient emitting history");
            double d=std::clamp(gap/(U-n-orientation*now.p),lo,hi);
            for(int k=0;k<70;k++){
                State v=value(t-orientation*d);double slope=U-n-orientation*v.p;
                double discrepancy=(U-n)*d+v.D-q.D;
                if(std::abs(discrepancy)<2e-12*std::max(1.,gap)||hi-lo<1e-13){
                    acc+=n*f(d)/slope;break;
                }
                if(discrepancy>0)hi=d;
                else lo=d;
                double trial=d-discrepancy/slope;
                d=trial>lo&&trial<hi?trial:(lo+hi)/2;
                if(k==69)throw std::runtime_error("root tolerance");
            }
        }
        return acc;
    }
};
struct Answer{bool success;std::string reason;State source,trailer;double end;};
Answer evolve(double U,double D,double pB,double pC,double T,double h,bool past,bool trace){
    int orient=past?-1:1; double midSign=past?-1:1,backSign=past?1:-1;
    Source lead{U,h,double(orient),midSign,{{D,past?pC:-pB}}};
    State z{D,past?pB:-pC};double t=0.;
    try{
        for(int i=0;i<std::llround(T/h);i++){
            z=rk([&](double t,State q){return State{q.p,backSign*field(U,q.D)+lead.secondary(t,q)};},t,z,h);
            t=(i+1)*h; State mid=lead.value(t);
            if(z.D<=mid.D||U-orient*z.p<=1)throw std::runtime_error("terminal order or speed");
            if(trace && i%std::max(1,int(.25/h))==0)std::cout<<orient*t<<','<<mid.D<<','<<mid.p<<','<<z.D<<','<<z.p<<'\n';
        }
        return{true,"ok",lead.value(t),z,t};
    }catch(std::exception& e){return{false,e.what(),lead.value(std::max(0.,t-h)),z,t};}
}
void control(){
    double U=3;Source root{U,1./64,1,0,{{4,0}}};
    double a=root.secondary(10,{8,0});if(std::abs(a-field(3,4))>1e-15)throw std::runtime_error("affine source");
    Source prior{U,1./64,-1,0,{{4,.25}}};double desired=field(3.25,8-4-2*.25);
    if(std::abs(prior.secondary(2,{8,1})-desired)>1e-14)throw std::runtime_error("skew incoming sources");
    if(root.secondary(0,{4,1})!=0)throw std::runtime_error("zero-weight contact");
    std::cout<<"Two independent signed affine source controls, both clock senses and zero-weight overtake passed.\n";
}
int main(int argc,char**argv){
    if(argc==2&&std::string(argv[1])=="--controls"){control();return 0;}
    bool trace=argc==2&&std::string(argv[1])=="--trace";std::cout<<std::setprecision(16);
    double U,D,B,C,T,h;while(std::cin>>U>>D>>B>>C>>T>>h){
        try{
            auto a=evolve(U,D,B,C,T,h,true,trace); auto b=evolve(U,D,B,C,T,h,false,trace);
            if(!trace)std::cout<<U<<','<<D<<','<<B<<','<<C<<','<<a.success<<','<<a.end<<','<<a.source.D<<','<<a.source.p<<','<<a.trailer.D<<','<<a.trailer.p<<','<<b.success<<','<<b.end<<','<<b.source.D<<','<<b.source.p<<','<<b.trailer.D<<','<<b.trailer.p<<'\n';
        }catch(std::exception& e){if(!trace)std::cout<<U<<','<<D<<','<<B<<','<<C<<",0,0,0,0,0,0,0,0,0,0,0,0\n";}
    }
}
