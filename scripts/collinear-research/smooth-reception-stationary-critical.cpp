// Outward enclosure of first approach from a stationary mirror history.
// s is partner emission time, T reception time, B=(1-v(T))^2. A strictly
// positive receiving coordinate X rules out coincidence before the wake.
#include <algorithm>
#include <cmath>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

struct Interval {double lo,hi;};
const double inf=std::numeric_limits<double>::infinity();
double lower(double x){return std::nextafter(x,-inf);}
double upper(double x){return std::nextafter(x,inf);}
Interval point(double x){return {x,x};}
Interval add(Interval a,Interval b){return {lower(a.lo+b.lo),upper(a.hi+b.hi)};}
Interval sub(Interval a,Interval b){return {lower(a.lo-b.hi),upper(a.hi-b.lo)};}
Interval mul(Interval a,Interval b){
    double p[]={a.lo*b.lo,a.lo*b.hi,a.hi*b.lo,a.hi*b.hi};
    return {lower(*std::min_element(p,p+4)),upper(*std::max_element(p,p+4))};
}
Interval root(Interval a){
    if(a.lo<=0)throw std::runtime_error("nonpositive squared clock factor");
    return {lower(std::sqrt(a.lo)),upper(std::sqrt(a.hi))};
}
Interval divi(Interval a,Interval b){
    if(b.lo<=0)throw std::runtime_error("nonpositive clock factor");
    return mul(a,{lower(1/b.hi),upper(1/b.lo)});
}
Interval unboundedKernel(Interval d){
    Interval s=root(add(point(1),mul(d,d)));
    return divi(d,mul(s,mul(s,s)));
}
Interval kernel(Interval d){
    if(d.lo<0)throw std::runtime_error("wrong-direction simple root");
    auto a=unboundedKernel(point(d.lo)),b=unboundedKernel(point(d.hi));
    if(d.hi<.7071067811865474)return {a.lo,b.hi};
    if(d.lo>.7071067811865477)return {b.lo,a.hi};
    return {std::min(a.lo,b.lo),.385};
}
bool contains(Interval a,Interval b){return a.lo<=b.lo && b.hi<=a.hi;}
std::ostream& operator<<(std::ostream& out,Interval a){return out<<'['<<a.lo<<','<<a.hi<<']';}

