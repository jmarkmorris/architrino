// Outward-rounded finite enclosure from a supplied first-contact/leader atlas.
// All arithmetic bounds use IEC binary64 +,-,*,/,sqrt rounded outward one ulp.
// Build with -ffp-contract=off and without fast-math. Data-dependent clock
// lookups hull every overlapping full source cell; no point interpolation.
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

#include "smooth-reception-interval.hpp"

struct Cell {I t,w,H,v;};
struct Index {
    std::vector<double> prefix,suffix;
    template<class Source,class Get> void build(const Source& source,Get get){
        prefix.resize(source.size());suffix.resize(source.size());double a=-infinity,b=infinity;
        for(size_t j=0;j<source.size();++j){a=std::max(a,get(source[j]).h);prefix[j]=a;}
        for(size_t j=source.size();j-- >0;){b=std::min(b,get(source[j]).l);suffix[j]=b;}
    }
    std::pair<size_t,size_t> candidates(I value) const{
        size_t l=std::lower_bound(prefix.begin(),prefix.end(),value.l)-prefix.begin();
        size_t r=std::upper_bound(suffix.begin(),suffix.end(),value.h)-suffix.begin();
        if(l>=r)throw std::runtime_error("clock atlas has no candidate");
        return {l,r};
    }
};

struct Atlas {
    std::vector<Cell> cells;Index byTime,byW,byH;
    I tContact,wContact,vRight,tExterior,vExterior,oldE;
    I drift=I(199)/I(200),j=I(1)/I(200),offset=I(6);
    void load(const std::string& meta,const std::string& rows){
        std::ifstream f(meta);double lo,hi;
        for(auto p:{&tContact,&wContact,&vRight,&tExterior,&vExterior}){
            if(!(f>>lo>>hi))throw std::runtime_error("missing entry certificate");
            *p=input(lo,hi);
        }
        if(f>>lo>>hi){
            offset=input(lo,hi);
            if(!(f>>lo>>hi))throw std::runtime_error("missing drift enclosure");
            drift=input(lo,hi);j=I(1)-drift;
            if(offset.l<5.99||offset.h>6.01||j.l<.0049||j.h>.0501)
                throw std::runtime_error("outside proved initial-gap/drift tail neighborhood");
        }
        std::ifstream rr(rows);double a,b,c,d,e,fv,h,i;
        while(rr>>a>>b>>c>>d>>e>>fv>>h>>i)cells.push_back({input(a,b),input(c,d),input(e,fv),input(h,i)});
        if(cells.empty())throw std::runtime_error("empty source atlas");
    }
    I leaderSpeed(I t,I w)const{
        I p0=phi(t+w/j),p1=phi(t+(w-offset)/j);
        return drift+rt(I(2)*(oldE-p0+p1));
    }
    void extend(double h,double duration) {
        // A's exact autonomous energy from the W=x-t=6 entry. The old
        // smaller flight age equals tExterior exactly at this entry.
        oldE=sq(vExterior-drift)/I(2)+phi(tExterior+offset/j)-phi(tExterior);
        I w=offset;
        const int steps=std::ceil(duration/h);
        for(int k=0;k<steps;++k){
            I t=tExterior+I(k*h,(k+1)*h);
            I wt=w+I(0,1.5*h);I u=leaderSpeed(t,wt);
            if(u.l<=2.1||u.h>=2.5)throw std::runtime_error("leader extension tube escaped");
            cells.push_back({t,wt,I(2)*t+wt,u});
            w=w+I(h)*(u-I(1));
        }
        std::sort(cells.begin(),cells.end(),[](const Cell&a,const Cell&b){return a.t.l<b.t.l;});
        byTime.build(cells,[](const Cell&s){return s.t;});byW.build(cells,[](const Cell&s){return s.w;});
        byH.build(cells,[](const Cell&s){return s.H;});
    }
    Cell query(I value,int field)const{
        const auto key=[field](const Cell& c){return field==0?c.t:(field==1?c.w:c.H);};
        const Index& index=field==0?byTime:(field==1?byW:byH);
        // End levels must strictly surround each query, so every requested
        // actual increasing-clock inverse is covered by the supplied atlas.
        if(value.l<key(cells.front()).h||value.h>key(cells.back()).l)
            throw std::runtime_error("source request outside certified outer levels");
        auto [l,r]=index.candidates(value);bool found=false;Cell result{};
        for(size_t i=l;i<r;++i){
            const auto &c=cells[i];I k=key(c);if(k.h<value.l||k.l>value.h)continue;
            if(!found)result=c;
            else {result.t=hull(result.t,c.t);result.w=hull(result.w,c.w);
                result.H=hull(result.H,c.H);result.v=hull(result.v,c.v);}
            found=true;
        }
        if(!found)throw std::runtime_error("empty monotone-clock interval");
        return result;
    }
    I partners(I t,I w)const {
        if(w.l<=0)throw std::runtime_error("ancient partner leaves remote tail");
        const Cell po=query(w,1), ne=query(I(2)*t+w,2);
        I oldage=t+w/j;
        return -g(oldage)/j-g(zeroPositive(t-po.t))/(po.v-I(1))+g(zeroPositive(t-ne.t))/(I(1)+ne.v);
    }
};

