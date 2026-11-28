// Directed-interval regular prefix of a stationary collinear three-member release.
// The source clock T-nX is inverted on every overlapping monotone past slab.
#include "smooth-reception-interval-history.hpp"
#include <iomanip>
#include <iostream>
#include <string>
#include <vector>

using Triple=std::array<I,3>;
struct Ternary{
    std::array<int,3> sign{1,1,-1};
    std::array<History3,3> history{History3(0),History3(.1875),History3(5.9375)};
    Triple x{I(0),I(.1875),I(5.9375)},v{};
    I birthT,birthX,birthA,birthW; bool candidate=false,born=false;
    double minGap=infinity,earliestPartnerMargin=infinity;
    Evaluation3 field(int i,I t,I pos,I vel,bool slopes=true)const{
        Evaluation3 out{};
        for(int j=0;j<3;++j){
            if(j==i)continue;
            const int normal=i>j?1:-1;
            const I n(normal);
            auto q=history[j].invert(normal,t-n*pos);
            I age=t-q.t,J=I(1)-n*q.v;
            if(age.l<=0 || J.l<=0)throw std::runtime_error("nonordinary partner in regular component");
            I f=g(age),factor(sign[i]*sign[j]*normal);
            out.a=out.a+factor*f/J;
            if(slopes){
                I ds=(I(1)-n*vel)/J;
                out.jerk=out.jerk+factor*(kernelPrime(age)*(I(1)-ds)+f*n*q.a*ds/J)/J;
            }
            if(born && i!=1 && j==1 && q.t.h>=birthT.l)
                throw std::runtime_error("fictitious postbirth source would be queried");
        }
        return out;
    }
    void step(double t,double h){
        I window(0,h),tt(t,t+h);Triple Xnext,Vnext,xt,vt,at;
        for(int i=0;i<3;++i){
            I speed=v[i]+I(-3*h,3*h),pos=x[i]+window*speed;
            auto wide=field(i,tt,pos,speed);
            if(wide.a.l<=-3||wide.a.h>=3)throw std::runtime_error("Picard acceleration inclusion failed");
            vt[i]=v[i]+window*wide.a;
            xt[i]=x[i]+window*vt[i];
            auto local=field(i,I(t),x[i],v[i]);
            wide=field(i,tt,xt[i],vt[i]);at[i]=wide.a;
            I received=I(h)*local.a+I(h*h/2)*wide.jerk;
            Vnext[i]=v[i]+received;
            Xnext[i]=x[i]+I(h)*v[i]+I(h*h/2)*local.a+(I(h*h*h)/I(6))*wide.jerk;
            if(i!=1 && (vt[i].l<=-1||vt[i].h>=1))throw std::runtime_error("different first wake reached");
        }
        for(int i=0;i<2;++i){
            double gap=(xt[i+1]-xt[i]).l;minGap=std::min(minGap,gap);
            if(gap<=0)throw std::runtime_error("early contact order unresolved");
        }
        if(!born && vt[1].h>=1){
            if(at[1].l<=0)throw std::runtime_error("first birth not transversely upward");
            I dt=(I(1)-v[1])/at[1];
            if(dt.h>=0 && dt.l<=h){
                dt=overlap(dt,window);
                I T=I(t)+dt,W=x[1]-I(t)+dt*(vt[1]-I(1)),X=T+W;
                if(candidate){birthT=hull(birthT,T);birthX=hull(birthX,X);birthA=hull(birthA,at[1]);birthW=hull(birthW,W);}
                else{birthT=T;birthX=X;birthA=at[1];birthW=W;candidate=true;}
            }
        }
        for(int i=0;i<3;++i)
            history[i].append({t,h,x[i],v[i],xt[i],vt[i],at[i]},Xnext[i]);
        x=Xnext;v=Vnext;
        if(!born&&v[1].l>1){
            if(!candidate)throw std::runtime_error("lost first birth bracket");
            born=true;
        }
    }
    void run(int divisor,double stop){
        const double h=1./divisor;
        for(int k=0;k<int(stop*divisor);++k)step(k*h,h);
        if(!born)throw std::runtime_error("birth not completed within regular prefix");
        std::cout<<"first birth time "<<birthT<<" x "<<birthX<<" incoming acceleration "<<birthA<<" gap floor "<<minGap<<"\n";
    }
};
I foldDerivative(I qc,I jac,I ratio,I oldAge,I youngAge,I regular,I velocity){
    return qc*(jac*regular-g(oldAge)-ratio*signedKernel(youngAge))/(I(1)-velocity);
}
// Both keys are increasing along a negative-superwake emitter. For the
// backward normal use -(t+x), and for the forward normal use t-x.
struct InwardAtlas{
    const std::vector<YoungCell>& cells;
    std::array<std::vector<double>,2> hi,lo;
    std::vector<Source> blocks,large;
    explicit InwardAtlas(const std::vector<YoungCell>& data):cells(data){
        for(int n:{1,-1}){
            size_t k=n==1?0:1;hi[k].resize(cells.size());lo[k].resize(cells.size());
            double upper=-infinity,lower=infinity;
            for(size_t i=0;i<cells.size();++i){
                auto& c=cells[i];I key=n==1?I(2)*c.t-c.w:-c.w;
                upper=std::max(upper,key.h);hi[k][i]=upper;
            }
            for(size_t i=cells.size();i-->0;){
                auto& c=cells[i];I key=n==1?I(2)*c.t-c.w:-c.w;
                lower=std::min(lower,key.l);lo[k][i]=lower;
            }
        }
        for(size_t i=0;i<cells.size();++i){
            if(i%32==0)blocks.emplace_back();if(i%1024==0)large.emplace_back();
            auto& c=cells[i];blocks.back().include(c.t,c.v,c.acc);large.back().include(c.t,c.v,c.acc);
        }
    }
    Source invert(int n,I level)const{
        int k=n==1?0:1;I key=n==1?level:-level;
        if(key.l<lo[k].front()||key.h>(n==1?I(2)*cells.back().t-cells.back().w:-cells.back().w).l)
            throw std::runtime_error("inward emitter level outside proved atlas");
        size_t i=std::lower_bound(hi[k].begin(),hi[k].end(),key.l)-hi[k].begin();
        size_t stop=std::upper_bound(lo[k].begin(),lo[k].end(),key.h)-lo[k].begin();
        Source found;
        while(i<stop){
            if(i%1024==0&&stop-i>=1024){auto& b=large[i/1024];found.include(b.t,b.v,b.a);i+=1024;continue;}
            if(i%32==0&&stop-i>=32){auto& b=blocks[i/32];found.include(b.t,b.v,b.a);i+=32;continue;}
            auto& c=cells[i++];
            I base=n==1?I(2)*c.leftT-c.leftW:-c.leftW;
            I slope=n==1?I(1)-c.v:-I(1)-c.v;
            if(slope.l<=0){found.include(c.t,c.v,c.acc);continue;}
            I dt=(key-base)/slope;
            if(dt.h<0)continue;
            dt=zeroPositive(dt);I t=c.leftT+dt,v=c.leftV+dt*c.acc;
            if(t.l>c.t.h||t.h<c.t.l||v.l>c.v.h||v.h<c.v.l)continue;
            found.include(overlap(t,c.t),overlap(v,c.v),c.acc);
        }
        if(!found.found)throw std::runtime_error("no inward emitter candidates");
        return found;
    }
    std::pair<I,I> state(I requested)const{
        I H,V;bool found=false;
        for(const auto& c:cells){
            if(c.t.h<requested.l||c.t.l>requested.h)continue;
            I delta=requested-c.leftT;if(delta.h<0)continue;
            delta=zeroPositive(delta);
            I hr=c.leftW+delta*(I(1)+c.v),vr=c.leftV+delta*c.acc;
            if(hr.l>c.w.h||hr.h<c.w.l||vr.l>c.v.h||vr.h<c.v.l)continue;
            hr=overlap(hr,c.w);vr=overlap(vr,c.v);
            H=found?hull(H,hr):hr;V=found?hull(V,vr):vr;found=true;
        }
        if(!found)throw std::runtime_error("no inward state for fixed receiver time");
        return {H,V};
    }
};
struct FirstWake3{
    const Ternary& r;
    std::vector<YoungCell> young;
    std::vector<YoungCell> emitter;
    I contactQ,contactT,contactV2,contactGamma,tailT,tailV;
    I germRate,germZeta{.10,.24},germH{1.,1.2};
    I frontCut,allOldTime,allOldEnergy;
    double maxPartnerAge=0;
    explicit FirstWake3(const Ternary& base):r(base){}
    I jac(I q)const{
        auto s=r.history[1].time(r.birthT-q);
        I j=I(1)-s.v;
        if(q.h<.2){
            I rates=r.history[1].time(I(down(r.birthT.l-q.h),r.birthT.h)).a;
            j=overlap(j,q*rates);
        }
        return zeroPositive(j);
    }
    I external(I t,I w,int normal2)const{
        // x1=t+w. The forward clock of receiver 1 is exactly -w.
        auto s0=r.history[0].invert(1,-w);
        auto s2=r.history[2].invert(normal2,normal2==1?-w:I(2)*t+w);
        return g(t-s0.t)/(I(1)-s0.v)-I(normal2)*signedKernel(t-s2.t)/(I(1)-I(normal2)*s2.v);
    }
    I externalDerivative(I t,I w,I dt,I dw,int normal2)const{
        I result(0);
        for(int j:{0,2}){
            int normal=j==0?1:normal2;I n(normal);
            I key=normal==1?-w:I(2)*t+w;
            auto s=r.history[j].invert(normal,key);I den=I(1)-n*s.v;
            I ds=((I(1)-n)*dt-n*dw)/den,age=t-s.t;
            result=result+I(j==0?normal:-normal)*
                (kernelPrime(age)*(dt-ds)+signedKernel(age)*n*s.a*ds/den)/den;
        }
        return result;
    }
    void newborn(int divisor){
        double h=1./divisor,q0=1./16384;
        I span(0,q0),abar=r.history[1].time(I(down(r.birthT.l-q0),r.birthT.h)).a;
        germRate=abar;
        I gamma0=sq(span)*abar/I(2);
        I P=external(r.birthT+span*germZeta,r.birthW+gamma0,-1);
        I stretch=I(1)+germZeta,factor=rt(I(1)+sq(span*stretch));
        I num=stretch/(factor*factor*factor)+abar*P;
        auto trace=[&](double v){return sq(I(v))-I(1)-sq(r.birthA)-r.birthA/I(v);};
        if((abar/germH).l<=germZeta.l||(abar/germH).h>=germZeta.h||
           (num/I(germH.l)-I(germH.l)).l<=0||(num/I(germH.h)-I(germH.h)).h>=0||
           trace(germH.l).h>=0||trace(germH.h).l<=0||!covers(germZeta,r.birthA/germH))
            throw std::runtime_error("first newborn chart has no inward trace box");
        // The exact integrated equations for tau/q and Y/q² take weighted
        // averages of these right sides over [0,q]. Contract the invariant
        // box before launching the ordinary q integration.
        for(int step=0;step<8;++step){
            germZeta=overlap(germZeta,abar/germH);
            I scale=I(1)+germZeta,rad=rt(I(1)+sq(span*scale));
            germH=overlap(germH,rt(scale/(rad*rad*rad)+abar*P));
        }
        I tau=I(q0)*germZeta,Y=sq(I(q0)*germH),gamma=I(q0*q0)*abar/I(2);
        I initialP=span*germH;
        YoungCell germ{span,r.birthT+span*germZeta,r.birthW+gamma0,I(1)+initialP,span*abar,
                       initialP,gamma0,span*germZeta,P+stretch/(abar*factor*factor*factor)};
        germ.leftT=r.birthT;germ.leftW=r.birthW;germ.leftV=I(1);
        young.push_back(germ);emitter.push_back(germ);
        bool contact=false,foundTail=false,passedContact=false;
        for(double qLeft=q0;qLeft<r.birthT.h;qLeft+=h){
            h=std::min(1./divisor,std::ldexp(1.,std::ilogb(qLeft)-10));
            I q(qLeft,qLeft+h),j=jac(q);
            I yTube(down(Y.l/2),up(Y.h+8*h));
            if(yTube.l<=0)throw std::runtime_error("newborn speed lost");
            I dt=j/rt(yTube),tt=tau+I(0,h)*dt,gg=gamma+I(0,h)*j;
            I time=r.birthT+tt,w=r.birthW+gg;
            I gap;
            if(passedContact){gap=I(-1);}
            else gap=r.history[2].position(time)-(time+w);
            I ext;
            if(gap.l>0)ext=external(time,w,-1);
            else if(gap.h<0)ext=external(time,w,1);
            else ext=hull(external(time,w,-1),external(time,w,1));
            I dy=I(2)*g(q+tt)+I(2)*j*ext,yt=Y+I(0,h)*dy;
            if(!covers(yTube,yt))throw std::runtime_error("first newborn Picard inclusion failed");
            dt=j/rt(yt);tt=tau+I(0,h)*dt;time=r.birthT+tt;
            if(!passedContact && gap.l<=0){
                if(gap.h>=0){
                    I vv=r.history[2].time(time).v,baseT=r.birthT+tau;
                    if(vv.h>=1)throw std::runtime_error("crossing speed margin missing");
                    I baseGap=r.history[2].position(baseT)-(baseT+r.birthW+gamma);
                    I change=(vv-I(1))*dt-j,delta=-baseGap/change;
                    if(delta.h>=0 && delta.l<=h){
                        delta=overlap(delta,I(0,h));
                        I qc=I(q.l)+delta,Tc=baseT+delta*dt,Gc=gamma+delta*j;
                        vv=r.history[2].time(Tc).v;
                        contactQ=contact?hull(contactQ,qc):qc;contactT=contact?hull(contactT,Tc):Tc;
                        contactV2=contact?hull(contactV2,vv):vv;contactGamma=contact?hull(contactGamma,Gc):Gc;contact=true;
                    }
                }else{
                    if(!contact)throw std::runtime_error("missing contact bracket");
                    passedContact=true;
                }
            }
            I p=rt(yt);
            YoungCell cell{q,time,w,I(1)+p,j,p,gg,tt,ext+g(q+tt)/j};
            cell.leftT=r.birthT+tau;cell.leftW=r.birthW+gamma;cell.leftV=I(1)+rt(Y);
            cell.leftTau=tau;cell.leftGamma=gamma;
            young.push_back(cell);emitter.push_back(cell);
            if(q.h>=r.birthT.l && q.l<=r.birthT.h){
                I delta=overlap(r.birthT-I(q.l),I(0,h));
                I tOld=r.birthT+tau+delta*dt,vOld=I(1)+rt(Y+delta*dy);
                tailT=foundTail?hull(tailT,tOld):tOld;tailV=foundTail?hull(tailV,vOld):vOld;foundTail=true;
            }
            I qStart(q.l),j0=jac(qStart),t0=r.birthT+tau,w0=r.birthW+gamma;
            I ext0,extPrime;
            if(gap.l>0){ext0=external(t0,w0,-1);extPrime=externalDerivative(time,w,dt,j,-1);}
            else if(gap.h<0){ext0=external(t0,w0,1);extPrime=externalDerivative(time,w,dt,j,1);}
            else{
                ext0=hull(external(t0,w0,-1),external(t0,w0,1));
                extPrime=hull(externalDerivative(time,w,dt,j,-1),externalDerivative(time,w,dt,j,1));
            }
            I jPrime=r.history[1].time(r.birthT-q).a;
            I dt0=j0/rt(Y),dy0=I(2)*(g(qStart+tau)+j0*ext0);
            I ddt=jPrime/p-dt*dy/(I(2)*yt);
            I ddy=I(2)*(kernelPrime(q+tt)*(I(1)+dt)+jPrime*ext+j*extPrime);
            tau=tau+I(h)*dt0+I(h*h/2)*ddt;
            Y=Y+I(h)*dy0+I(h*h/2)*ddy;
            gamma=gamma+I(h)*j0+I(h*h/2)*jPrime;
        }
        if(!passedContact||!foundTail)throw std::runtime_error("incomplete first superwake segment");
        std::cout<<"first overtaking t "<<contactT<<" v2 "<<contactV2<<" self source q "<<contactQ<<" gamma "<<contactGamma<<" first self-old entry "<<tailT<<" v1 "<<tailV<<"\n"<<std::flush;
    }
    void afterSelfOld(int divisor,double end){
        double h=1./divisor;
        I t=tailT,Y=sq(tailV-I(1));
        for(int k=0;t.l<end;++k){
            I shift(k*h,(k+1)*h),w=I(.1875)+shift;
            if(k*h==5.75){
                allOldTime=t;I x=t+I(5.9375);
                allOldEnergy=sq(I(1)+rt(Y))/I(2)+phi(x)+phi(x-I(.1875))-phi(x-I(5.9375));
            }
            I yt(down(Y.l-6*h),up(Y.h+6*h));
            if(yt.l<=0)throw std::runtime_error("lost superwake source 1");
            I dt=inverse(rt(yt)),tt=t+I(0,h)*dt;
            I dy=I(2)*(external(tt,w,1)+g(tt+shift));
            I tight=Y+I(0,h)*dy;
            if(!covers(yt,tight))throw std::runtime_error("old-self Picard inclusion failed");
            dt=inverse(rt(tight));tt=t+I(0,h)*dt;
            I p=rt(tight);
            emitter.push_back({I(0),tt,w,I(1)+p,I(0),p,I(0),I(0),dy/I(2)});
            auto& c=emitter.back();c.leftT=t;c.leftW=I(.1875)+I(k*h);c.leftV=I(1)+rt(Y);
            I dt0=inverse(rt(Y)),w0=I(.1875)+I(k*h);
            I dy0=I(2)*(external(t,w0,1)+g(t+I(k*h)));
            I ddl=-dt*dy/(I(2)*tight);
            I ddy=I(2)*(externalDerivative(tt,w,dt,I(1),1)+kernelPrime(tt+shift)*(dt+I(1)));
            t=t+I(h)*dt0+I(h*h/2)*ddl;Y=Y+I(h)*dy0+I(h*h/2)*ddy;
        }
    }
    std::vector<double> maxH,minH;
    std::vector<Source> hblocks,hlarge;
    void indexEmitter(){
        maxH.resize(emitter.size());minH.resize(emitter.size());
        double hi=-infinity,lo=infinity;
        for(size_t i=0;i<emitter.size();++i){
            auto h=I(2)*emitter[i].t+emitter[i].w;hi=std::max(hi,h.h);maxH[i]=hi;
            if(i%32==0)hblocks.emplace_back();if(i%1024==0)hlarge.emplace_back();
            auto& c=emitter[i];hblocks.back().include(c.t,c.v,c.acc);hlarge.back().include(c.t,c.v,c.acc);
        }
        for(size_t i=emitter.size();i-- >0;){
            auto h=I(2)*emitter[i].t+emitter[i].w;lo=std::min(lo,h.l);minH[i]=lo;
        }
    }
    Source increasingH(I level)const{
        if(level.h> (I(2)*emitter.back().t+emitter.back().w).l)
            throw std::runtime_error("first-superwake H source not covered");
        Source result;
        I birthH=I(2)*r.birthT+r.birthW;
        if(level.l<=birthH.h){
            auto pre=r.history[1].invert(-1,I(level.l,std::min(level.h,birthH.h)));
            if(pre.t.l<=r.birthT.h)
                result.include(I(pre.t.l,std::min(pre.t.h,r.birthT.h)),pre.v,pre.a);
        }
        size_t i=std::lower_bound(maxH.begin(),maxH.end(),level.l)-maxH.begin();
        size_t end=std::upper_bound(minH.begin(),minH.end(),level.h)-minH.begin();
        for(;i<end;++i){
            if(i%1024==0&&end-i>=1024){auto& b=hlarge[i/1024];result.include(b.t,b.v,b.a);i+=1023;continue;}
            if(i%32==0&&end-i>=32){auto& b=hblocks[i/32];result.include(b.t,b.v,b.a);i+=31;continue;}
            const auto& c=emitter[i];auto H=I(2)*c.t+c.w;
            if(H.h<level.l||H.l>level.h)continue;
            I delta=(level-(I(2)*c.leftT+c.leftW))/(I(1)+c.v);
            if(delta.h<0)continue;
            delta=zeroPositive(delta);
            I tt=c.leftT+delta,vv=c.leftV+delta*c.acc;
            if(tt.l>c.t.h||tt.h<c.t.l||vv.l>c.v.h||vv.h<c.v.l)continue;
            result.include(overlap(tt,c.t),overlap(vv,c.v),c.acc);
        }
        if(!result.found)throw std::runtime_error("empty first-superwake H root range");
        return result;
    }
    struct FoldSource{I J,ratio,tau,gamma,p,acc;};
    FoldSource foldSource(I q)const{
        I J=jac(q),ratio,tau,gamma,speed,acc;bool found=false;
        auto it=std::lower_bound(young.begin(),young.end(),q.l,[](const auto& c,double val){return c.q.h<val;});
        for(;it!=young.end() && it->q.l<=q.h;++it){
            auto iq=overlap(q,it->q);
            I R,T,G,p;
            if(it==young.begin()){
                R=germRate/germH;T=iq*germZeta;G=sq(iq)*germRate/I(2);p=iq*germH;
            }else{
                I delta=iq-I(it->q.l),slope=it->j/it->p;
                p=overlap(it->p,it->leftV-I(1)+delta*it->acc*slope);
                R=jac(iq)/p;T=overlap(it->tau,it->leftTau+delta*slope);
                G=overlap(it->gamma,it->leftGamma+delta*it->j);
            }
            ratio=found?hull(ratio,R):R;tau=found?hull(tau,T):T;gamma=found?hull(gamma,G):G;
            speed=found?hull(speed,p):p;acc=found?hull(acc,it->acc):it->acc;found=true;
        }
        if(!found||q.l<0||q.h>young.back().q.h)throw std::runtime_error("uncovered source at first fold");
        return {J,ratio,tau,gamma,speed,acc};
    }
    I foldTime,foldSpeed,foldW;
    std::vector<YoungCell> foldHistory;
    void partnerFold(int divisor){
        indexEmitter();double h=1./divisor;
        I t=contactT,v=contactV2;
        const int count=static_cast<int>(std::floor(contactQ.l/h));
        for(int i=count;i>=0;--i){
            I q(i*h,i==count?contactQ.h:(i+1)*h);
            I step=i==count?contactQ-I(i*h):I(h);
            I window(0,step.h);
            auto f=foldSource(q);
            I vp=v+window*I(-5,5),dt=f.J/(I(1)-vp),ts=t+window*dt;
            if(vp.h>=0||vp.l<=-1)throw std::runtime_error("fold recipient left subwake sector");
            I w=r.birthW+f.gamma,position=ts+w;
            if(position.l<=0)throw std::runtime_error("first fold receiver changed sides");
            auto sp=r.history[0].invert(1,-w),sn=increasingH(I(2)*ts+w);
            if(sp.t.h>=r.birthT.l)throw std::runtime_error("reference positive-normal source extends past genuine prefix");
            I regular=-g(ts-sp.t)/(I(1)-sp.v)+signedKernel(ts-sn.t)/(I(1)+sn.v);
            I oldAge=ts-r.birthT+q,youngAge=ts-r.birthT-f.tau;
            I dv=foldDerivative(I(1),f.J,f.ratio,oldAge,youngAge,regular,vp);
            if(dv.l<=-5||dv.h>=5)throw std::runtime_error("fold Picard velocity inclusion failed");
            vp=v+window*dv;dt=f.J/(I(1)-vp);
            foldHistory.push_back({q,ts,w,vp,I(0),I(0),I(0),I(0)});
            if(q.l<=young.front().q.h){
                t=t+step*dt;v=v+step*dv;
            }else{
                I qs=i==count?contactQ:I(q.h),dtime=t,den=I(1)-vp;
                auto start=foldSource(qs);I ws=r.birthW+start.gamma;
                auto s0=r.history[0].invert(1,-ws),s1=increasingH(I(2)*dtime+ws);
                I reg0=-g(dtime-s0.t)/(I(1)-s0.v)+signedKernel(dtime-s1.t)/(I(1)+s1.v);
                I dt0=start.J/(I(1)-v),dv0=foldDerivative(I(1),start.J,start.ratio,
                    dtime-r.birthT+qs,dtime-r.birthT-start.tau,reg0,v);
                I jdot=-r.history[1].time(r.birthT-q).a;
                I rdot=(jdot+sq(f.ratio)*f.acc)/f.p;
                I j0=I(1)-sp.v,j1=I(1)+sn.v,ds0=f.J/j0,ds1=(I(2)*dt-f.J)/j1;
                I a0=(kernelPrime(ts-sp.t)*(dt-ds0)+g(ts-sp.t)*sp.a*ds0/j0)/j0;
                I a1=(kernelPrime(ts-sn.t)*(dt-ds1)-signedKernel(ts-sn.t)*sn.a*ds1/j1)/j1;
                I ndot=jdot*regular+f.J*(a1-a0)-kernelPrime(oldAge)*(dt-I(1))-
                    rdot*signedKernel(youngAge)-f.ratio*kernelPrime(youngAge)*(dt+f.ratio);
                I ddt=(jdot+dt*dv)/den,ddv=(ndot+sq(dv))/den;
                t=t+step*dt0+sq(step)*ddt/I(2);
                v=v+step*dv0+sq(step)*ddv/I(2);
            }
        }
        foldTime=t;foldSpeed=v;foldW=r.birthW;
        if(foldTime.l<=r.birthT.h||foldSpeed.l<=-1)
            throw std::runtime_error("positive-radius partner fold is not separated");
        std::cout<<"two-source partner fold t "<<foldTime<<" x "<<foldTime+foldW<<" v2 "<<foldSpeed
                 <<" emitter birth "<<r.birthT<<" positive flight "<<foldTime-r.birthT<<"\n"<<std::flush;
    }
};

