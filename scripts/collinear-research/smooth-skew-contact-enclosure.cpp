// Outward enclosure of the first mirror contact lobe under the smooth variant.
// The independent variable is emission time s, reception time is s+d, and
// B=(1-v(s+d))^2. Every time step and every source interpolation rounds outward.
#include "smooth-reception-interval.hpp"
#include <iomanip>
#include <iostream>
#include <string>
#include <vector>

struct Source { I v,a; };
struct Slab { I t0,t1,v0,allv,a; };
struct State { std::string status; I source,reception,speed,flight; };
I fprime(I d) { I u=I(1)+sq(d);return (I(1)-I(2)*sq(d))/(u*u*rt(u)); }

class ContactLobe {
    I launch;
    double step;
    bool ballistic;
    std::vector<Slab> past;

    Source lookup(I time,I currentT,I currentV,I futureV,I futureA) const {
        bool seen=false;
        Source out;
        auto merge=[&](I v,I a) {
            if(seen) {out={hull(out.v,v),hull(out.a,a)};}
            else {out={v,a};seen=true;}
        };
        size_t first=std::lower_bound(past.begin(),past.end(),time.l,
            [](const Slab& k,double t){return k.t1.h<t;})-past.begin();
        for(size_t j=first;j<past.size() && past[j].t0.l<=time.h;j++) {
            auto& k=past[j];
            auto elapsed=zeroPositive(time-k.t0);
            auto v=overlap(k.allv,k.v0+k.a*elapsed);
            merge(v,k.a);
        }
        if(time.h>=currentT.l) {
            auto elapsed=zeroPositive(time-currentT);
            merge(overlap(futureV,currentV+futureA*elapsed),futureA);
        }
        if(!seen)throw std::runtime_error("uncovered emission clock");
        return out;
    }
public:
    ContactLobe(I p,double h,bool free=false):launch(p),step(h),ballistic(free) {}
    State run(double horizon,double captureTolerance) {
        I d(0),B=sq(I(1)-launch),h(step),span(0,step);
        double s=0;
        bool nearWake=false;
        I wakeS,wakeT,wakeD;
        while(s<horizon) {
            I start(s),end(s+step);
            if(end.l-s!=step)throw std::runtime_error("non-dyadic emission clock");
            I t0=start+d,v0=I(1)-rt(B);
            if(v0.l>0 && !ballistic && (sq(v0)-phi(d)).l>0.00010000000000001)
                return {"escape",start,t0,v0,d};
            I Btube=B+I(0,up(.771*step)),vTube=I(1)-rt(Btube);
            if(vTube.l<=-1 && end.h>=t0.l)throw std::runtime_error("possible self-birth and overlapping source slab");
            if(nearWake && end.h>=wakeT.l)throw std::runtime_error("first wake may have entered the source history");
            // The next subwake slab has nonincreasing physical speed and
            // 2 f(d)<=.77. Its source can never be younger than the receiver.
            I allVel(vTube.l,launch.h);
            I genericAccel;
            if(!ballistic && end.h>=t0.l)genericAccel=I(-.385,0)/(I(1)+allVel);
            auto vs=lookup({s,end.h},t0,v0,vTube,genericAccel);
            auto vs0=lookup(start,t0,v0,vTube,genericAccel);
            I clock=(I(1)+vs.v)/rt(Btube);
            if(clock.l<=0)throw std::runtime_error("receiver clock lost orientation");
            I dPrime=clock-I(1),dTube=d+span*dPrime;
            if(s>0 && v0.h<0) {
                I margin=I(1)-(I(1)+I(vs0.v.h))/rt(B);
                if(margin.l>0 && d.l>0) {
                    I upperB=B+sq(d)/margin;
                    I finalB(B.l,upperB.h);
                    if(finalB.h<4 && (sq(d)/margin).h<captureTolerance) {
                        I maxSlope=I(2)-I(2)/rt(upperB);
                        I geom=rt(I(1)+sq(d));
                        I area=I(2)*sq(d)/(geom*(I(1)+geom));
                        finalB=overlap(finalB,B+area/I(margin.l,maxSlope.h));
                        return {"return",{s,(start+d/margin).h},{t0.l,(start+d/margin).h},
                                rt(finalB)-I(1),d};
                    }
                }
            }
            if(dTube.l<0 && !(s==0&&dPrime.l>0))
                throw std::runtime_error("overlapping contact before terminal bound");
            dTube=zeroPositive(dTube);
            I f=ballistic?I(0):g(dTube),bp=I(2)*f;
            I newBT=overlap(Btube,B+span*bp);
            I tightenedClock=(I(1)+vs.v)/rt(newBT);
            I dpp=vs.a/rt(newBT)-(I(1)+vs.v)*f/(newBT*rt(newBT));
            I bpp=ballistic?I(0):I(2)*fprime(dTube)*(tightenedClock-I(1));
            I newD=d+h*((I(1)+vs0.v)/rt(B)-I(1))+sq(h)*I(.5)*dpp;
            I f0=ballistic?I(0):g(d);
            I newB=overlap(B+h*bp,B+I(2)*h*f0+sq(h)*I(.5)*bpp);
            I newT=end+newD;
            if(!past.empty()) {
                // True physical times strictly increase. Monotonize both
                // interval endpoints so lookup's two searches cover every slab.
                newT.l=std::max(newT.l,past.back().t1.l);
                newT.h=std::max(newT.h,past.back().t1.h);
                t0=past.back().t1;
            }
            I physicalAccel=-f/(I(1)+vs.v);
            past.push_back({t0,newT,v0,I((I(1)-rt(newB)).l,v0.h),physicalAccel});
            if(newB.h>=4) {
                if(dTube.l<=0)throw std::runtime_error("first wake and contact may coincide");
                I sourceRange(s,end.h),receptionRange(t0.l,newT.h);
                if(nearWake) {
                    wakeS=hull(wakeS,sourceRange);wakeT=hull(wakeT,receptionRange);wakeD=hull(wakeD,dTube);
                }else {
                    wakeS=sourceRange;wakeT=receptionRange;wakeD=dTube;nearWake=true;
                }
                if(newB.l>=4)return {"wake",wakeS,wakeT,I(-1),wakeD};
            }
            if(newD.l<=0)throw std::runtime_error("nonpositive endpoint");
            d=newD;B=newB;s=end.h;
        }
        return {"horizon",I(s),I(s)+d,I(1)-rt(B),d};
    }
};

