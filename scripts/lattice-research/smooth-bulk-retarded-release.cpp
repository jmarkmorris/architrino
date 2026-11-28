// Infinite periodic simple-cubic checkerboard with staggered motion along x.
// The complete older static lattice is evaluated by its Poisson series. Only
// finitely many causal replacements differ from that field at finite time.
#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

struct P{double t,x,v;};
P hermite(P l,P r,double t){
    if(t<=l.t || r.t==l.t)return l;
    if(t>=r.t)return r;
    double h=r.t-l.t,u=(t-l.t)/h,w=(r.x-l.x)/h,c=3*w-2*l.v-r.v,d=l.v+r.v-2*w;
    return {t,l.x+h*u*(l.v+u*(c+u*d)),l.v+u*(2*c+3*u*d)};
}
struct Row{double x,rho2,length;int sign,count;bool self;};
struct Solver{
    double a,h,L,kick,baseShift;std::vector<P> knots;std::vector<Row> rows;std::vector<double> wave,weight;
    double largestDefect=0,maxCurveSpeed=0;
    Solver(double a,double h,double T,double kick,std::string coefficients,bool paired=false):a(a),h(h),L(.25),kick(kick),baseShift(paired?a/2:0),knots{{0,0,kick}}{
        std::ifstream f(coefficients);double k,w;
        while(f>>k>>w){wave.push_back(k);weight.push_back(w);}
        if(wave.empty())throw std::runtime_error("no reciprocal static coefficients");
        // Every subwake receiver has |y(t)|<=t+L from the stationary earlier origin.
        int R=int(std::ceil((2*(T+L)+2*baseShift)/a))+1;
        std::vector<int> counts(R*R+1);
        for(int j=-R;j<=R;++j)for(int z=-R;z<=R;++z)if(j*j+z*z<=R*R)++counts[j*j+z*z];
        for(int x=-R;x<=R;++x)for(int q=0;q+x*x<=R*R;++q)if(counts[q]){
            int p=(std::abs(x)+q)%2?-1:1;
            double shifted=a*x+(p-1)*baseShift;
            rows.push_back({shifted,a*a*q,std::sqrt(shifted*shifted+a*a*q),p,counts[q],x==0 && q==0});
        }
        std::sort(rows.begin(),rows.end(),[](Row l,Row r){return l.length<r.length;});
    }
    double frozen(double x)const{
        if(baseShift!=0)return 0;
        double z=0;for(std::size_t i=0;i<wave.size();++i)z+=weight[i]*std::sin(wave[i]*x);
        return z;
    }
    P lookup(double s,P trial)const{
        if(s<=-L)return {s,0,0};
        if(s<=0){double q=1+s/L;return {s,kick*s*q*q,kick*q*(1+3*s/L)};}
        if(s>=knots.back().t)return hermite(knots.back(),trial,s);
        std::size_t k=std::min(std::size_t(s/h),knots.size()-2);
        return hermite(knots[k],knots[k+1],s);
    }
    double accel(P now){
        double total=frozen(now.x),front=now.t+L,outer=front+std::abs(now.x);
        for(auto row:rows){
            if(row.length>outer)break;
            double dx=now.x-row.x,r0=std::sqrt(dx*dx+row.rho2);
            if(r0>=front)continue;
            double old=dx/std::pow(1+r0*r0,1.5);
            if(row.self){total-=old;continue;}
            double R=r0,r=0,J=1;
            for(int n=0;n<35;++n){
                P src=lookup(now.t-R,now);dx=now.x-row.x-row.sign*src.x;
                r=std::sqrt(dx*dx+row.rho2);
                J=r==0?1:1-row.sign*src.v*dx/r;
                if(J<=0)throw std::runtime_error("left subwake chart");
                double error=R-r;
                if(std::abs(error)<4e-13*(1+r)){largestDefect=std::max(largestDefect,std::abs(error));break;}
                if(n==34)throw std::runtime_error("retarded root iteration");
                R=std::max(0.,R-error/J);
            }
            total+=row.sign*row.count*(dx/(std::pow(1+r*r,1.5)*J)-old);
        }
        return total;
    }
    bool advance(){
        P p=knots.back();double a1=accel(p);
        auto m=P{p.t+h/2,p.x+h*p.v/2,p.v+h*a1/2};double a2=accel(m);
        auto u=P{p.t+h/2,p.x+h*m.v/2,p.v+h*a2/2};double a3=accel(u);
        auto v=P{p.t+h,p.x+h*u.v,p.v+h*a3};double a4=accel(v);
        P end{p.t+h,p.x+h*(p.v+2*m.v+2*u.v+v.v)/6,p.v+h*(a1+2*a2+2*a3+a4)/6};
        double vBound=std::max({std::abs(p.v),std::abs(end.v),std::abs(3*(end.x-p.x)/h-p.v-end.v)});
        if(vBound>=.96)return false;
        maxCurveSpeed=std::max(maxCurveSpeed,vBound);knots.push_back(end);return true;
    }
};
int main(int argc,char**argv){
    if(argc!=8 && argc!=9){std::cerr<<"spacing speed step horizon stride reciprocal-coefficients trace [paired]\n";return 2;}
    double a=std::stod(argv[1]),kick=std::stod(argv[2]),h=std::stod(argv[3]),T=std::stod(argv[4]);
    int stride=std::max(1,int(std::llround(std::stod(argv[5])/h)));
    Solver s(a,h,T,kick,argv[6],argc==9 && std::string(argv[8])=="paired");std::ofstream out(argv[7]);out<<std::setprecision(16)<<"t,y,v,accel\n";
    for(int k=0;k<=std::llround(T/h);++k){
        P p=s.knots.back();
        if(k%stride==0 || k==std::llround(T/h)){out<<p.t<<','<<p.x+s.baseShift<<','<<p.v<<','<<s.accel(p)<<'\n';out.flush();}
        if(k==std::llround(T/h))break;
        if(k && k%512==0)std::cout<<"progress "<<p.t<<'/'<<T<<std::endl;
        if(!s.advance()){std::cout<<"subwake limit after interval starting t="<<p.t<<std::endl;break;}
    }
    std::cout<<"final t "<<s.knots.back().t<<" max speed bound "<<s.maxCurveSpeed<<" max source residual "<<s.largestDefect<<std::endl;
    return 0;
}
