// Reflection-symmetric stationary four-member release, direct interval charts.
#include "smooth-reception-interval-history.hpp"
#include <iomanip>
#include <iostream>

struct Hit4{
    Source source; int normal,mirror,polarity;
};
Evaluation3 hit4(const Hit4& row,I t,I v){
    I n(row.normal),e(row.mirror),j=I(1)-n*e*row.source.v;
    I norm=j.h<0?-j:j;
    if(norm.l<=0)throw std::runtime_error("uncancelled partner fold");
    I age=t-row.source.t,ds=(I(1)-n*v)/j,f=signedKernel(age),c=I(row.polarity)*n;
    I jerk=std::isfinite(row.source.a.l)&&std::isfinite(row.source.a.h)?
        c*(kernelPrime(age)*(I(1)-ds)+f*n*e*row.source.a*ds/j)/norm:I(-infinity,infinity);
    return {c*f/norm,jerk};
}
struct Quartet4{
    // O is the initially left outer member, I is the initially right inner.
    // The two members in each oriented class may choose their initial
    // positions independently. Each class stores an envelope of both.
    double radius;
    std::array<History3,2> pre;
    std::array<I,2> x,v{},b{},bw{},ba{};
    std::array<bool,2> candidate{},born{};
    explicit Quartet4(double halfWidth=0):radius(halfWidth),
        pre{History3(I(-2.125-halfWidth,-2.125+halfWidth),I(0)),
            History3(I(.125-halfWidth,.125+halfWidth),I(0))},
        x{pre[0].initial,pre[1].initial}{}
    Source early(int j,int n,int e,I t,I x)const{
        return pre[j].invert(n*e,t-I(n)*x);
    }
    Evaluation3 initial(int i,I t,I pos,I vel,bool trueSource=false)const{
        Evaluation3 sum{};
        auto add=[&](int j,int n,int e,int polarity){
            auto s=early(j,n,e,t,pos);
            if((trueSource||(born[j] && i!=j && !born[i])) && s.t.h>=b[j].l)
                throw std::runtime_error("other receiver would use an unproved subwake history");
            auto r=hit4({s,n,e,polarity},t,vel);sum.a=sum.a+r.a;sum.jerk=sum.jerk+r.jerk;
        };
        add(i,i==0?-1:1,-1,1);add(1-i,i==0?-1:1,1,-1);add(1-i,-1,-1,-1);
        return sum;
    }
    void regular(int divisor){
        double h=1./divisor;
        for(int k=0;k*h<2.454;++k){
            double z=k*h;I t(z,z+h),dt(0,h);std::array<I,2> xn,vn,xt,vt,a;
            for(int i=0;i<2;++i){
                vt[i]=v[i]+I(-4*h,4*h);xt[i]=x[i]+dt*vt[i];
                auto wide=initial(i,t,xt[i],vt[i]);
                if(wide.a.l<=-4||wide.a.h>=4)throw std::runtime_error("regular Quartet tube failed");
                vt[i]=v[i]+dt*wide.a;xt[i]=x[i]+dt*vt[i];
                auto base=initial(i,I(z),x[i],v[i]);wide=initial(i,t,xt[i],vt[i]);a[i]=wide.a;
                xn[i]=x[i]+I(h)*v[i]+I(h*h/2)*base.a+I(h*h*h)/I(6)*wide.jerk;
                vn[i]=v[i]+I(h)*base.a+I(h*h/2)*wide.jerk;
                if(vt[i].l<-.01||a[i].l<=0)throw std::runtime_error("regular increasing branch lost");
                if(!born[i]&&vt[i].h>=1){
                    I dz=(I(1)-v[i])/a[i];
                    if(dz.h>=0&&dz.l<=h){
                        dz=overlap(dz,dt);I tc=I(z)+dz,w=x[i]-I(z)+dz*(vt[i]-I(1));
                        b[i]=candidate[i]?hull(b[i],tc):tc;bw[i]=candidate[i]?hull(bw[i],w):w;
                        ba[i]=candidate[i]?hull(ba[i],a[i]):a[i];candidate[i]=true;
                    }
                }
            }
            if((xt[0]+xt[1]).h>=0||xt[1].l<=0||xt[0].h>=0)throw std::runtime_error("regular shadow order");
            for(int i=0;i<2;++i){
                pre[i].append({z,h,x[i],v[i],xt[i],vt[i],a[i]},xn[i]);
                if(vn[i].l>1){if(!candidate[i])throw std::runtime_error("missed initial wake");born[i]=true;}
            }
            x=xn;v=vn;
        }
        if(!born[0]||!born[1]||b[1].h>=b[0].l)throw std::runtime_error("both births not separated");
        std::cout<<"inner birth "<<b[1]<<" w "<<bw[1]<<" rate "<<ba[1]<<" outer birth "<<b[0]<<" w "<<bw[0]<<" rate "<<ba[0]<<"\n"<<std::flush;
    }
};
struct Cell4{
    I t,w,v,a,t0,w0,v0;
};
struct Atlas4{
    std::vector<Cell4> cells;
    std::array<std::vector<double>,3> high,low;
    std::vector<Source> blocks,large;
    I endT,endW;
    static I key(const Cell4& c,int k){return k==0?c.w:(k==1?I(2)*c.t+c.w:c.t);}
    void index(){
        for(int k:{0,1,2}){
            high[k].resize(cells.size());low[k].resize(cells.size());double hi=-infinity,lo=infinity;
            for(size_t i=0;i<cells.size();++i){hi=std::max(hi,key(cells[i],k).h);high[k][i]=hi;}
            for(size_t i=cells.size();i-->0;){lo=std::min(lo,key(cells[i],k).l);low[k][i]=lo;}
        }
        blocks.clear();large.clear();
        for(size_t i=0;i<cells.size();++i){
            auto& c=cells[i];if(i%32==0)blocks.emplace_back();if(i%1024==0)large.emplace_back();
            blocks.back().include(c.t,c.v,c.a);large.back().include(c.t,c.v,c.a);
        }
    }
    Source query(int k,I value,bool atCausalEndpoint=false)const{
        I end=k==0?endW:(k==1?I(2)*endT+endW:endT);
        if(atCausalEndpoint&&value.h>end.l){
            if(value.l>end.h)throw std::runtime_error("quartet source beyond latest causal endpoint");
            value.h=std::min(value.h,end.h);
        }else if(cells.empty()||value.h>end.l)throw std::runtime_error("quartet source time/clock beyond atlas");
        auto first=std::lower_bound(high[k].begin(),high[k].end(),value.l)-high[k].begin();
        auto last=std::upper_bound(low[k].begin(),low[k].end(),value.h)-low[k].begin();
        Source s;
        for(size_t i=first;i<static_cast<size_t>(last);++i){
            if(i%1024==0 && i+1024<=static_cast<size_t>(last)){auto& c=large[i/1024];s.include(c.t,c.v,c.a);i+=1023;continue;}
            if(i%32==0 && i+32<=static_cast<size_t>(last)){auto& c=blocks[i/32];s.include(c.t,c.v,c.a);i+=31;continue;}
            auto& c=cells[i];I target=key(c,k);
            if(target.h<value.l||target.l>value.h)continue;
            I base=k==0?c.w0:(k==1?I(2)*c.t0+c.w0:c.t0);
            I slope=k==0?c.v-I(1):(k==1?c.v+I(1):I(1));
            if(slope.l<=0||!std::isfinite(c.a.l)||!std::isfinite(c.a.h)){s.include(c.t,c.v,c.a);continue;}
            I dt=(value-base)/slope;if(dt.h<0)continue;dt=zeroPositive(dt);
            I ts=c.t0+dt,vel=c.v0+dt*c.a;
            if(ts.l>c.t.h||ts.h<c.t.l||vel.l>c.v.h||vel.h<c.v.l)continue;
            s.include(overlap(ts,c.t),overlap(vel,c.v),c.a);
        }
        if(!s.found)throw std::runtime_error("empty superwake quartet clock range");
        return s;
    }
    I Wtime(I t)const{
        auto first=std::lower_bound(high[2].begin(),high[2].end(),t.l)-high[2].begin();
        auto last=std::upper_bound(low[2].begin(),low[2].end(),t.h)-low[2].begin();
        I w;bool found=false;
        for(auto i=first;i<last;++i){
            auto& c=cells[i];I dt=t-c.t0;if(dt.h<0)continue;
            I value=c.w0+zeroPositive(dt)*(c.v-I(1));
            if(value.l>c.w.h||value.h<c.w.l)continue;
            value=overlap(value,c.w);w=found?hull(w,value):value;found=true;
        }
        if(!found)throw std::runtime_error("empty time-position quartet source");
        return w;
    }
};
struct QCell4{I q,tau,gamma,p,j,rate;};
struct Pair4{I w,se,sy,j,ratio,p,ay;};
struct Path4{
    Quartet4& r;int id;
    Atlas4 atlas;std::vector<QCell4> birthCells;
    I ar,zeta,scale,cutQ;
    bool extended=false;
    Path4(Quartet4& base,int which):r(base),id(which){}
    I jac(I q)const{
        I j=I(1)-r.pre[id].time(r.b[id]-q).v;
        if(q.h<.02)j=overlap(j,q*r.pre[id].time(I(down(r.b[id].l-q.h),r.b[id].h)).a);
        return zeroPositive(j);
    }
    Source H(I level,bool atCausalEndpoint=false)const{
        I bH=I(2)*r.b[id]+r.bw[id];Source out;
        if(level.l<=bH.h){
            auto q=r.pre[id].invert(-1,I(level.l,std::min(level.h,bH.h)));
            if(q.t.l<=r.b[id].h)out.include(I(q.t.l,std::min(q.t.h,r.b[id].h)),q.v,q.a);
        }
        if(level.h>=bH.l){
            auto q=atlas.query(1,I(std::max(level.l,bH.l),level.h),atCausalEndpoint);out.include(q.t,q.v,q.a);
        }
        if(!out.found)throw std::runtime_error("missing complete H root");return out;
    }
    void newborn(int div,double end){
        double h=1./div,q0=1./16384;
        I span(0,q0);ar=r.pre[id].time(I(down(r.b[id].l-q0),r.b[id].h)).a;
        zeta=I(.25,1.3);scale=I(1.3,2.5);
        auto ext=[&](I t,I w,I v){return r.initial(id,t,t+w,v,true);};
        I g0=sq(span)*ar/I(2),P=ext(r.b[id]+span*zeta,r.bw[id]+g0,I(1)+span*scale).a;
        I a=I(1)+zeta,rad=rt(I(1)+sq(span*a)),num=a/(rad*rad*rad)+ar*P;
        auto trace=[&](double k){return sq(I(k))-I(1)-sq(r.ba[id])-r.ba[id]/I(k);};
        if((ar/scale).l<=zeta.l||(ar/scale).h>=zeta.h||
            (num/I(scale.l)-I(scale.l)).l<=0||(num/I(scale.h)-I(scale.h)).h>=0||
            trace(scale.l).h>=0||trace(scale.h).l<=0||!covers(zeta,r.ba[id]/scale)){
            std::cerr<<"birth input "<<id<<" "<<ar<<" "<<P<<"\n";throw std::runtime_error("quartet newborn faces");
        }
        for(int k=0;k<10;++k){
            zeta=overlap(zeta,ar/scale);a=I(1)+zeta;rad=rt(I(1)+sq(span*a));
            scale=overlap(scale,rt(a/(rad*rad*rad)+ar*P));
        }
        I tau=I(q0)*zeta,Y=sq(I(q0)*scale),gamma=I(q0*q0)*ar/I(2);
        I vG=I(1)+span*scale;
        atlas.cells.push_back({r.b[id]+span*zeta,r.bw[id]+g0,vG,P+a/(ar*rad*rad*rad),r.b[id],r.bw[id],I(1)});
        birthCells.push_back({span,span*zeta,g0,span*scale,span*ar,ar});
        for(double q0s=q0;(r.b[id]+tau).l<end;q0s+=h){
            h=std::min(1./div,std::ldexp(1.,std::ilogb(q0s)-10));
            I q(q0s,q0s+h),j=jac(q),wide(down(Y.l*.75),up(Y.h+16*h)),dt=j/rt(wide);
            I tt=tau+I(0,h)*dt,gg=gamma+I(0,h)*j,t=r.b[id]+tt,w=r.bw[id]+gg;
            auto p=ext(t,w,I(1)+rt(wide));I dy=I(2)*(g(q+tt)+j*p.a),tight=Y+I(0,h)*dy;
            if(!covers(wide,tight))throw std::runtime_error("quartet newborn Picard tube failed");
            dt=j/rt(tight);tt=tau+I(0,h)*dt;t=r.b[id]+tt;
            I speed=I(1)+rt(tight),acc=p.a+g(q+tt)/j,baseT=r.b[id]+tau,baseW=r.bw[id]+gamma;
            atlas.cells.push_back({t,w,speed,acc,baseT,baseW,I(1)+rt(Y)});
            birthCells.push_back({q,tt,gg,rt(tight),j,r.pre[id].time(r.b[id]-q).a});
            I j0=jac(I(q0s)),dotJ=r.pre[id].time(r.b[id]-q).a,dt0=j0/rt(Y),P0=ext(baseT,baseW,I(1)+rt(Y)).a;
            I dy0=I(2)*(g(I(q0s)+tau)+j0*P0);
            auto exact=ext(t,w,speed);
            I ddt=dotJ/rt(tight)-dt*dy/(I(2)*tight);
            I ddy=I(2)*(kernelPrime(q+tt)*(I(1)+dt)+dotJ*p.a+j*exact.jerk*dt);
            tau=tau+I(h)*dt0+I(h*h/2)*ddt;gamma=gamma+I(h)*j0+I(h*h/2)*dotJ;
            Y=Y+I(h)*dy0+I(h*h/2)*ddy;
        }
        atlas.endT=r.b[id]+tau;atlas.endW=r.bw[id]+gamma;atlas.index();
    }
    Pair4 pair(I q)const{
        I j=jac(q),se=r.b[id]-q,w,sy,ratio,p,ay;bool found=false;
        auto it=std::lower_bound(birthCells.begin(),birthCells.end(),q.l,[](const auto& c,double x){return c.q.h<x;});
        for(;it!=birthCells.end()&&it->q.l<=q.h;++it){
            if(extended&&it->q.l>cutQ.h)break;
            I qq=overlap(q,it->q),rr,tt,ww,pp;const auto& c=atlas.cells[it-birthCells.begin()];
            if(it==birthCells.begin()){rr=ar/scale;tt=r.b[id]+qq*zeta;ww=r.bw[id]+sq(qq)*ar/I(2);pp=qq*scale;}
            else{
                I delta=qq-I(it->q.l),slope=it->j/it->p;
                pp=overlap(it->p,c.v0-I(1)+delta*c.a*slope);
                rr=jac(qq)/pp;tt=overlap(c.t,c.t0+delta*slope);ww=overlap(c.w,c.w0+delta*it->j);
            }
            ratio=found?hull(ratio,rr):rr;sy=found?hull(sy,tt):tt;w=found?hull(w,ww):ww;
            p=found?hull(p,pp):pp;ay=found?hull(ay,c.a):c.a;found=true;
        }
        double cut=extended?cutQ.l:birthCells.back().q.h;
        if(q.h>cut){
            I part(std::max(q.l,cut),q.h),wp=-r.pre[id].clockAt(1,r.b[id]-part);
            auto s=atlas.query(0,wp,true);I rr=jac(part)/(s.v-I(1));
            p=found?hull(p,s.v-I(1)):s.v-I(1);ay=found?hull(ay,s.a):s.a;
            ratio=found?hull(ratio,rr):rr;sy=found?hull(sy,s.t):s.t;w=found?hull(w,wp):wp;found=true;
        }
        if(!found)throw std::runtime_error("no paired roots from quartet source");
        return {w,se,sy,j,ratio,p,ay};
    }
    I contactQ(I t)const{
        auto v=atlas.Wtime(t);auto s=r.pre[id].invert(1,-v);
        return r.b[id]-s.t;
    }
};
struct State4{I t,w,v;};
I quartetFoldSpeedDerivative(I j,I ratio,I oldValue,I youngValue,I regular,I velocity,int polarity){
    return (j*regular+I(polarity)*(oldValue+ratio*youngValue))/(I(1)+velocity);
}
struct Flight4{
    Path4& O;Path4& N;Quartet4& r;
    int n;I contact;
    Flight4(Path4& outer,Path4& inner,int divisor,I common):O(outer),N(inner),r(outer.r),n(divisor),contact(common){}
    Path4& path(int i){return i==0?O:N;}
    static I crossing(Path4& first,Path4& second,I bracket){
        auto gap=[&](I t){return I(2)*t+first.atlas.Wtime(t)+second.atlas.Wtime(t);};
        if(gap(I(bracket.l)).h>=0||gap(I(bracket.h)).l<=0)throw std::runtime_error("quartet contact signs fail");
        for(int i=0;i<7;++i){
            double m=(bracket.l+bracket.h)/2;
            I speed=first.atlas.query(2,bracket).v+second.atlas.query(2,bracket).v;
            if(speed.l<=0)throw std::runtime_error("quartet contact lacks transversality");
            bracket=overlap(bracket,I(m)-gap(I(m))/speed);
        }
        return bracket;
    }
    Evaluation3 regular(int i,bool crossed,I t,I w,I v){
        I H=I(2)*t+w;Evaluation3 a{};
        auto add=[&](Source source,int normal,int mirror,int polarity){
            auto h=hit4({source,normal,mirror,polarity},t,v);a.a=a.a+h.a;a.jerk=a.jerk+h.jerk;
        };
        auto eW=[&](int j,I key){return r.pre[j].invert(1,-key);};
        add(eW(i,w),1,1,1);
        if(i==1){
            add(N.H(-w),1,-1,1);add(eW(0,w),1,1,-1);add(O.H(-w),1,-1,-1);
        }else{
            add(N.H(H),-1,1,-1);add(N.H(-w),1,-1,-1);
            if(crossed)add(O.H(-w,true),1,-1,1);else add(eW(0,-H),-1,-1,1);
        }
        return a;
    }
    State4 fold(int i,Path4& source,I start,I qStart,bool crossed,int sign,I vStart=I(0)){
        auto& p=path(i);I t=start,v=vStart.l>1?vStart:p.atlas.query(2,start).v;
        double h=1./n;int count=std::floor(qStart.l/h);
        for(int k=count;k>=0;--k){
            I q(k*h,k==count?qStart.h:(k+1)*h),step=k==count?qStart-I(k*h):I(h),window(0,step.h);
            auto f=source.pair(q);I vt=v+window*I(-6,6),dt=f.j/(I(1)+vt),tt=t+window*dt,w=-f.w-I(2)*tt;
            auto reg=regular(i,crossed,tt,w,vt);
            I e=signedKernel(tt-f.se),y=signedKernel(tt-f.sy);
            I dv=quartetFoldSpeedDerivative(f.j,f.ratio,e,y,reg.a,vt,sign);
            if(vt.l<=1||dv.l<=-6||dv.h>=6)throw std::runtime_error("opposite quartet fold tube failed");
            vt=v+window*dv;dt=f.j/(I(1)+vt);
            auto base=source.pair(k==count?qStart:I(q.h));I baseW=-base.w-I(2)*t;
            I accel(-infinity,infinity);
            if(f.j.l>0&&f.p.l>0)accel=reg.a+I(sign)*(e/f.j+y/f.p);
            p.atlas.cells.push_back({tt,w,vt,accel,t,baseW,v});
            if(q.l<=source.birthCells.front().q.h||!std::isfinite(f.ay.l)||!std::isfinite(f.ay.h)||
               !std::isfinite(reg.jerk.l)||!std::isfinite(reg.jerk.h)){
                t=t+step*dt;v=v+step*dv;
            }else{
                I den=I(1)+vt,tdot0=base.j/(I(1)+v),jdot=-r.pre[source.id].time(r.b[source.id]-q).a;
                auto local=regular(i,crossed,t,baseW,v);
                I vdot0=(base.j*local.a+I(sign)*(signedKernel(t-base.se)+base.ratio*signedKernel(t-base.sy)))/(I(1)+v);
                I rdot=(jdot+sq(f.ratio)*f.ay)/f.p;
                I Ndot=jdot*reg.a+f.j*reg.jerk*dt+I(sign)*(kernelPrime(tt-f.se)*(dt-I(1))+rdot*y+
                                                                    f.ratio*kernelPrime(tt-f.sy)*(dt+f.ratio));
                I ddt=(jdot-dt*dv)/den,ddv=(Ndot-sq(dv))/den;
                t=t+step*tdot0+sq(step)*ddt/I(2);v=v+step*vdot0+sq(step)*ddv/I(2);
            }
        }
        I w=-r.bw[source.id]-I(2)*t;
        p.atlas.endT=t;p.atlas.endW=w;p.atlas.index();p.extended=true;
        if(t.l<=start.h||t.l<=r.b[source.id].h||v.l<=1)throw std::runtime_error("fold not separated");
        std::cout<<"opposite partner fold receiver "<<i<<" source "<<source.id<<" t "<<t<<" w "<<w<<" v "<<v<<"\n"<<std::flush;
        return {t,w,v};
    }
    State4 advanceW(int i,bool crossed,State4 initial,int event,double end){
        auto& p=path(i);I t=initial.t,Y=sq(initial.v-I(1)),origin=initial.w;
        bool found=false,passed=false;State4 result{};double h=1./n;
        for(int k=0;k<40*n;++k){
            I w=origin+I(k*h,(k+1)*h),w0=origin+I(k*h),window(0,h),yt(down(Y.l/2),up(Y.h+8*h));
            if(yt.l<=0)throw std::runtime_error("ordinary quartet excess lost");
            I dt=inverse(rt(yt)),tt=t+window*dt;auto a=regular(i,crossed,tt,w,I(1)+rt(yt));
            I dy=I(2)*a.a,tight=Y+window*dy;
            if(!covers(yt,tight))throw std::runtime_error("ordinary quartet Picard inclusion failed");
            I v=I(1)+rt(tight);dt=inverse(rt(tight));tt=t+window*dt;
            p.atlas.cells.push_back({tt,w,v,a.a,t,w0,I(1)+rt(Y)});
            I val=event==1?tt+w:(event==2?w-r.bw[1]:tt-I(end));
            if(val.h>=0){
                I base=event==1?t+w0:(event==2?w0-r.bw[1]:t-I(end));
                I slope=event==1?dt+I(1):(event==2?I(1):dt),delta=-base/slope;
                if(delta.h>=0 && delta.l<=h){
                    delta=overlap(delta,window);I tr=t+delta*dt,wr=w0+delta,vr=I(1)+rt(Y+delta*dy);
                    result.t=found?hull(result.t,tr):tr;result.w=found?hull(result.w,wr):wr;
                    result.v=found?hull(result.v,vr):vr;found=true;
                }
                if(val.l>0){if(!found)throw std::runtime_error("lost quartet regular event");passed=true;break;}
            }
            auto base=regular(i,crossed,t,w0,I(1)+rt(Y));
            if(std::isfinite(a.jerk.l)&&std::isfinite(a.jerk.h)){
                t=t+I(h)/rt(Y)-I(h*h/2)*dt*dy/(I(2)*tight);
                Y=Y+I(2*h)*base.a+I(h*h)*a.jerk*dt;
            }else{t=t+I(h)*dt;Y=Y+I(h)*dy;}
        }
        if(!found||!passed)throw std::runtime_error("quartet ordinary target not reached");
        if(event==1)result.w=-result.t;if(event==2)result.w=r.bw[1];if(event==0)result.t=I(end);
        p.atlas.endT=result.t;p.atlas.endW=result.w;p.atlas.index();
        std::cout<<"ordinary quartet receiver "<<i<<" event "<<event<<" t "<<result.t<<" w "<<result.w<<" v "<<result.v<<"\n"<<std::flush;
        return result;
    }
    State4 parallel(State4 start,int end,int mesh=0,bool record=true){
        int divisor=mesh?mesh:n;
        I t=start.t,Y=sq(start.v-I(1));double h=1./divisor;bool found=false,passed=false;State4 finish{};
        for(int k=0;k<divisor*40;++k){
            I q(k*h,(k+1)*h),window(0,h),yt(down(Y.l/2),up(Y.h+16*h));
            if(yt.l<=0)throw std::runtime_error("last quartet fold lost trailer speed");
            auto f=N.pair(q);I dt=f.j/rt(yt),tt=t+window*dt;
            auto reg=regular(0,true,tt,f.w,I(1)+rt(yt));
            I e=signedKernel(tt-f.se),y=signedKernel(tt-f.sy);
            I dy=I(2)*(f.j*reg.a-e-f.ratio*y),tight=Y+window*dy;
            if(!covers(yt,tight)){
                std::cerr<<"parallel chart failed q "<<q<<" t "<<tt<<" Y "<<Y<<" dY "<<dy<<"\n";
                throw std::runtime_error("parallel fold tube failed");
            }
            dt=f.j/rt(tight);tt=t+window*dt;I v=I(1)+rt(tight),accel(-infinity,infinity);
            if(f.j.l>0&&f.p.l>0)accel=reg.a-e/f.j-y/f.p;
            auto base=N.pair(I(q.l));
            if(record)O.atlas.cells.push_back({tt,f.w,v,accel,t,base.w,I(1)+rt(Y)});
            if(tt.h>=end){
                if(tt.l<=end){
                    I delta=(I(end)-t)/dt;
                    if(delta.h>=0&&delta.l<=h){
                        delta=overlap(delta,window);I wr=base.w+delta*f.j,vr=I(1)+rt(Y+delta*dy);
                        finish.w=found?hull(finish.w,wr):wr;finish.v=found?hull(finish.v,vr):vr;
                        finish.t=I(end);found=true;
                    }
                }else{if(!found)throw std::runtime_error("lost last fold deadline");passed=true;break;}
            }
            if(q.l<=N.birthCells.front().q.h||!std::isfinite(f.ay.l)||!std::isfinite(f.ay.h)||
               !std::isfinite(reg.jerk.l)||!std::isfinite(reg.jerk.h)){
                t=t+I(h)*dt;Y=Y+I(h)*dy;
            }else{
                I dotJ=r.pre[1].time(r.b[1]-q).a,dotR=(dotJ-sq(f.ratio)*f.ay)/f.p;
                I ddT=dotJ/rt(tight)-dt*dy/(I(2)*tight);
                I ddY=I(2)*(dotJ*reg.a+f.j*reg.jerk*dt-kernelPrime(tt-f.se)*(dt+I(1))-
                    dotR*y-f.ratio*kernelPrime(tt-f.sy)*(dt-f.ratio));
                auto a0=regular(0,true,t,base.w,I(1)+rt(Y));
                I dt0=base.j/rt(Y),dy0=I(2)*(base.j*a0.a-signedKernel(t-base.se)-base.ratio*signedKernel(t-base.sy));
                t=t+I(h)*dt0+I(h*h/2)*ddT;Y=Y+I(h)*dy0+I(h*h/2)*ddY;
            }
        }
        if(!found||!passed)throw std::runtime_error("last fold did not reach entrance");
        if(record){
            O.atlas.endT=finish.t;O.atlas.endW=finish.w;O.atlas.index();
            std::cout<<"last fold to T "<<end<<" trailer w "<<finish.w<<" v "<<finish.v<<"\n"<<std::flush;
        }
        return finish;
    }
    static I cubeRoot(I z){
        double l=std::cbrt(z.l),h=std::cbrt(z.h);
        while((I(l)*I(l)*I(l)).h>z.l)l=down(l);
        while((I(h)*I(h)*I(h)).l<z.h)h=up(h);
        return I(l,h);
    }
    static I excitation(I D,I p,I u){
        I a=u-I(1),b=u+I(1);
        auto potential=[](I d,I speed){
            I a=speed-I(1),b=speed+I(1);return a/rt(sq(a)+sq(d))-b/rt(sq(b)+sq(d));
        };
        I A=cubeRoot(sq(a)),C=cubeRoot(sq(b)),m=(A-C)/rt(sq(A)+A*C+sq(C));
        I dstar=rt(A*C*(A+C)),V=potential(D,u);
        // V increases with u, decreases in D below the minimum and
        // increases above it. These sharpen a terminal box with no
        // dependence on a sampled nominal orbit.
        if(D.h<dstar.l)V=hull(potential(I(D.h),I(u.l)),potential(I(D.l),I(u.h)));
        if(D.l>dstar.h)V=hull(potential(I(D.l),I(u.l)),potential(I(D.h),I(u.h)));
        return sq(p)/I(2)+V-m;
    }
    static I split(I input,int cell,int count){
        I length=I(input.h)-I(input.l);
        I lo=I(input.l)+length*I(cell)/I(count),hi=I(input.l)+length*I(cell+1)/I(count);
        return overlap(input,I(lo.l,hi.h));
    }
    void tighten(State4 start,int count){
        I bounds;bool found=false;I u=N.atlas.query(2,I(13)).v,w=N.atlas.Wtime(I(13));
        for(int it=0;it<count;++it)for(int iv=0;iv<count;++iv){
            State4 part{split(start.t,it,count),start.w,split(start.v,iv,count)};
            auto result=parallel(part,13,8192,false);I J=excitation(w-result.w,u-result.v,u);
            bounds=found?hull(bounds,J):J;found=true;
        }
        I L=I(13)+w,a(2.125),b(.125);
        I vInf=rt(sq(u)+I(2)*(-phi(L-a)-phi(L+a)+phi(L-b)+phi(L+b)));
        std::cout<<count*count<<" covered final-fold state cells J13 "<<bounds<<" Uinf "<<vInf<<"\n";
    }
    void entrance(State4 B,int time){
        I wL=N.atlas.Wtime(I(time)),u=N.atlas.query(2,I(time)).v,D=wL-B.w,p=u-B.v;
        I J=excitation(D,p,u);
        std::array<I,193> lead{},trail{};std::array<bool,193> usedL{},usedB{};
        double lo=infinity;I lSpeed;bool hasSpeed=false;
        for(int i:{0,1}){
            auto& pathref=path(i);auto& bins=i==0?trail:lead;auto& used=i==0?usedB:usedL;
            for(auto& c:pathref.atlas.cells){
                int low=std::max(0,int(std::floor(c.t.l*8))),high=std::min(192,int(std::floor(c.t.h*8)));
                for(int k=low;k<=high;++k){bins[k]=used[k]?hull(bins[k],c.w):c.w;used[k]=true;}
                double buffer=time==13?10.5:13.;
                if(i==1&&c.t.h>=buffer&&c.t.l<=time){lSpeed=hasSpeed?hull(lSpeed,c.v):c.v;hasSpeed=true;}
            }
        }
        for(int k=20;k<=8*time;++k){
            if(!usedL[k]||!usedB[k])throw std::runtime_error("quartet order has uncovered time bin");
            lo=std::min(lo,(lead[k]-trail[k]).l);
        }
        I li8=N.atlas.Wtime(I(8)),bo8=O.atlas.Wtime(I(8)),li13=N.atlas.Wtime(I(13));
        std::cout<<"quartet entrance t "<<time<<" L "<<I(time)+wL<<" B "<<I(time)+B.w<<" D "<<D<<" p "<<p
                 <<" J "<<J<<" u "<<u<<" leader speed buffer "<<lSpeed<<" w8 "<<li8<<" "<<bo8
                 <<" w13 "<<li13<<" minimum checked pair gap "<<lo<<"\n"<<std::flush;
        if(time==13){
            I buffer=N.atlas.Wtime(I(10.5));
            if(lo<=0||li8.h>=3.5||bo8.h>=3.5||(I(8)+bo8).l<=0||buffer.l<=3.5||
               !hasSpeed||lSpeed.l<=1.78||lSpeed.h>=1.81||(I(13)+wL).l<=19.9||B.w.l<=3.5||
               u.l<=1.79||u.h>=1.80||D.l<=1.7||D.h>=1.95||
               J.l<=.007||J.h>=.020)
                throw std::runtime_error("quartet T=13 entrance has a failed bound");
            I low=I(178)/I(100),high=I(181)/I(100),gap=I(195)/I(100),pmax(.25);
            I lead=I(199)/I(10),site=I(2.125)+I(r.radius);
            I M=I(385)/I(1000),speed=low-I(1);
            I coeff=M*(I(1)+(high-I(1))/speed)/sq(speed)+M*(I(1)+(high+I(1))/(low+I(1)))/sq(low+I(1));
            I base=lead-site-high*gap/speed,rate=low-high*pmax/speed;
            // Independent site offsets perturb each signed ancient term
            // by at most 2*radius/b^3, in addition to the reference quartet.
            auto cost=[&](I rate,I base){return I(9)/(rate*base*base*base)+I(4)*I(r.radius)/(rate*base*base);};
            I leader=cost(low,lead-site),trailer=cost(low,lead-I(44)/I(10)-site),recent=coeff*cost(rate,base);
            I drift=pmax*(leader+trailer+recent)+leader;
            auto floor=[&](I d){
                I a=high-I(1),b=high+I(1),x=cubeRoot(sq(a)),y=cubeRoot(sq(b));
                I c=low-I(1),e=low+I(1),v=c/rt(sq(c)+sq(d))-e/rt(sq(e)+sq(d));
                return v-(x-y)/rt(sq(x)+x*y+sq(y));
            };
            I near=floor(I(1)),far=floor(I(44)/I(10));
            if(coeff.h>=1.391||drift.h>=.00278||leader.h>=.000901||
               near.l<=.115||far.l<=.082||rt(I(2)*(I(.020)+drift)).h>=.25)
                throw std::runtime_error("quartet T=13 all-time tail inequalities failed");
            std::cout<<"T13 complete front and speed buffer through 13 w(10.5) "<<buffer
                <<" ancient leader impulse "<<leader<<" recent error "<<recent<<" excitation drift "<<drift
                <<" inner and outer gap barriers "<<near<<" "<<far<<"\n";
            std::cout<<"all stationary-quartet T13 entrance and all-time bounds passed; independent site radius "<<r.radius<<"\n";return;
        }
        if(time!=24)return;
        if(lo<=0||li8.h>=3.5||bo8.h>=3.5||(I(8)+bo8).l<=0||li13.l<=3.5||
           lSpeed.l<=1.65||lSpeed.h>=1.94||(I(24)+wL).l<=36.5||B.w.l<=3.5||
           u.l<=1.67||u.h>=1.92||D.l<=.5||D.h>=4||J.l<=.003||J.h>=.10)
            throw std::runtime_error("quartet T=24 entrance has a failed bound");
        std::cout<<"all symmetric stationary-quartet entrance bounds passed\n";
    }
};