struct BCell {I t,w,p,a;};
struct Validation {
    Atlas A;std::vector<BCell> early;Index Bindex;
    I birthT,birthW,rate,oldT,oldV,finalW,finalV,finalE;
    double positiveFace=0,negativeFace=0;
    double frontCut=9.375;
    double bFront=6,postMinimumSpeed=infinity,newbornGap=infinity,minimumIncomingSpeed=infinity;
    void prenew(double h){
        bFront=A.offset.h;
        I w=A.wContact,p=A.vRight-I(1);double earliest=infinity,latest=-infinity;bool done=false;
        // Stop only after the simple-root extension has passed zero for every
        // path. It is used beyond the first actual zero solely to bracket it.
        for(int k=0;k<int(8/h);++k){
            I t=A.tContact+I(k*h,(k+1)*h);
            I pt=p+I(-h,h);I wt=w+I(0,h)*pt;
            I acc=A.partners(t,wt);
            if(acc.l<=-1||acc.h>=1)throw std::runtime_error("B incoming Picard tube");
            pt=p+I(0,h)*acc;wt=w+I(0,h)*pt;
            minimumIncomingSpeed=std::min(minimumIncomingSpeed,(I(1)+pt).l);
            if(pt.l<=-1)throw std::runtime_error("B violates positive longitudinal order");
            if(A.query(t,0).v.l<=(I(1)+pt).h)
                throw std::runtime_error("cannot establish increasing gap after overtaking");
            if(t.l<=frontCut)bFront=std::max(bFront,wt.h);
            early.push_back({t,wt,pt,acc});
            I nextW=w+I(h)*p+I(.5*h*h)*acc;
            I nextP=p+I(h)*acc;
            if(pt.h>=0){
                if(!std::isfinite(earliest))earliest=t.l;
                if(acc.l<=0)throw std::runtime_error("first candidate is not upward");
                latest=t.h;
            }
            w=nextW;p=nextP;
            if(p.l>0){done=true;break;}
        }
        if(!done)throw std::runtime_error("did not bracket second birth");
        birthT={earliest,latest};
        Bindex.build(early,[](const BCell& c){return c.t;});auto q=history(birthT);
        birthW=q.w;rate=q.a;
        // First crossing is unique in the candidate interval, and before it
        // B remains behind because A's speed is greater than two there.
    }
    BCell history(I t)const {
        auto [l,r]=Bindex.candidates(t);bool found=false;BCell out{};
        for(;l<r;++l){const auto& c=early[l];if(c.t.h<t.l||c.t.l>t.h)continue;
            if(!found)out=c;else{out.w=hull(out.w,c.w);out.p=hull(out.p,c.p);out.a=hull(out.a,c.a);out.t=hull(out.t,c.t);}
            found=true;
        }
        if(!found)throw std::runtime_error("incoming B history absent");
        return out;
    }
    I jac(I q)const{
        I t=birthT-q,ans;bool have=false;
        if(t.l<=A.tContact.h){
            // Prior to contact, B only receives the ancient contracting row.
            // z=x_B-Wt decreases from the prescribed gap. Bootstrap on
            // z>=offset-.1 using f(z/j)/j <= j/z² up to contact.
            I broad=A.j/sq(A.offset-I(.1));
            I displacement=sq(A.tContact)*broad/I(2);
            if(displacement.h>=.1)throw std::runtime_error("unclosed ancient B source bound");
            I oldA=g((A.offset+I(-displacement.h,0))/A.j)/A.j;
            I span(std::max(0.,t.l),std::max(0.,std::min(A.tContact.h,t.h)));
            ans=A.j+span*oldA;have=true;
        }
        if(t.h>=early.front().t.l){
            auto cand=history({std::max(t.l,early.front().t.l),std::min(t.h,early.back().t.h)});
            I w=-cand.p;ans=have?hull(ans,w):w;have=true;
        }
        if(!have)throw std::runtime_error("unknown B source interval");
        if(q.h<.45){
            I abar=history({t.l,birthT.h}).a;
            ans=overlap(ans,q*abar);
        }
        return zeroPositive(ans);
    }
    void newborn(double h){
        const double q0=1./64;I range(0,q0);
        I abar=history({down(birthT.l-q0),birthT.h}).a;
        I zeta(.018,.065),H(.985,1.055);
        I gamma=sq(range)*abar/I(2);
        I P=A.partners(birthT+range*zeta,birthW+gamma);
        // Invariant rectangle in log(q), zeta=(t-tb)/q and H=(v-1)/q.
        I scaled=I(1)+zeta;
        I factor=rt(I(1)+sq(range*scaled));
        I num=scaled/(factor*factor*factor)+abar*P;
        I zL=abar/H-I(zeta.l),zR=abar/H-I(zeta.h);
        I hL=num/I(H.l)-I(H.l),hR=num/I(H.h)-I(H.h);
        positiveFace=std::min(zL.l,hL.l);negativeFace=std::max(zR.h,hR.h);
        if(positiveFace<=0||negativeFace>=0)throw std::runtime_error("second-birth isolating faces not inward");
        // At q=0, H=sqrt(aB) obeys H²=1+a²+a/H, a strictly increasing
        // residual on H>0. Place that exact trace and zeta=a/H inside.
        auto curvature=[&](double x){return sq(I(x))-I(1)-sq(rate)-rate/I(x);};
        if(curvature(H.l).h>=0 || curvature(H.h).l<=0 || !covers(zeta,rate/H))
            throw std::runtime_error("physical newborn trace outside isolating rectangle");
        newbornGap=std::min(newbornGap,(A.query(birthT+range*zeta,0).w-(birthW+gamma)).l);
        if(newbornGap<=0)throw std::runtime_error("ordering lost in birth germ");
        bFront=std::max(bFront,(birthW+gamma).h);
        I tau=I(q0)*zeta,Y=sq(I(q0)*H),gap=I(q0*q0)*abar/I(2);
        bool retained=false,passed=false;
        int count=std::ceil((birthT.h-q0)/h);
        for(int k=0;k<count;++k){
            I q(q0+k*h,q0+(k+1)*h);I J=jac(q);
            I yt(std::max(0.,down(Y.l/2)),up(Y.h+2*h));
            if(yt.l<=0)throw std::runtime_error("lost positive newborn speed");
            I dt=J/rt(yt);I tt=tau+I(0,h)*dt,gg=gap+I(0,h)*J;
            newbornGap=std::min(newbornGap,(A.query(birthT+tt,0).w-(birthW+gg)).l);
            if(newbornGap<=0)throw std::runtime_error("ordering lost in newborn chart");
            if((birthT+tt).l<=frontCut)bFront=std::max(bFront,(birthW+gg).h);
            I yy=I(2)*g(q+tt)+I(2)*J*A.partners(birthT+tt,birthW+gg);
            I tight=Y+I(0,h)*yy;
            if(!covers(yt,tight))throw std::runtime_error("newborn Picard tube failed");
            dt=J/rt(tight);tt=tau+I(0,h)*dt;
            if(q.h>=birthT.l && q.l<=birthT.h) {
                I te=birthT+tt,ve=I(1)+rt(tight);
                oldT=retained?hull(oldT,te):te;oldV=retained?hull(oldV,ve):ve;retained=true;
            }
            if(q.h>=birthT.h)passed=true;
            tau=tau+I(h)*dt;Y=Y+I(h)*yy;gap=gap+I(h)*J;
        }
        if(!retained||!passed)throw std::runtime_error("incomplete B affine-tail entry interval");
    }
    void post(double h,double target){
        I T=oldT,Y=sq(oldV-I(1));bool kept=false,passed=false;
        for(int k=0;k<int(28/h);++k){
            I displacement(k*h,(k+1)*h),w=A.offset+displacement;
            I yt(down(Y.l-12*h),up(Y.h+12*h));
            if(yt.l<=0)throw std::runtime_error("possible return to wake after old-tail entry");
            I dt=inverse(rt(yt));I tt=T+I(0,h)*dt;
            auto lead=A.query(tt,0);
            if(lead.w.l<=w.h)throw std::runtime_error("possible loss of superwake ordering");
            I full=A.partners(tt,w)+g(tt+displacement/A.j)/A.j;
            I dy=I(2)*full,tight=Y+I(0,h)*dy;
            if(!covers(yt,tight))throw std::runtime_error("old-tail Picard tube failed");
            dt=inverse(rt(tight));tt=T+I(0,h)*dt;
            if(tt.l<=frontCut)bFront=std::max(bFront,w.h);
            if(tt.h>=frontCut)postMinimumSpeed=std::min(postMinimumSpeed,(I(1)+rt(tight)).l);
            if(tt.l<=target && target<=tt.h){
                I vb=I(1)+rt(tight);
                finalW=kept?hull(finalW,w):w;finalV=kept?hull(finalV,vb):vb;kept=true;
            }
            T=T+I(h)*dt;Y=Y+I(h)*dy;
            if(T.l>target){passed=true;break;}
        }
        if(!kept||!passed)throw std::runtime_error("incomplete final B receiver time enclosure");
        Cell lead=A.query(I(target),0);I d=lead.w-finalW;
        I m=lead.v-I(1),p=lead.v+I(1);
        auto V=[&](I gap){return phi(gap/m)-phi(gap/p);};
        I r=rt(sq(m)+sq(d)),s=rt(sq(p)+sq(d));
        I slope=d*(p/(s*s*s)-m/(r*r*r));
        I potential=slope.l>0?hull(V(I(d.l)),V(I(d.h))):V(d);
        finalE=sq(lead.v-finalV)/I(2)+potential;
    }
};
void require(bool b,const char* message){if(!b)throw std::runtime_error(message);}
I fixedPotential(I gap,I u){return phi(gap/(u-I(1)))-phi(gap/(u+I(1)));}