struct PathCell3{I t,k,v,a;};
struct SecondSector{
    Ternary& r;FirstWake3& first;
    std::vector<PathCell3> receiver2;
    I birthT,birthH,birthA;
    double earlyZeroUpper=-infinity,minimumGap=infinity;
    SecondSector(Ternary& base,FirstWake3& f):r(base),first(f){}
    Evaluation3 rate0(I t,I x,I v)const{
        I level=t+x;
        auto s1=first.increasingH(level),s2=r.history[2].invert(-1,level);
        if(s2.t.h>=first.contactT.l)throw std::runtime_error("trailer-zero source2 is not on true initial history");
        I d1=I(1)+s1.v,d2=I(1)+s2.v,ds1=(I(1)+v)/d1,ds2=(I(1)+v)/d2;
        I j1=(kernelPrime(t-s1.t)*(I(1)-ds1)-g(t-s1.t)*s1.a*ds1/d1)/d1;
        I j2=(kernelPrime(t-s2.t)*(I(1)-ds2)-g(t-s2.t)*s2.a*ds2/d2)/d2;
        return {-g(t-s1.t)/d1+g(t-s2.t)/d2,j2-j1};
    }
    void extendZero(int divisor,double end){
        double h=1./divisor,t0=r.history[0].rows.back().start+r.history[0].rows.back().h;
        I x=r.x[0],v=r.v[0];
        int steps=std::ceil((end-t0)/h);
        for(int i=0;i<steps;++i){
            double t=t0+i*h;
            I vt=v+I(-h,h),xt=x+I(0,h)*vt;
            auto wide=rate0(I(t,t+h),xt,vt);I a=wide.a;
            if(a.l<=-1 || a.h>=1)throw std::runtime_error("trailer-zero acceleration tube failed");
            vt=v+I(0,h)*a;xt=x+I(0,h)*vt;
            if(vt.l<=-1 || vt.h>=0 || xt.h>=0)throw std::runtime_error("trailer-zero shadow changed regular sector");
            I next=x+I(h)*v+I(h*h/2)*a;
            r.history[0].append({t,h,x,v,xt,vt,a},next);
            v=v+I(h)*rate0(I(t),x,v).a+I(h*h/2)*wide.jerk;x=next;
            if(t<=first.foldTime.h)earlyZeroUpper=std::max(earlyZeroUpper,xt.h);
        }
        std::cout<<"independent receiver 0 shadow to "<<t0+steps*h<<" x "<<x<<" v "<<v<<" pre-fold max x after initial integration "<<earlyZeroUpper<<"\n"<<std::flush;
    }
    I rate2(I t,I k)const{
        // k=T-X2 is increasing before and after an inward wake.
        auto s0=r.history[0].invert(1,k),s1=first.increasingH(I(2)*t-k);
        if(t.l<=s0.t.h||t.l<=s1.t.h)throw std::runtime_error("receiver-2 regular delay not separated");
        return -g(t-s0.t)/(I(1)-s0.v)+g(t-s1.t)/(I(1)+s1.v);
    }
    I derivative2(I t,I k,I dt)const{
        auto s0=r.history[0].invert(1,k),s1=first.increasingH(I(2)*t-k);
        I j0=I(1)-s0.v,j1=I(1)+s1.v;
        I ds0=inverse(j0),ds1=(I(2)*dt-I(1))/j1;
        I a0=(kernelPrime(t-s0.t)*(dt-ds0)+g(t-s0.t)*s0.a*ds0/j0)/j0;
        I a1=(kernelPrime(t-s1.t)*(dt-ds1)-g(t-s1.t)*s1.a*ds1/j1)/j1;
        return a1-a0;
    }
    void approach(int divisor){
        double h=1./divisor;I k0=-first.foldW,t=first.foldTime,Y=sq(I(1)-first.foldSpeed);
        bool candidate=false,passed=false;
        for(int i=0;i<int(135/h);++i){
            I k=k0+I(i*h,(i+1)*h),yt(down(Y.l-4*h),up(Y.h+4*h));
            if(yt.l<=0)throw std::runtime_error("lost regular inward receiver clock");
            I dt=inverse(rt(yt)),tt=t+I(0,h)*dt,a=rate2(tt,k);
            I dy=-I(2)*a,tight=Y+I(0,h)*dy;
            if(!covers(yt,tight))throw std::runtime_error("second-birth regular Picard inclusion failed");
            dt=inverse(rt(tight));tt=t+I(0,h)*dt;
            I x=tt-k,v=I(1)-rt(tight);
            I gap=x-r.history[0].position(tt);
            minimumGap=std::min(minimumGap,gap.l);
            if(gap.l<=0 || v.h>=0)throw std::runtime_error("second approach changed ordering or direction");
            receiver2.push_back({tt,k,v,a});
            if(tight.h>=4){
                if(a.h>=0)throw std::runtime_error("second birth not transverse");
                I dk=(I(4)-Y)/dy;
                if(dk.h>=0&&dk.l<=h){
                    dk=overlap(dk,I(0,h));
                    I T=t+dk*dt,hl=I(2)*t-(k0+I(i*h))+dk*(I(2)*dt-I(1));
                    birthT=candidate?hull(birthT,T):T;birthH=candidate?hull(birthH,hl):hl;
                    birthA=candidate?hull(birthA,-a):-a;candidate=true;
                }
            }
            I dt0=inverse(rt(Y)),dy0=-I(2)*rate2(t,k0+I(i*h));
            I ddt=-dt*dy/(I(2)*tight),ddy=-I(2)*derivative2(tt,k,dt);
            t=t+I(h)*dt0+I(h*h/2)*ddt;
            Y=Y+I(h)*dy0+I(h*h/2)*ddy;
            if(Y.l>4){passed=true;break;}
        }
        if(!candidate||!passed)throw std::runtime_error("failed to enclose second inward wake");
        std::cout<<"second birth t "<<birthT<<" H "<<birthH<<" x "<<birthH-birthT<<" incoming inward acceleration "<<birthA<<" minimum prior gap "<<minimumGap<<"\n"<<std::flush;
    }
};