void controls4(){
    Quartet4 r;for(int i:{0,1}){
        auto val=r.initial(i,I(0),r.x[i],I(0));I expect=i==0?g(I(2))+g(I(2.25))-g(I(4.25)):
            g(I(.25))+g(I(2))-g(I(2.25));
        if(!covers(val.a,expect)||!covers(val.jerk,I(0)))throw std::runtime_error("stationary reflection signs");
    }
    // A quadratic source has J=q and outgoing P=2q. The manufactured
    // receiver has v=3/2. Direct two-emission summation times dt/d(-q)
    // gives the exact regular derivative for either polarity.
    for(int sign:{1,-1}){
        I q(.25),old=g(I(2.25)),young=g(I(1.875)),regular(.125),v(1.5);
        I direct=q/(I(1)+v)*(regular+I(sign)*(old/q+young/(I(2)*q)));
        overlap(direct,quartetFoldSpeedDerivative(q,I(.5),old,young,regular,v,sign));
        overlap(quartetFoldSpeedDerivative(I(0),I(.5),g(I(2)),g(I(2)),regular,v,sign),
            I(sign)*I(1.5)*g(I(2))/I(2.5));
    }
    Atlas4 atlas;
    for(int k=0;k<64;++k){I t(k/16.,(k+1)/16.),w=I(.25)+t;atlas.cells.push_back({t,w,I(2),I(0),I(k/16.),I(.25+k/16.),I(2)});}
    atlas.endT=I(4);atlas.endW=I(4.25);atlas.index();
    for(int k:{0,1,2}){
        I t(.375,3.125),z=k==0?I(.25)+t:(k==1?I(.25)+I(3)*t:t);
        if(!covers(atlas.query(k,z).t,t))throw std::runtime_error("exact oriented affine-source clock");
    }
    if(!covers(Flight4::cubeRoot(I(8)),I(2)))throw std::runtime_error("outward cube root");
    Quartet4 box(.03125);
    const std::array<double,4> sites{-2.15625,-.09375,.15625,2.09375};
    const std::array<int,4> charges{1,-1,-1,1},orientation{1,-1,1,-1},classes{0,1,1,0};
    for(int i=0;i<4;++i){
        I expected(0);for(int j=0;j<4;++j)if(i!=j)
            expected=expected+I(orientation[i]*charges[i]*charges[j]*(sites[i]>sites[j]?1:-1))*g(I(std::abs(sites[i]-sites[j])));
        if(!covers(box.initial(classes[i],I(0),box.x[classes[i]],I(0)).a,expected))
            throw std::runtime_error("independently displaced sites exceed launch envelope");
    }
    std::cout<<"stationary symmetric and independent-site rows, three affine clocks, two signed quadratic folds, outward cube root passed\n";
}
int main(int argc,char** argv){
    std::cout<<std::setprecision(17);
    if(argc==2&&std::string(argv[1])=="--controls"){controls4();return 0;}
    if(argc<2||argc>5)return 2;int div=std::stoi(argv[1]);if(div<4096||(div&(div-1)))return 2;
    int stop=argc>=3?std::stoi(argv[2]):13;if(stop<8||stop>24)return 2;
    int bits=argc>=4?std::stoi(argv[3]):0;if((bits!=0&&bits<16)||bits>48)return 2;
    int splits=argc==5?std::stoi(argv[4]):0;if(splits<0||splits>64||(splits&&bits))return 2;
    Quartet4 r(bits?std::ldexp(1.,-bits):0);r.regular(div);
    Path4 outer(r,0),inner(r,1);outer.newborn(div,2.464052);inner.newborn(div,2.464052);
    I when=Flight4::crossing(outer,inner,I(2.46401,2.46405));
    std::cout<<"counterpropagating contact "<<when<<" inner q "<<inner.contactQ(when)<<" outer q "<<outer.contactQ(when)<<"\n";
    Flight4 flight(outer,inner,div,when);
    outer.cutQ=outer.contactQ(when);inner.cutQ=inner.contactQ(when);
    auto cfI=flight.fold(1,outer,when,outer.cutQ,false,1);
    auto cfO=flight.fold(0,inner,when,inner.cutQ,false,1);
    flight.advanceW(1,true,cfI,0,26);
    flight.advanceW(0,false,cfO,0,3.26);
    I outerContact=Flight4::crossing(outer,outer,I(3.215,3.252));
    I sourceW=outer.atlas.Wtime(outerContact),outerV=outer.atlas.query(2,outerContact).v;
    I ownQ=r.b[0]-r.pre[0].invert(1,-sourceW).t;
    std::cout<<"outer mutual contact "<<outerContact<<" each oriented w "<<sourceW<<" v "<<outerV<<"\n";
    auto selfFold=flight.fold(0,outer,outerContact,ownQ,true,-1,outerV);
    auto creation=flight.advanceW(0,true,selfFold,2,0);
    auto final=flight.parallel(creation,stop);flight.entrance(final,stop);
    if(splits)flight.tighten(creation,splits);

}