void lowerDriftTail(const Validation& v,double target){
    const auto& a=v.A;
    Cell lead=a.query(I(target),0),early=a.query(I(target-14),0);
    I z=lead.w+I(target)*a.j-a.offset;
    I d=lead.w-v.finalW,p=lead.v-v.finalV;
    I limiting=a.drift+rt(I(2)*a.oldE);
    I maxFront=a.query(I(v.frontCut),0).w;
    std::cout<<"time "<<target<<" D "<<d<<" p "<<p<<" E "<<v.finalE<<" z "<<z<<" future speed "<<limiting<<"\n"<<std::flush;
    require(v.oldT.h<v.frontCut && v.bFront<early.w.l &&
            a.tExterior.h<target-14 && v.finalW.l>maxFront.h &&
            v.postMinimumSpeed>1 && v.newbornGap>0,"initial wake-front exclusion insufficient");
    I lowU=I(214)/I(100),highU=I(218)/I(100),inner=I(1)/I(2),outer=I(159)/I(10);
    I bootstrap=I(3)/I(4),minimumRate=lowU-a.drift;
    require(limiting.l>lowU.h && lead.v.h<highU.l && d.l>inner.h && d.h<outer.l &&
            p.l>-bootstrap.l && p.h<bootstrap.l && z.l>outer.h+a.j.h,"outside lower-drift speed/gap sector");
    // The leader is decreasing and its acceleration is an ancient dipole.
    // Integral_T^infty (u(t-M)-u(t)) dt = W_A(T)-W_A(T-M)-M(Uinf-1).
    // The swapped preparation order gives opposite physical ancient dipoles.
    // Their contributions to the relative acceleration add in magnitude.
    I integratedSpeedError=lead.w-early.w-I(14)*(limiting-I(1));
    require(integratedSpeedError.h>=0 && outer.h/(lowU.l-1)<14,"recent-age bound");
    I c=I(2)*a.j*a.offset;
    I response=(I(1155)/I(1000))*(inverse(sq(lowU-I(1)))+inverse(sq(lowU+I(1))));
    I partial=I(385)/I(1000)*(inverse(lowU-I(1))+inverse(lowU+I(1)));
    I integratedOld=c/(I(2)*minimumRate*sq(z-outer))+c/(I(2)*minimumRate*sq(z));
    I allowance=bootstrap*(response*integratedSpeedError+integratedOld)+
        partial*c/(I(2)*minimumRate*sq(z));
    I energy(down(v.finalE.l-allowance.h),up(v.finalE.h+allowance.h));
    std::cout<<"uniform all-time energy "<<energy<<" allowance "<<allowance<<" last 14 speed-excess integral "<<integratedSpeedError<<"\n"<<std::flush;
    require(energy.h<fixedPotential(inner,lowU).l && energy.h<fixedPotential(outer,lowU).l &&
            (energy+I(38)/I(100)).h<(sq(bootstrap)/I(2)).l &&
            energy.l>fixedPotential(I(3),highU).h,"lower-drift trapping margins not closed");
}
void controls(){
    I third=I(1)/I(3);require(covers(third*I(3),I(1)),"third enclosure");
    require(covers(rt(I(2))*rt(I(2)),I(2)),"root enclosure");
    require(covers(g(I(.5,.9)),I(2)/(I(3)*rt(I(3)))),"peak enclosure");
    require(covers(phi(I(3)),inverse(rt(I(10)))),"potential enclosure");
    std::vector<Cell> data{{I(0,.4),I(1,1.8),I(1,2.6),I(3)},
                           {I(.35,.75),I(1.7,2.5),I(2.4,4),I(3)},
                           {I(.7,1),I(2.4,3),I(3.8,5),I(3)}};
    Index index;index.build(data,[](const Cell& c){return c.w;});
    const auto p=index.candidates(I(1.75));require(p.first==0 && p.second==2,"overlapping atlas union");
    std::cout<<"known interval arithmetic and overlap cases passed\n";
}
int main(int argc,char**argv) {
    std::cout<<std::setprecision(17);
    static_assert(std::numeric_limits<double>::is_iec559,"requires IEEE-754 binary64");
    if(argc==2&&std::string(argv[1])=="--controls"){controls();return 0;}
    if(argc!=4){std::cerr<<"usage: enclosure input-meta.txt leader-source.txt dyadic-divisor\n";return 2;}
    const int div=std::stoi(argv[3]);if(div<128 || (div&(div-1)))return 2;
    Validation v;v.A.load(argv[1],argv[2]);
    const bool lowerDrift=v.A.j.l>.01;
    if(lowerDrift)v.frontCut=13.5;
    const double target=lowerDrift?22:15;
    v.A.extend(1./div,lowerDrift?26:18);
    v.prenew(1./div);
    std::cout<<"birthT "<<v.birthT<<" birthW "<<v.birthW<<" rate "<<v.rate<<"\n"<<std::flush;
    v.newborn(1./div);
    std::cout<<"faces "<<v.positiveFace<<' '<<v.negativeFace<<" oldT "<<v.oldT<<" oldV "<<v.oldV<<"\n"<<std::flush;
    v.post(1./div,target);
    if(lowerDrift){lowerDriftTail(v,target);return 0;}
    auto L=v.A.query(I(15),0);
    const I w4=v.A.query(I(4),0).w,w7=v.A.query(I(7),0).w,w9375=v.A.query(I(9.375),0).w;
    const I d=L.w-v.finalW,p=L.v-v.finalV,z7=w7+I(7)*v.A.j-v.A.offset,z15=L.w+I(15)*v.A.j-v.A.offset;
    const I limiting=v.A.drift+rt(I(2)*v.A.oldE);
    std::cout<<"time 15 leadW "<<L.w<<" leadV "<<L.v<<" trailerW "<<v.finalW<<" trailerV "<<v.finalV<<" E "<<v.finalE<<"\n"<<std::flush;
    require(w4.h<7 && w7.l>9 && w9375.h<13 && v.bFront<7 && v.oldT.h<9.375,
            "early causal-front entrance");
    require(v.newbornGap>0 && v.postMinimumSpeed>1 && limiting.l>2.15 && z7.l>3.4 && z15.l>12.85,
            "late causal sector and speed entrance");
    require(v.finalW.l>14 && L.v.l>2.16 && L.v.h<2.18 && d.l>.8 && d.h<9 &&
            p.l>-.65 && p.h<.65 && limiting.l>2.16,"outside tightened speed and root entrance");
    // Bootstrap to 9.25 with leader speed greater than 2.16, so that the
    // longest recent flight is still shorter than 8. The input-specific z
    // margins preserve the ancient dipole cancellation at both receivers.
    const I outer=I(37)/I(4),bootstrap=I(65)/I(100),rate=I(115)/I(100);
    const I sample=I(99)/I(100)*I(488)/I(1000);
    const I driftEnergy=bootstrap*(sample/(I(2)*rate*sq(z7))+
        (I(122)/I(1000))/(I(2)*rate*sq(z15-outer)))+
        I(46)/I(100)*I(61)/I(1000)/(I(2)*rate*sq(z15));
    const I allowed( down(v.finalE.l-driftEnergy.h),up(v.finalE.h+driftEnergy.h));
    I lowU=I(216)/I(100),highU=I(218)/I(100),inner=I(8)/I(10);
    require(allowed.h<fixedPotential(inner,lowU).l && allowed.h<fixedPotential(outer,lowU).l &&
            (allowed+I(368)/I(1000)).h<(sq(bootstrap)/I(2)).l &&
            allowed.l>fixedPotential(I(3),highU).h,"energy outside all-time trapping margins");
    std::cout<<"uniform all-time energy allowance "<<driftEnergy<<" and energy envelope "<<allowed<<"\n";
    std::cout<<"leader W(4) "<<w4<<" W(7) "<<w7<<" W(9.375) "<<w9375<<" trailer front through 9.375 "<<v.bFront
             <<" B minimum speed after 9.375 "<<v.postMinimumSpeed<<" newborn minimum gap "<<v.newbornGap
             <<" B incoming minimum longitudinal speed "<<v.minimumIncomingSpeed
             <<" leader old z(7) "<<z7<<" leader old z(15) "<<z15<<" D(15) "<<d<<" p(15) "<<p
             <<" leader limiting speed "<<limiting<<"\n";
}