struct HistoryBand{
    struct Band{I t,v,a;};
    std::vector<Band> cells,blocks;
    std::vector<double> maxTime;
    static const size_t width=64;
    void add(I t,I v,I a){cells.push_back({t,v,a});}
    void finish(){
        std::sort(cells.begin(),cells.end(),[](const auto&a,const auto&b){return a.t.l<b.t.l;});
        maxTime.reserve(cells.size());double upper=-infinity;
        for(size_t i=0;i<cells.size();++i){
            const auto& c=cells[i];upper=std::max(upper,c.t.h);maxTime.push_back(upper);
            if(i%width==0)blocks.push_back(c);
            else{auto& b=blocks.back();b.t=hull(b.t,c.t);b.v=hull(b.v,c.v);b.a=hull(b.a,c.a);}
        }
    }
    Source query(I t)const{
        Source result;
        if(t.l<=0)result.include(I(t.l,std::min(0.,t.h)),I(0),I(0));
        if(t.h<0)return result;
        if(t.h>maxTime.back())throw std::runtime_error("time outside merged source history");
        size_t i=std::lower_bound(maxTime.begin(),maxTime.end(),t.l)-maxTime.begin();
        auto end=std::upper_bound(cells.begin(),cells.end(),t.h,[](double n,const auto& c){return n<c.t.l;})-cells.begin();
        while(i<static_cast<size_t>(end)){
            const Band* c;
            if(i%width==0 && i+width<=static_cast<size_t>(end)){c=&blocks[i/width];i+=width;}
            else{c=&cells[i];++i;}
            if(c->t.h>=t.l)result.include(c->t,c->v,c->a);
        }
        if(!result.found)throw std::runtime_error("no merged history source");
        return result;
    }
};
struct SecondWake3{
    SecondSector& r;HistoryBand incoming;
    std::vector<YoungCell> emitter;
    I contactQ,contactT,contactV0,contactP,contactH,tailT,tailV,oldTime,oldSpeed,oldEnergy;
    I germRate,germZeta{.002,.018},germH{.995,1.02};
    explicit SecondWake3(SecondSector& regular):r(regular){
        auto& h=r.r.history[2];
        for(auto& c:h.rows)if(c.start<=r.first.contactT.h)
            incoming.add(I(c.start,c.start+c.h),c.vt,c.acc);
        for(auto& c:r.first.foldHistory)incoming.add(c.t,c.v,I(-infinity,infinity));
        for(auto& c:r.receiver2)incoming.add(c.t,c.v,c.a);
        incoming.finish();
    }
    I jac(I q)const{
        I j=I(1)+incoming.query(r.birthT-q).v;
        if(q.h<3){
            I range(down(r.birthT.l-q.h),r.birthT.h),abar=-incoming.query(range).a;
            if(abar.l>0)j=overlap(j,q*abar);
        }
        return zeroPositive(j);
    }
    I external(I t,I H,int normal0)const{
        I key=normal0==1?I(2)*t-H:H;
        auto s0=r.r.history[0].invert(normal0,key);
        auto s1=r.first.increasingH(H);
        return I(normal0)*signedKernel(t-s0.t)/(I(1)-I(normal0)*s0.v)-g(t-s1.t)/(I(1)+s1.v);
    }
    I externalDerivative(I t,I H,I dt,I j,int normal0)const{
        I key=normal0==1?I(2)*t-H:H;auto s0=r.r.history[0].invert(normal0,key);
        auto s1=r.first.increasingH(H);I n(normal0),j0=I(1)-n*s0.v,j1=I(1)+s1.v;
        I ds0=(normal0==1?I(2)*dt+j:-j)/j0,ds1=-j/j1;
        I a0=n*(kernelPrime(t-s0.t)*(dt-ds0)+signedKernel(t-s0.t)*n*s0.a*ds0/j0)/j0;
        I a1=(kernelPrime(t-s1.t)*(dt-ds1)-g(t-s1.t)*s1.a*ds1/j1)/j1;
        return a0-a1;
    }
    void newborn(int divisor){
        double h=1./divisor,q0=1./64;
        I range(0,q0),abar=-incoming.query(I(down(r.birthT.l-q0),r.birthT.h)).a;
        germRate=abar;I gamma0=sq(range)*abar/I(2);
        I P=external(r.birthT+range*germZeta,r.birthH-gamma0,1);
        auto trace=[&](double z){return sq(I(z))-I(1)-sq(r.birthA)-r.birthA/I(z);};
        I scale=I(1)+germZeta,rad=rt(I(1)+sq(range*scale)),num=scale/(rad*rad*rad)+abar*P;
        if((abar/germH).l<=germZeta.l||(abar/germH).h>=germZeta.h||
           (num/I(germH.l)-I(germH.l)).l<=0||(num/I(germH.h)-I(germH.h)).h>=0||
           trace(germH.l).h>=0||trace(germH.h).l<=0||!covers(germZeta,r.birthA/germH))
            throw std::runtime_error("second newborn trace rectangle fails");
        for(int i=0;i<8;++i){
            germZeta=overlap(germZeta,abar/germH);
            scale=I(1)+germZeta;rad=rt(I(1)+sq(range*scale));
            germH=overlap(germH,rt(scale/(rad*rad*rad)+abar*P));
        }
        I tau=I(q0)*germZeta,Y=sq(I(q0)*germH),gamma=I(q0*q0)*abar/I(2),p0=range*germH;
        YoungCell germ{range,r.birthT+range*germZeta,r.birthH-gamma0,-I(1)-p0,range*abar,p0,gamma0,
                       range*germZeta,-P-scale/(abar*rad*rad*rad)};
        germ.leftT=r.birthT;germ.leftW=r.birthH;germ.leftV=I(-1);
        emitter.push_back(germ);
        bool contact=false,passed=false;
        for(double qLeft=q0;qLeft<r.birthT.h;qLeft+=h){
            h=std::min(1./divisor,std::ldexp(1.,std::ilogb(qLeft)-9));
            I q(qLeft,qLeft+h),j=jac(q),yt(down(Y.l/2),up(Y.h+8*h));
            if(yt.l<=0)throw std::runtime_error("lost second newborn speed");
            I dt=j/rt(yt),tt=tau+I(0,h)*dt,gg=gamma+I(0,h)*j;
            I t=r.birthT+tt,H=r.birthH-gg;
            if((r.birthT-q).h<r.first.contactT.l)H=overlap(H,r.r.history[2].clockAt(-1,r.birthT-q));
            I gap=passed?I(-1):H-r.r.history[0].clockAt(-1,t);
            I ext=gap.l>0?external(t,H,1):(gap.h<0?external(t,H,-1):hull(external(t,H,1),external(t,H,-1)));
            I dy=I(2)*(g(q+tt)+j*ext),tight=Y+I(0,h)*dy;
            if(!covers(yt,tight)){
                std::cerr<<"second newborn tube q "<<q<<" t "<<t<<" y "<<Y<<" trial "<<yt<<" image "<<tight<<" P "<<ext<<"\n";
                throw std::runtime_error("second newborn Picard inclusion failed");
            }
            dt=j/rt(tight);tt=tau+I(0,h)*dt;t=r.birthT+tt;I p=rt(tight);
            if(!passed && gap.l<=0){
                if(gap.h>=0){
                    I baseT=r.birthT+tau,baseH=r.birthH-gamma,v0=r.r.history[0].time(t).v;
                    if((r.birthT-I(q.l)).h<r.first.contactT.l)
                        baseH=overlap(baseH,r.r.history[2].clockAt(-1,r.birthT-I(q.l)));
                    I G=baseH-r.r.history[0].clockAt(-1,baseT);
                    I dq=-G/(-j-(I(1)+v0)*dt);
                    if(dq.h>=0&&dq.l<=h){
                        dq=overlap(dq,I(0,h));I qc=I(q.l)+dq,tc=baseT+dq*dt;
                        auto vv=r.r.history[0].time(tc).v;
                        contactQ=contact?hull(contactQ,qc):qc;contactT=contact?hull(contactT,tc):tc;
                        contactV0=contact?hull(contactV0,vv):vv;contact=true;
                    }
                }else{
                    if(!contact)throw std::runtime_error("second overtaking not bracketed");
                    passed=true;
                }
            }
            YoungCell c{q,t,H,-I(1)-p,j,p,gg,tt,-ext-g(q+tt)/j};
            c.leftT=r.birthT+tau;c.leftW=r.birthH-gamma;c.leftV=-I(1)-rt(Y);
            emitter.push_back(c);
            if(contact && gap.l<=0 && gap.h>=0)
                contactP=contactP.h>0?hull(contactP,p):p;
            if(passed)break;
            I jdot=-incoming.query(r.birthT-q).a;
            if(!std::isfinite(jdot.l)||!std::isfinite(jdot.h)){
                tau=tau+I(h)*dt;Y=Y+I(h)*dy;gamma=gamma+I(h)*j;
            }else{
                I q0(q.l),j0=jac(q0),dt0=j0/rt(Y),baseT=r.birthT+tau,baseH=r.birthH-gamma;
                if((r.birthT-q0).h<r.first.contactT.l)baseH=overlap(baseH,r.r.history[2].clockAt(-1,r.birthT-q0));
                I ext0,deriv;
                if(gap.l>0){ext0=external(baseT,baseH,1);deriv=externalDerivative(t,H,dt,j,1);}
                else if(gap.h<0){ext0=external(baseT,baseH,-1);deriv=externalDerivative(t,H,dt,j,-1);}
                else{ext0=hull(external(baseT,baseH,1),external(baseT,baseH,-1));
                    deriv=hull(externalDerivative(t,H,dt,j,1),externalDerivative(t,H,dt,j,-1));}
                I ddt=jdot/p-dt*dy/(I(2)*tight),dy0=I(2)*(g(q0+tau)+j0*ext0);
                I ddy=I(2)*(kernelPrime(q+tt)*(I(1)+dt)+jdot*ext+j*deriv);
                tau=tau+I(h)*dt0+I(h*h/2)*ddt;Y=Y+I(h)*dy0+I(h*h/2)*ddy;
                gamma=gamma+I(h)*j0+I(h*h/2)*jdot;
            }
        }
        if(!passed||!contact)throw std::runtime_error("missing second overtaking");
        contactH=r.r.history[0].clockAt(-1,contactT);
        std::cout<<"second overtaking t "<<contactT<<" v0 "<<contactV0<<" q "<<contactQ
                 <<" inward excess speed "<<contactP<<"\n"<<std::flush;
    }
    void emitterZero(int divisor){
        // The partner-0 source recedes from the exact common position at s_c
        // to its release time. d=t-s vanishes at contact. The source Jacobian
        // cancels from the dominant new partner row in d(p²)/d(-s).
        double h=1./divisor;int count=std::floor(contactT.l/h);
        I d(0),Y=sq(contactP);bool selfOld=false;
        for(int i=count;i>=0;--i){
            I s(i*h,i==count?contactT.h:(i+1)*h);
            I step=i==count?contactT-I(i*h):I(h),window(0,step.h);
            auto zero=r.r.history[0].time(s);I J=I(1)+zero.v;
            I H=r.r.history[0].clockAt(-1,s);
            I yt(down(Y.l/2),up(Y.h+4*step.h));if(yt.l<=0)throw std::runtime_error("second leader lost speed");
            I dt=J/rt(yt),dd=I(1)+dt,dtube=d+window*dd,t=s+dtube;
            auto one=r.first.increasingH(H),self=r.r.history[2].invert(-1,H);
            if(self.t.h>=r.first.contactT.l)throw std::runtime_error("second self source left early history");
            I reg=g(t-self.t)/(I(1)+self.v)-g(t-one.t)/(I(1)+one.v);
            I dy=I(2)*(J*reg-g(dtube)),tight=Y+window*dy;
            if(!covers(yt,tight))throw std::runtime_error("second leader emitter-0 tube failed");
            I p=rt(tight);dt=J/p;dd=I(1)+dt;
            I accel=g(dtube)/J-reg;
            YoungCell c{I(0),t,H,-I(1)-p,I(0),p,I(0),I(0),accel};
            c.leftT=(i==count?contactT:I(s.h))+d;
            I sLeft=i==count?contactT:I(s.h);
            c.leftW=r.r.history[0].clockAt(-1,sLeft);c.leftV=-I(1)-rt(Y);
            emitter.push_back(c);
            if(H.l<=5.9375 && H.h>=5.9375){
                tailT=selfOld?hull(tailT,t):t;tailV=selfOld?hull(tailV,c.v):c.v;selfOld=true;
            }
            d=d+step*dd;Y=Y+step*dy;
        }
        if(!selfOld)throw std::runtime_error("second self old boundary missed");
        oldTime=d;oldSpeed=-I(1)-rt(Y);
        I x=-d;
        oldEnergy=sq(oldSpeed)/I(2)-phi(x)-phi(x-I(.1875))+phi(x-I(5.9375));
        std::cout<<"second self old t "<<tailT<<" v "<<tailV<<" all-ancient entry "<<oldTime
                 <<" v2 "<<oldSpeed<<" limiting speed "<<rt(I(2)*oldEnergy)<<"\n"<<std::flush;
    }
    void old(int divisor,double end){
        double h=1./divisor;I t=oldTime;
        for(int i=0;t.l<end;++i){
            I z(i*h,(i+1)*h),tt=t+I(0,h),x=-z-tt;
            I pot=-phi(x)-phi(x-I(.1875))+phi(x-I(5.9375));
            I u=rt(I(2)*(oldEnergy-pot)),dt=inverse(u-I(1));
            if(dt.h>=1)throw std::runtime_error("ancient leader time tube fails");
            tt=t+I(0,h)*dt;I a=g(-x)+g(I(.1875)-x)-g(I(5.9375)-x);
            YoungCell c{I(0),tt,-z,-u,I(0),u-I(1),I(0),I(0),a};
            c.leftT=t;c.leftW=I(-i*h);I xl=-I(i*h)-t;
            c.leftV=-rt(I(2)*(oldEnergy+phi(xl)+phi(xl-I(.1875))-phi(xl-I(5.9375))));
            emitter.push_back(c);t=t+I(h)*dt;
        }
    }
};

