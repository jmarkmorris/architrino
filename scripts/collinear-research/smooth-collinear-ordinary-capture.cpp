// Research-only RK4 evolution of free collinear paths with both causal clocks increasing.
#include <algorithm>
#include <array>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <sstream>
#include <stdexcept>
#include <string>
#include <vector>

using Three=std::array<double,3>;
struct State { Three x{},v{}; };
struct Sample { double t; State s; };

struct Run {
    Three charge; std::vector<Sample> history; int n;
    double lowest=1e20;
    static State translate(State s,State k,double step,int n){
        for(int i=0;i<n;i++){s.x[i]+=step*k.x[i];s.v[i]+=step*k.v[i];}return s;
    }
    std::array<double,2> root(int j,int normal,double t,double receiver,const State& trial) const {
        const double target=receiver-normal*t;
        auto front=[&](const Sample& s){return s.s.x[j]-normal*s.t;};
        const Sample& start=history.front();
        if(target<=front(start)){
            const double time=start.t+(target-front(start))/(start.s.v[j]-normal);
            return {t-time,start.s.v[j]};
        }
        const Sample* left;double end,x1,v1;
        if(target>front(history.back())){
            left=&history.back();end=t;x1=trial.x[j];v1=trial.v[j];
        }else{
            auto right=std::lower_bound(history.begin()+1,history.end(),target,[&](const Sample& a,double b){return front(a)<b;});
            if(right==history.end())throw std::runtime_error("root not bracketed");
            left=&*(right-1);end=right->t;x1=right->s.x[j];v1=right->s.v[j];
        }
        double h=end-left->t, x0=left->s.x[j],v0=left->s.v[j],sec=(x1-x0)/h;
        double c2=3*sec-2*v0-v1,c3=v0+v1-2*sec;
        double aim=(target-front(*left))/h,u=std::clamp(aim/(sec-normal),0.,1.),a=0,b=1;
        for(int k=0;k<28;k++){
            double f=u*((v0-normal)+u*(c2+u*c3))-aim;
            if(std::abs(f)<2e-13)break;
            if(f>0)b=u;else a=u;
            double newu=u-f/(v0-normal+u*(2*c2+3*u*c3));u=(a<newu&&newu<b)?newu:(a+b)/2;
        }
        double v=v0+u*(2*c2+3*u*c3);
        if(!(v>1))throw std::runtime_error("source lost superwake projection");
        return {(t-left->t)-h*u,v};
    }
    State rate(double t,const State& s)const{
        State result;
        for(int i=0;i<n;i++){
            if(!(s.v[i]>1))throw std::runtime_error("superwake domain left");
            result.x[i]=s.v[i];
            for(int j=0;j<n;j++)if(s.x[j]>s.x[i]){
                for(int normal:{-1,1}){
                    auto [d,v]=root(j,normal,t,s.x[i],s);double g=1+d*d;
                    result.v[i]+=charge[i]*charge[j]*normal*d/(g*std::sqrt(g)*(v-normal));
                }
            }
        }
        return result;
    }
    void step(double h){
        auto [t,y]=history.back();
        auto a=rate(t,y);auto b=rate(t+h/2,translate(y,a,h/2,n));auto c=rate(t+h/2,translate(y,b,h/2,n));
        auto d=rate(t+h,translate(y,c,h,n));
        State z=y;
        for(int i=0;i<n;i++){
            z.x[i]+=h*(a.x[i]+2*b.x[i]+2*c.x[i]+d.x[i])/6;
            z.v[i]+=h*(a.v[i]+2*b.v[i]+2*c.v[i]+d.v[i])/6;
            double sec=(z.x[i]-y.x[i])/h,c2=3*sec-2*y.v[i]-z.v[i],c3=y.v[i]+z.v[i]-2*sec;
            lowest=std::min({lowest,y.v[i],z.v[i]});
            if(c3!=0){double u=-c2/(3*c3);if(u>0&&u<1)lowest=std::min(lowest,y.v[i]+u*(2*c2+3*u*c3));}
            if(lowest<=1)throw std::runtime_error("interpolated superwake domain left");
        }
        history.push_back({t+h,z});
    }
};

Three read_list(const char* s){
    Three out{};std::stringstream is(s);std::string word;
    for(int i=0;i<3;i++){if(!std::getline(is,word,','))throw std::runtime_error("three numbers required");out[i]=std::stod(word);}
    return out;
}
void known(){
    State z{{0,-4,-7},{3,3,3}};Run r{{1,-1,1},{{0,z}},2};
    auto a=r.root(0,-1,0,-4,z);auto b=r.root(0,1,0,-4,z);
    if(a[0]!=1||b[0]!=2)throw std::runtime_error("source age");
    auto rhs=r.rate(0,z);
    double expected=1/(4*std::pow(2.,1.5))-1/std::pow(5.,1.5);
    if(std::abs(rhs.v[1]-expected)>1e-14||rhs.v[0]!=0)throw std::runtime_error("signed scalar rows");
    State affine{{3, -1,4},{3,3,3}};r.history.push_back({1,affine});
    auto past=r.root(0,1,1,-1,affine);if(past[0]!=2)throw std::runtime_error("past root");
    double D=std::sqrt((16/std::pow(4.,2./3)-4/std::pow(2.,2./3))/(1/std::pow(2.,2./3)-1/std::pow(4.,2./3)));
    State orbit{{0,-D,0},{3,3,0}};Run steady{{1,-1,0},{{0,orbit}},2};
    for(int i=0;i<128;i++)steady.step(1./32);
    if(std::abs(steady.history.back().s.v[1]-3)>1e-11)throw std::runtime_error("equilibrium");
    std::cout<<"Known axial ages, signed contributions, affine prehistory and translating equilibrium passed.\n";
}
int main(int argc,char** argv){
    if(argc==2&&std::string(argv[1])=="--controls"){known();return 0;}
    if(argc!=7){std::cerr<<"signs positions speeds step horizon stride\n";return 2;}
    State initial{read_list(argv[2]),read_list(argv[3])};
    Run r{read_list(argv[1]),{{0,initial}},3};
    double h=std::stod(argv[4]),T=std::stod(argv[5]);int stride=std::stoi(argv[6]);
    std::cout<<std::setprecision(17)<<"t,x0,x1,x2,v0,v1,v2\n";
    auto output=[&]{auto z=r.history.back();std::cout<<z.t;for(double v:z.s.x)std::cout<<','<<v;for(double v:z.s.v)std::cout<<','<<v;std::cout<<'\n';};
    output();try{for(int i=0;i<std::llround(T/h);i++){r.step(h);if((i+1)%stride==0)output();}}
    catch(const std::exception& e){std::cerr<<e.what()<<" at "<<r.history.back().t<<'\n';return 3;}
    std::cerr<<"min interpolated speed "<<r.lowest<<'\n';
}
