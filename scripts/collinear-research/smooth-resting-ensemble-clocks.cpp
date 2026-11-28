// Independent collinear impulse integration using signed null-clock sectors.
// A source panel contributes its entire integrated response even at a fold
// of the piecewise affine emitter. All stationary-past emissions are retained.
#include <algorithm>
#include <array>
#include <cmath>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

using Vec=std::vector<double>;
struct State { Vec x,v; };
struct Sector { int a,b; bool rising; };
struct WakeBirth { int source,n; double time,key; };
using Sections=std::array<std::vector<Sector>,2>;
const double infinity=std::numeric_limits<double>::infinity();

double radialMean(double a,double b){
    const double A=std::hypot(1.,a),B=std::hypot(1.,b);
    return (a+b)/(A*B*(A+B));
}

// The interval of common clock values is intersected in local coordinates.
// The emitted and received ranges are then affine functions of that clock.
double contribution(double t,double x,double v,double h,double s,double xs,double vs,
                    double length,int n,bool ancient=false){
    const double ds=1-n*vs,dt=1-n*v;
    if(ds==0||dt==0)throw std::runtime_error("flat trial null clock");
    const double start=(s-t)-n*(xs-x);
    const double end=ancient?-infinity:start+ds*length;
    double lo=std::max(std::min(0.,dt*h),std::min(start,end));
    double hi=std::min(std::max(0.,dt*h),std::max(start,end));
    if(lo>=hi)return 0;
    double ageA=(t-s)+lo/dt-(lo-start)/ds;
    double ageB=(t-s)+hi/dt-(hi-start)/ds;
    if(ageA<=0&&ageB<=0)return 0;
    if(ageA<0){lo+=(hi-lo)*(-ageA)/(ageB-ageA);ageA=0;}
    if(ageB<0){hi=lo+(hi-lo)*ageA/(ageA-ageB);ageB=0;}
    return n*radialMean(ageA,ageB)*((hi-lo)/std::abs(dt))/std::abs(ds);
}

class Evolution {
    std::string signs;
    double h;
    std::vector<State> path;
    std::vector<Vec> slopes;
    std::vector<Sections> history;
    std::vector<WakeBirth> births;
    double clock(int t,int member,int n)const{return t*h-n*path[t].x[member];}
    int locate(const Sector& sec,int j,int n,double key)const{
        int i=sec.a,k=sec.b;
        while(k-i>1){
            int m=i+(k-i)/2;
            if((clock(m,j,n)<=key)==sec.rising)i=m;else k=m;
        }
        return i;
    }
    Vec update(const Vec& avg)const{
        const auto& now=path.back();
        int step=slopes.size(),N=signs.size();
        double t=step*h;
        Vec result(N);
        for(int i=0;i<N;i++)for(int j=0;j<N;j++){
            int polarity=signs[i]==signs[j]?1:-1;
            for(int n:{-1,1}){
                double value=contribution(t,now.x[i],avg[i],h,0,path.front().x[j],0,0,n,true);
                double key=t-n*now.x[i],future=key+(1-n*avg[i])*h;
                for(const auto& sec:history[j][n>0]){
                    double a=clock(sec.a,j,n),b=clock(sec.b,j,n);
                    double lo=std::max(std::min(a,b),std::min(key,future));
                    double hi=std::min(std::max(a,b),std::max(key,future));
                    if(lo>=hi)continue;
                    int from=locate(sec,j,n,sec.rising?lo:hi),to=locate(sec,j,n,sec.rising?hi:lo);
                    for(int k=from;k<=to;k++)
                        value+=contribution(t,now.x[i],avg[i],h,k*h,path[k].x[j],slopes[k][j],h,n);
                }
                if(i!=j)value+=contribution(t,now.x[i],avg[i],h,t,now.x[j],avg[j],h,n);
                result[i]+=polarity*value;
            }
        }
        return result;
    }
public:
    Evolution(Vec start,std::string charge,double step):signs(charge),h(step),path{{start,Vec(start.size())}},
            history(start.size()){
        if(start.size()!=charge.size()||start.empty()||charge.find_first_not_of("+-")!=std::string::npos)
            throw std::runtime_error("invalid ensemble");
    }
    const State& current()const{return path.back();}
    double step(std::ostream* log=nullptr){
        const auto& k=path.back();int ix=slopes.size(),N=signs.size();double t=ix*h;
        Vec avg=k.v,delta(N),next(N);bool solved=false;
        for(int it=0;it<70;it++){
            delta=update(avg);double err=0;
            for(int i=0;i<N;i++){next[i]=k.v[i]+.5*delta[i];err=std::max(err,std::abs(next[i]-avg[i]));}
            if(err<1e-12){solved=true;break;}
            for(int i=0;i<N;i++)avg[i]+=.65*(next[i]-avg[i]);
        }
        if(!solved)throw std::runtime_error("unresolved panel at "+std::to_string(t));
        State last{Vec(N),Vec(N)};
        for(int i=0;i<N;i++){last.x[i]=k.x[i]+h*avg[i];last.v[i]=k.v[i]+delta[i];}
        auto event=[&](const char* name,double when,int i,int j,int n){
            if(log)*log<<name<<','<<when<<','<<i<<','<<j<<','<<n<<'\n';
        };
        for(const auto& b:births)for(int i=0;i<N;i++)if(i!=b.source){
            double ca=t-b.n*k.x[i],cb=t+h-b.n*last.x[i];
            if((ca<b.key)!=(cb<b.key)){
                double tt=t+h*(b.key-ca)/(cb-ca);
                if(tt>b.time)event("fold",tt,i,b.source,b.n);
            }
        }
        for(int i=0;i<N;i++){
            for(int n:{-1,1}){
                double va=n*k.v[i],vb=n*last.v[i];
                if(va<1&&vb>=1){
                    double dt=h*(1-va)/(vb-va),tt=t+dt;
                    births.push_back({i,n,tt,tt-n*(k.x[i]+dt*avg[i])});
                    event("birth",tt,i,i,n);
                }
                if(va>1&&vb<=1)throw std::runtime_error("descending speed boundary at "+std::to_string(t));
                auto& secs=history[i][n>0];bool rising=1-n*avg[i]>0;
                if(secs.empty()||secs.back().rising!=rising)secs.push_back({ix,ix+1,rising});
                else secs.back().b=ix+1;
            }
            for(int j=0;j<i;j++){
                double old=k.x[i]-k.x[j],now=last.x[i]-last.x[j];
                if((old<0)!=(now<0))event("coincidence",t+h*old/(old-now),i,j,0);
            }
        }
        path.push_back(last);slopes.push_back(avg);return t+h;
    }
};