struct ThirdSector{
    SecondWake3& r;
    InwardAtlas inward;
    std::vector<PathCell3> approachCells;
    I birthT,birthH,birthA;
    ThirdSector(SecondWake3& source):r(source),inward(source.emitter){}
    Evaluation3 partner(I t,I H,I v)const{
        auto early=r.r.r.history[2].invert(-1,H);
        if(early.t.h>=r.r.first.contactT.l)throw std::runtime_error("third receiver early source crosses first overtaking");
        auto young=inward.invert(-1,H),forward=inward.invert(1,I(2)*t-H);
        auto one=r.r.first.increasingH(H);
        Evaluation3 out{};
        auto add=[&](const Source& s,int n,int polarity,int dsSign){
            I J=I(1)-I(n)*s.v,A=I(dsSign)*J;
            if(A.l<=0)throw std::runtime_error("third-receiver partner lost source transversality");
            I age=t-s.t,ds=(I(1)-I(n)*v)/J,f=signedKernel(age),sign(n*polarity);
            out.a=out.a+sign*f/A;
            out.jerk=out.jerk+sign*(kernelPrime(age)*(I(1)-ds)+f*I(n)*s.a*ds/J)/A;
        };
        add(early,-1,-1,1);add(young,-1,-1,-1);add(forward,1,-1,1);add(one,-1,1,1);
        return out;
    }
    void approach(int divisor){
        double h=1./divisor;I H=r.contactH,v=r.contactV0;
        bool candidate=false,passed=false;
        for(int i=0;i<int(24/h);++i){
            I eta(i*h,(i+1)*h),t=r.contactT+eta,window(0,h),vt=v+I(-h,h),Ht=H+window*(I(1)+vt);
            auto a=partner(t,Ht,vt);
            if(a.a.l<=-1||a.a.h>=1)throw std::runtime_error("third prebirth Picard tube failed");
            vt=v+window*a.a;Ht=H+window*(I(1)+vt);
            if(vt.h>=0)throw std::runtime_error("third prebirth path turned toward the escaper");
            approachCells.push_back({t,Ht,vt,a.a});
            if(vt.l<=-1){
                if(a.a.h>=0)throw std::runtime_error("third birth lacks strictly inward acceleration");
                I delta=(-I(1)-v)/a.a;
                if(delta.h>=0&&delta.l<=h){
                    delta=overlap(delta,window);I tc=r.contactT+I(i*h)+delta;
                    I hc=H+delta*(I(1)+v)+sq(delta)*a.a/I(2);
                    birthT=candidate?hull(birthT,tc):tc;birthH=candidate?hull(birthH,hc):hc;
                    birthA=candidate?hull(birthA,-a.a):-a.a;candidate=true;
                }
            }
            auto base=partner(r.contactT+I(i*h),H,v);
            H=H+I(h)*(I(1)+v)+I(h*h/2)*base.a+I(h*h*h)/I(6)*a.jerk;
            v=v+I(h)*base.a+I(h*h/2)*a.jerk;
            if(v.h< -1){passed=true;break;}
        }
        if(!candidate||!passed)throw std::runtime_error("third birth not enclosed");
        std::cout<<"third birth t "<<birthT<<" H "<<birthH<<" incoming magnitude "<<birthA<<"\n"<<std::flush;
    }
};