struct Aggregate { State all; size_t boxes=1; };
Aggregate tiled(I launch,double step,double horizon,double terminal,double maxWidth,int depth=0) {
    if(depth>32)throw std::runtime_error("launch partition limit");
    if(launch.width()<=maxWidth) {
        try{return {ContactLobe(launch,step).run(horizon,terminal),1};}
        catch(const std::runtime_error&){if(launch.width()<1e-9)throw;}
    }
    double mid=launch.l+(launch.h-launch.l)/2;
    if(!(launch.l<mid && mid<launch.h))throw std::runtime_error("unsplittable launch");
    auto l=tiled(I(launch.l,mid),step,horizon,terminal,maxWidth,depth+1);
    auto r=tiled(I(mid,launch.h),step,horizon,terminal,maxWidth,depth+1);
    if(l.all.status!=r.all.status)throw std::runtime_error("launch range has incompatible terminal classifications");
    return {{l.all.status,hull(l.all.source,r.all.source),hull(l.all.reception,r.all.reception),
             hull(l.all.speed,r.all.speed),hull(l.all.flight,r.all.flight)},l.boxes+r.boxes};
}

int main(int argc,char** argv) {
    try{
        std::cout<<std::setprecision(17);
        if(argc==2 && std::string(argv[1])=="--controls") {
            auto c=ContactLobe(I(.25),1./1024,true).run(2,1e-12);
            I exact=I(4)/I(3);
            if(!covers(c.flight,exact)||!covers(c.speed,I(.25)))throw std::runtime_error("analytic affine control failed");
            auto a=ContactLobe(I(.25),1./1024).run(1./1024,1e-12);
            // Exact newborn estimates: v(t)<=p, B'>=0, and D'<=2p/(1-p).
            if(a.speed.h>.250001 || a.flight.h>(2./3)/1024+1e-9 || a.flight.l<=0)
                throw std::runtime_error("contact Taylor bound failed");
            auto param=tiled(I(.125,.1875),1./1024,0,1e-7,.01);
            if(param.boxes!=8||!covers(param.all.speed,I(.125,.1875))||param.all.status!="horizon")
                throw std::runtime_error("parameter partition coverage failed");
            std::cout<<"exact zero-acceleration flight "<<c.flight<<" expected "<<exact
                     <<" and newborn causal speed "<<a.speed<<" passed\n";
            return 0;
        }
        if(argc!=7&&argc!=8){std::cerr<<"pLow pHigh divisor maxSource tolerance maxLobes [maxLaunchWidth]\n";return 2;}
        I p=input(std::stod(argv[1]),std::stod(argv[2]));
        for(int j=0;j<std::stoi(argv[6]);++j){
            auto a=tiled(p,1./std::stod(argv[3]),std::stod(argv[4]),std::stod(argv[5]),
                         argc==8?std::stod(argv[7]):1.);
            auto c=a.all;
            std::cout<<j<<" launch "<<p<<" "<<c.status<<" source "<<c.source<<" reception "<<c.reception
                     <<" speed "<<c.speed<<" flight "<<c.flight<<" boxes "<<a.boxes<<std::endl;
            if(c.status!="return")break;
            p=c.speed;
        }
        return 0;
    }catch(std::exception const&e){std::cerr<<e.what()<<"\n";return 1;}
}