void controls(){
    const double f=2/std::pow(5.,1.5);
    if(std::abs(contribution(0,2,0,.125,0,0,0,0,1,true)-.125*f)>2e-15)
        throw std::runtime_error("exact stationary source");
    Evolution neutral({0,1,1,0},"++--",1./256);
    for(int j=0;j<512;j++)neutral.step();
    if(neutral.current().x!=Vec({0,1,1,0}))throw std::runtime_error("exact neutral sites");
    double d=std::sqrt((std::cbrt(4.)-1)/(4-std::cbrt(4.)));
    Evolution triple({-d,0,d},"+-+",1./256);
    for(int j=0;j<256;j++)triple.step();
    if(std::abs(triple.current().x[0]+d)>1e-12)throw std::runtime_error("stationary triple");
    std::cout<<"Stationary source impulse, two neutral sites, and separated balanced triple passed\n";
}

int main(int argc,char**argv){
    try{
        if(argc==2&&std::string(argv[1])=="--controls"){controls();return 0;}
        if(argc<8){std::cerr<<"signs mesh horizon stride event.csv trace.csv x0 x1 ...\n";return 2;}
        std::string signs=argv[1];int mesh=std::stoi(argv[2]),stride=std::stoi(argv[4]);
        double duration=std::stod(argv[3]);Vec x;
        for(int j=7;j<argc;j++)x.push_back(std::stod(argv[j]));
        if(mesh<=0||stride<=0||duration<=0)throw std::runtime_error("invalid clock or sampling");
        std::ofstream events(argv[5]),trace(argv[6]);
        if(!events||!trace)throw std::runtime_error("missing output path");
        trace<<std::setprecision(17)<<"t";events<<std::setprecision(17)<<"event,t,receiver,source,normal\n";
        for(int i=0;i<int(x.size());i++)trace<<",x"<<i<<",vx"<<i;
        trace<<'\n';
        Evolution e(x,signs,1./mesh);
        for(int j=0;j<std::llround(duration*mesh);j++){
            double t=e.step(&events);
            if((j+1)%stride==0||j+1==std::llround(duration*mesh)){
                trace<<t;
                for(int i=0;i<int(x.size());i++)trace<<','<<e.current().x[i]<<','<<e.current().v[i];
                trace<<'\n';
            }
        }
    }catch(const std::exception& exc){std::cerr<<exc.what()<<'\n';return 1;}
}