struct ThirdWake3{
    ThirdSector& r;HistoryBand incoming;
    I oldTime,oldP,H80,V80,H95,V95,energy95,leaderH95,leaderV95;
    std::array<I,400> leaderH;
    std::array<bool,400> leaderCovered{};
    double orderFloor=infinity;
    bool at80=false,at95=false;
    explicit ThirdWake3(ThirdSector& sector):r(sector){
        auto leader=r.inward.state(I(95));leaderH95=leader.first;leaderV95=leader.second;
        for(const auto& c:r.r.emitter){
            int lo=std::max(0,int(std::floor(4*c.t.l))),hi=std::min(399,int(std::floor(4*c.t.h)));
            for(int k=lo;k<=hi;++k){
                leaderH[k]=leaderCovered[k]?hull(leaderH[k],c.w):c.w;leaderCovered[k]=true;
            }
        }
        const auto& zero=r.r.r.r.history[0];
        for(const auto& c:zero.rows)if(c.start<=r.r.contactT.h)
            incoming.add(I(c.start,c.start+c.h),c.vt,c.acc);
        for(const auto& c:r.approachCells)incoming.add(c.t,c.v,c.a);
        incoming.finish();
    }
    I jac(I q)const{
        auto j=I(1)+incoming.query(r.birthT-q).v;
        if(q.h<=1){
            I acc=-incoming.query(I(down(r.birthT.l-q.h),r.birthT.h)).a;
            if(acc.l>0)j=overlap(j,q*acc);
        }
        return zeroPositive(j);
    }
    void sample(I t,I H,I v){
        int lo=std::max(0,int(std::floor(4*t.l))),hi=std::min(380,int(std::floor(4*t.h)));
        for(int k=lo;k<=hi;++k){
            if(!leaderCovered[k]||H.l<=leaderH[k].h)throw std::runtime_error("pair order unresolved after trailer wake");
            orderFloor=std::min(orderFloor,(H-leaderH[k]).l);
        }
        if(t.l<=80&&t.h>=80){H80=at80?hull(H80,H):H;V80=at80?hull(V80,v):v;at80=true;}
        if(t.l<=95&&t.h>=95){
            I D=H-leaderH95,u=-leaderV95,p=v-leaderV95;
            auto V=[](I D,I u){I a=u-I(1),b=u+I(1);return a/rt(sq(a)+sq(D))-b/rt(sq(b)+sq(D));};
            // In this outer part of the well V increases in D and in u.
            // Prove the first derivative sign on the whole cell before use.
            I a=u-I(1),b=u+I(1),qa=rt(sq(a)+sq(D)),qb=rt(sq(b)+sq(D));
            I slope=b/(qb*qb*qb)-a/(qa*qa*qa);
            I pot=slope.l>0?hull(V(I(D.l),I(u.l)),V(I(D.h),I(u.h))):V(D,u);
            I E=sq(p)/I(2)+pot;energy95=at95?hull(energy95,E):E;
            H95=at95?hull(H95,H):H;V95=at95?hull(V95,v):v;at95=true;
        }
    }
    void newborn(int divisor){
        double h=1./divisor,q0=1./64;
        I span(0,q0),abar=-incoming.query(I(down(r.birthT.l-q0),r.birthT.h)).a;
        I zeta(0.0001,.05),scaleP(.99,1.04),P=-r.partner(r.birthT+span*zeta,
            r.birthH-sq(span)*abar/I(2),-I(1)-span*scaleP).a;
        I scale=I(1)+zeta,rad=rt(I(1)+sq(span*scale)),num=scale/(rad*rad*rad)+abar*P;
        auto trace=[&](double a){return sq(I(a))-I(1)-sq(r.birthA)-r.birthA/I(a);};
        if((abar/scaleP).l<=zeta.l||(abar/scaleP).h>=zeta.h||
           (num/I(scaleP.l)-I(scaleP.l)).l<=0||(num/I(scaleP.h)-I(scaleP.h)).h>=0||
           trace(scaleP.l).h>=0||trace(scaleP.h).l<=0||!covers(zeta,r.birthA/scaleP)){
            std::cerr<<"third germ data "<<abar<<" P "<<P<<"\n";throw std::runtime_error("third newborn germ failed");
        }
        for(int i=0;i<8;++i){
            zeta=overlap(zeta,abar/scaleP);scale=I(1)+zeta;rad=rt(I(1)+sq(span*scale));
            scaleP=overlap(scaleP,rt(scale/(rad*rad*rad)+abar*P));
        }
        I tau=I(q0)*zeta,Y=sq(I(q0)*scaleP),gamma=I(q0*q0)*abar/I(2);
        sample(r.birthT+span*zeta,r.birthH-sq(span)*abar/I(2),-I(1)-span*scaleP);
        bool found=false;
        for(int i=0;q0+i*h<r.birthT.h;++i){
            I q(q0+i*h,q0+(i+1)*h),j=jac(q),yt(down(Y.l/2),up(Y.h+8*h));
            if(yt.l<=0)throw std::runtime_error("third newborn excess vanished");
            I dt=j/rt(yt),tt=tau+I(0,h)*dt,gg=gamma+I(0,h)*j,t=r.birthT+tt,H=r.birthH-gg;
            I physical=-I(1)-rt(yt);
            I ext=-r.partner(t,H,physical).a,dy=I(2)*(g(q+tt)+j*ext),tight=Y+I(0,h)*dy;
            if(!covers(yt,tight)){
                std::cerr<<"third newborn failed at q "<<q<<" t "<<t<<" Y "<<Y<<" j "<<j<<" external "<<ext<<"\n";
                throw std::runtime_error("third newborn Picard tube failed");
            }
            dt=j/rt(tight);tt=tau+I(0,h)*dt;t=r.birthT+tt;I p=rt(tight);
            sample(t,H,-I(1)-p);
            if(q.l<=r.birthT.h && q.h>=r.birthT.l){
                oldTime=found?hull(oldTime,t):t;oldP=found?hull(oldP,p):p;found=true;
            }
            tau=tau+I(h)*dt;gamma=gamma+I(h)*j;Y=Y+I(h)*dy;
        }
        if(!found)throw std::runtime_error("third old self not reached");
        std::cout<<"third self-old t "<<oldTime<<" excess "<<oldP<<" H80 "<<H80<<" v0(80) "<<V80<<"\n"<<std::flush;
    }
    void old(int divisor){
        double h=1./divisor;I t=oldTime,Y=sq(oldP);
        for(int i=0;t.l<=95;++i){
            I z(i*h,(i+1)*h),yt(down(Y.l-6*h),up(Y.h+6*h));
            if(yt.l<=0)throw std::runtime_error("trailer old self lost speed");
            I dt=inverse(rt(yt)),tt=t+I(0,h)*dt,v=-I(1)-rt(yt);
            I dy=I(2)*(g(tt+z)-r.partner(tt,-z,v).a),tight=Y+I(0,h)*dy;
            if(!covers(yt,tight))throw std::runtime_error("third ancient Picard tube failed");
            dt=inverse(rt(tight));tt=t+I(0,h)*dt;
            sample(tt,-z,-I(1)-rt(tight));Y=Y+I(h)*dy;t=t+I(h)*dt;
        }
        if(!at80||!at95)throw std::runtime_error("missing third path at stated times");
        std::cout<<"trailer H95 "<<H95<<" v0(95) "<<V95<<"\n"<<std::flush;
    }
    void entrance(){
        auto& source=r.r.r.first;I t0=source.allOldTime,E1=source.allOldEnergy;
        if(t0.h>=15||std::floor(t0.l)!=std::floor(t0.h))throw std::runtime_error("outward escaper ancient entrance missing");
        I x=t0+I(5.9375),x80,x95,v95;
        // x1 increases. With x>=x_at_old, all three terms in its stationary
        // potential have magnitude at most phi(x_at_old-95/16).
        I lower=x,upper=I(95)*I(3);I span(lower.l,upper.h);
        auto speed=[&](I pos){return rt(I(2)*(E1-phi(pos)-phi(pos-I(.1875))+phi(pos-I(5.9375))));};
        I uBounds=speed(span);
        if(uBounds.l<=1||uBounds.h>=3||(x+I(3)*(I(95)-t0)).h>=upper.l)
            throw std::runtime_error("escaper global bootstrap speed");
        for(int i=1;i<=95;++i){
            if(i<=t0.h)continue;
            I start=i-1<t0.h?t0:I(i-1),step=I(i)-start;
            I pos=x+I(0,step.h)*uBounds,v=speed(pos);x=x+step*v;
            if(i==80)x80=x;
            if(i==95){x95=x;v95=speed(x);}
        }
        auto [H2,VL]=r.inward.state(I(95));
        auto [H2at80,V2at80]=r.inward.state(I(80));
        auto [H2at75,V2at75]=r.inward.state(I(75));
        I u=-VL,D=H95-H2,p=V95-VL,yL=I(95)-H2,yB=I(95)-H95;
        I E=energy95;
        std::cout<<"tail candidate T=95 yB "<<yB<<" yL "<<yL<<" yC "<<-x95<<" -v1 "<<-v95
                 <<" D "<<D<<" p "<<p<<" E "<<E<<" H2(75) "<<H2at75<<" H2(80) "<<H2at80<<" x1(80) "<<x80
                 <<" strict post-third-birth pair gap floor "<<orderFloor<<"\n"<<std::flush;
        // The leader prior to its inward birth has nondecreasing H. After
        // birth H declines and is bounded below by H(80) through that cutoff.
        // The same argument applies to the trailer using H(0)=0 and H0(80).
        // The escaper x1-t decreases until b1 and increases afterwards.
        // x0,x2 move left, so t-x on these two has minimum at release.
        if(H2at80.l<=-10||H80.l<=-10||(I(80)-x80).l<=-100||
           r.birthT.h>=80||oldTime.h>=95||r.r.oldTime.h>=75||H2at75.h>5||
           (-H95).l<=10||(I(95)-x95).h>=-100||yL.l<=113||x95.l<=196||
           u.l<=2.20||u.h>=2.40||v95.l<=2.20||v95.h>=2.32||
           D.l<=.22||D.h>=19||p.l<=-.85||p.h>=.85||E.l<=-.17||E.h>=-.075)
            throw std::runtime_error("terminal entrance bounds not all strict");
        I yMin=I(75)-H2at75;
        I leaderPotential=-phi(I(yMin.l,infinity))-phi(I(yMin.l,infinity)+I(.1875))
                         +phi(I(yMin.l,infinity)+I(5.9375));
        I leaderSpeed=rt(I(2)*(r.r.oldEnergy-leaderPotential));
        if(leaderSpeed.l<=2.15||leaderSpeed.h>=2.45)throw std::runtime_error("leader lacks tail buffer speed");
        std::cout<<"T=95 conditional-tail entrance bounds all passed\n";
    }
};