struct Slab{Interval t,v;};
struct Result { std::string kind;Interval t,x,b,contactB;double source;};
class Approach{
    double amplitude,h;
    bool ballistic;
    std::vector<Slab> past;
    size_t earliest=0;
    Interval sourceSpeed(double s,double e){
        if(e<=0)return point(0);
        if(s<0)throw std::runtime_error("zero emission level must be a grid boundary");
        if(past.empty()||past.back().t.lo<e)
            throw std::runtime_error("emission escaped already enclosed history");
        while(earliest<past.size() && past[earliest].t.hi<s)++earliest;
        double lo=0.,hi=-inf;
        for(size_t k=earliest;k<past.size() && past[k].t.lo<=e;++k){
            lo=std::min(lo,past[k].v.lo);hi=std::max(hi,past[k].v.hi);
        }
        if(lo<=-1||hi==-inf)throw std::runtime_error("source crossing not isolated");
        return {lo,hi};
    }
public:
    Approach(double a,int divisor,bool free=false):amplitude(a),h(1./divisor),ballistic(free){}
    Result run(double maxSource,bool expectEvent=true){
        double s=-2*amplitude;
        Interval T=point(0),B=point(1),X=point(amplitude),window{0,h},step=point(h);
        Interval candidateTime{inf,-inf},candidateX{inf,-inf},candidateB{inf,-inf};
        bool earlierContactPossible=false;
        const auto merge=[](Interval& dst,Interval a){dst.lo=std::min(dst.lo,a.lo);dst.hi=std::max(dst.hi,a.hi);};
        const auto count=static_cast<size_t>(std::ceil((maxSource-s)/h));
        for(size_t i=0;i<count;++i){
            // On a strictly inward approach source velocity stays nonpositive.
            // d'=T'-1 <= 1/sqrt(B)-1. If B>1, integrate 2 f(d)<=2d
            // down to contact to bound every remaining increment in B.
            if(expectEvent && i%8==0 && B.lo>1){
                Interval flight=sub(T,point(s));
                auto m=sub(point(1),divi(point(1),root(B)));
                if(flight.lo>0 && m.lo>0){
                    auto upperB=add(B,divi(mul(flight,flight),m));
                    if(upperB.hi<4){
                        auto tmax=add(point(s),divi(flight,m));
                        return {"contact-bound",{T.lo,tmax.hi},point(0),{B.lo,upperB.hi},upperB,s};
                    }
                }
            }
            const double e=s+h;
            if(e-s!=h)throw std::runtime_error("expected exact dyadic source step");
            const auto source=sourceSpeed(s,e);
            auto sourceFactor=add(point(1),source);
            Interval timeTube=add(T,{0,upper(1.001*h)});
            Interval bTube=add(B,{0,upper(.771*h)});
            auto bRoot=root(bTube),vt=sub(point(1),bRoot);
            auto clock=divi(sourceFactor,bRoot);
            if(clock.lo<=0||clock.hi>=1.001)throw std::runtime_error("unclosed time tube");
            timeTube=add(T,mul(window,clock));
            Interval flight=sub(timeTube,{s,e});
            auto derivB=ballistic?point(0):mul(point(2),kernel(flight));
            if(derivB.lo<0 || derivB.hi>.771)throw std::runtime_error("unclosed B tube");
            auto tightB=add(B,mul(window,derivB));vt=sub(point(1),root(tightB));
            clock=divi(sourceFactor,root(tightB));
            auto dx=mul(vt,clock),xTube=add(X,mul(window,dx));
            if(!past.empty() && (past.back().t.lo>timeTube.lo||past.back().t.hi>timeTube.hi))
                throw std::runtime_error("nonmonotone interval time atlas");
            past.push_back({timeTube,vt});
            if(tightB.hi>=4){
                if(earlierContactPossible || xTube.lo<=0)throw std::runtime_error("near-simultaneous unresolved event");
                merge(candidateTime,timeTube);merge(candidateX,xTube);merge(candidateB,tightB);
            }
            if(xTube.lo<=0){
                earlierContactPossible=true;
                if(tightB.hi>=4)throw std::runtime_error("unresolved first-event order");
                merge(candidateTime,timeTube);merge(candidateX,xTube);merge(candidateB,tightB);
            }
            T=add(T,mul(step,clock));B=add(B,mul(step,derivB));X=add(X,mul(step,dx));s=e;
            if(B.lo>4)return {"wake",candidateTime,candidateX,candidateB,point(0),s};
            if(X.hi<0)return {"contact",candidateTime,candidateX,candidateB,candidateB,s};
        }
        if(expectEvent)throw std::runtime_error("no event reached");
        return {"control",T,X,B,point(0),s};
    }
};
void controls(){
    auto free=Approach(1,512,true).run(1,false);
    if(!contains(free.t,point(3)) || !contains(free.x,point(1)) || !contains(free.b,point(1)))
        throw std::runtime_error("affine reference control");
    auto old=Approach(1,2048).run(-1,false);
    auto source=point(old.source),d=sub(old.t,source),v=sub(point(1),root(old.b));
    auto pot=[](Interval x){return divi(point(1),root(add(point(1),mul(x,x))));};
    auto energy=sub(mul(point(.5),mul(v,v)),pot(d)),known=sub(point(0),pot(point(2)));
    if(energy.lo>known.hi||energy.hi<known.lo)throw std::runtime_error("stationary-source first integral");
    const auto small=Approach(.125,4096).run(2);
    if(small.kind!="contact-bound" || small.b.hi>=4)throw std::runtime_error("small release contact control");
    std::cout<<"affine entire-history, stationary-emitter energy and small-contact controls passed "<<energy<<" "<<known<<"\n";
}
int main(int argc,char**argv){
    std::cout<<std::setprecision(17);
    if(argc==2&&std::string(argv[1])=="--controls"){controls();return 0;}
    if(argc!=3)return 2;
    const double a=std::stod(argv[1]);const int divisor=std::stoi(argv[2]);
    if(divisor<64||(divisor&(divisor-1))||a<=0||2*a*divisor!=std::round(2*a*divisor))return 2;
    const auto r=Approach(a,divisor).run(40);
    std::cout<<"first "<<r.kind<<" amplitude "<<a<<" divisor "<<divisor<<" t "<<r.t<<" X "<<r.x<<" B "<<r.b<<" end_s "<<r.source<<"\n";
}