void controls(){
    const I one(1);
    History3 h(.25,.3);
    double dt=.125;
    for(int k=0;k<10;++k){
        I x=I(.25)+I(k*dt)*I(.3),e=I(.25)+I((k+1)*dt)*I(.3);
        h.append({k*dt,dt,x,I(.3),hull(x,e),I(.3),I(0)},e);
    }
    for(int n:{1,-1})for(double s:{-.3,.08,.57}){
        auto r=h.invert(n,I(s)-I(n)*(I(.25)+I(s)*I(.3)));
        if(!covers(r.t,I(s))||!covers(r.v,I(.3)))throw std::runtime_error("affine source inversion");
    }
    Ternary triple;
    auto a=triple.field(1,I(0),I(.1875),I(0));
    if(!covers(a.a,g(I(.1875))+g(I(5.75)))||!covers(a.jerk,I(0)))
        throw std::runtime_error("held three-site release contribution");
    if(!covers(kernelPrime(I(1)),-one/(I(4)*rt(I(2)))))
        throw std::runtime_error("independent derivative at unit age");
    // Quadratic source with incoming/outgoing curvatures 1 and 4. The
    // positive pair has directed denominators q and 2q at ages 2+q and
    // 2-q/2, and the manufactured recipient velocity is -1/2.
    auto got=foldDerivative(I(1),I(.25),I(.5),I(2.25),I(1.875),I(.125),I(-.5));
    auto direct=I(.25)/I(1.5)*(I(.125)-g(I(2.25))/I(.25)-g(I(1.875))/I(.5));
    overlap(got,direct);
    overlap(foldDerivative(I(1),I(0),I(.5),I(2),I(2),I(.125),I(-.5)),-g(I(2)));
    std::vector<YoungCell> affine;
    for(int i=0;i<128;++i){
        double a=i/16.,b=(i+1)/16.;I t(a,b),H=I(.5)-t;
        YoungCell cell{I(0),t,H,I(-2),I(0),I(1),I(0),I(0),I(0)};
        cell.leftT=I(a);cell.leftW=I(.5)-I(a);cell.leftV=I(-2);affine.push_back(cell);
    }
    InwardAtlas inward(affine);
    for(int n:{1,-1}){
        I times(.25,6.25);I target=I(n==1?3:-1)*times-I(n)*I(.5);
        auto result=inward.invert(n,target);
        if(!covers(result.t,times)||!covers(result.v,I(-2)))throw std::runtime_error("two complete inward affine roots");
    }
    std::cout<<"two signed affine inverses, exact held release, radial derivative, and quadratic fold controls passed\n";
}
int main(int argc,char**argv){
    std::cout<<std::setprecision(17);
    if(argc==2&&std::string(argv[1])=="--controls"){controls();return 0;}
    if(argc<2||argc>3)return 2;
    int div=std::stoi(argv[1]);if(div<128||(div&(div-1)))return 2;
    int early=argc==3?std::stoi(argv[2]):div;
    if(early<128||(early&(early-1)))return 2;
    Ternary state;state.run(early,5.4);
    FirstWake3 branch(state);branch.newborn(early);branch.afterSelfOld(early,10.5);branch.partnerFold(early);
    SecondSector later(state,branch);later.extendZero(div,85);later.approach(div);
    SecondWake3 secondary(later);secondary.newborn(div);secondary.emitterZero(div);secondary.old(div,100);
    ThirdSector third(secondary);third.approach(div);ThirdWake3 trailer(third);trailer.newborn(div);trailer.old(div);trailer.entrance();
}
