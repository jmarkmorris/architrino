#pragma once

#include "smooth-reception-interval.hpp"
#include <string>
#include <vector>

struct Source {
    I t,v,a;
    bool found=false;
    void include(I time,I speed,I acceleration){
        if(!found){t=time;v=speed;a=acceleration;found=true;}
        else{t=hull(t,time);v=hull(v,speed);a=hull(a,acceleration);}
    }
};
struct Cell3{double start,h;I x0,v0,xt,vt,acc;};
struct ClockCell3{double lo,hi;size_t cell;};
struct History3{
    I initial,initialV;
    std::vector<Cell3> rows;
    std::vector<Source> blocks,largeBlocks;
    std::array<std::vector<ClockCell3>,2> clock;
    std::array<I,2> end;
    std::array<bool,2> stopped{};
    History3(double x=0,double v=0):initial(x),initialV(v),end{-initial,initial}{}
    History3(I x,I v):initial(x),initialV(v),end{-initial,initial}{}
    static int index(int n){return n==1?0:1;}
    void append(const Cell3& c,I endpoint){
        const auto idx=rows.size();rows.push_back(c);
        if(idx%32==0)blocks.emplace_back();
        if(idx%1024==0)largeBlocks.emplace_back();
        I time(c.start,c.start+c.h);
        blocks.back().include(time,c.vt,c.acc);largeBlocks.back().include(time,c.vt,c.acc);
        for(int n:{1,-1}){
            const auto k=index(n);if(stopped[k])continue;
            I J=I(1)-I(n)*c.vt;
            if(J.l<=0){stopped[k]=true;continue;}
            I start=I(c.start)-I(n)*c.x0;
            I finish=I(c.start+c.h)-I(n)*endpoint;
            double lo=start.l,hi=finish.h;
            if(!clock[k].empty()){
                lo=std::max(lo,clock[k].back().lo);
                hi=std::max(hi,clock[k].back().hi);
            }
            if(lo>hi)throw std::runtime_error("empty monotone clock cell");
            clock[k].push_back({lo,hi,idx});end[k]=finish;
        }
    }
    Source range(size_t first,size_t last)const{
        Source out;
        while(first<last){
            if(first%1024==0 && last-first>=1024){auto& b=largeBlocks[first/1024];out.include(b.t,b.v,b.a);first+=1024;}
            else if(first%32==0 && last-first>=32){auto& b=blocks[first/32];out.include(b.t,b.v,b.a);first+=32;}
            else{auto& c=rows[first++];out.include(I(c.start,c.start+c.h),c.vt,c.acc);}
        }
        return out;
    }
    Source invert(int n,I key)const{
        const int k=index(n);Source found;
        I first=-I(n)*initial;
        if(key.l<=first.h){
            I ts=(key+I(n)*initial)/(I(1)-I(n)*initialV);
            if(ts.l<=0)found.include(I(ts.l,std::min(0.,ts.h)),initialV,I(0));
        }
        if(key.h>=first.l){
            if(key.h>end[k].l)throw std::runtime_error("source level "+std::to_string(key.h)+
                " exceeds "+std::to_string(end[k].l)+" on normal "+std::to_string(n)+
                " for origin "+std::to_string(initial.l));
            const auto& data=clock[k];
            auto it=std::lower_bound(data.begin(),data.end(),key.l,
                                     [](const auto& a,double goal){return a.hi<goal;});
            auto finish=std::upper_bound(it,data.end(),key.h,[](double v,const auto& a){return v<a.lo;});
            if(finish-it>20){
                auto full=range(it->cell,(finish-1)->cell+1);
                found.include(full.t,full.v,full.a);return found;
            }
            for(;it!=data.end()&&it->lo<=key.h;++it){
                const auto& c=rows[it->cell];
                I offset=(key-(I(c.start)-I(n)*c.x0))/(I(1)-I(n)*c.vt);
                if(offset.h<0 || offset.l>c.h)continue;
                offset=overlap(offset,I(0,c.h));
                found.include(I(c.start)+offset,overlap(c.vt,c.v0+offset*c.acc),c.acc);
            }
        }
        if(!found.found)throw std::runtime_error("source inversion missed every candidate cell");
        return found;
    }
    Source time(I value)const{
        Source result;
        if(value.l<0)result.include(I(value.l,std::min(value.h,0.)),initialV,I(0));
        if(value.h>=0){
            if(rows.empty()||value.h>rows.back().start+rows.back().h)
                throw std::runtime_error("uncovered absolute-time query");
            auto it=std::lower_bound(rows.begin(),rows.end(),value.l,
                                     [](const auto& row,double goal){return row.start+row.h<goal;});
            auto high=std::upper_bound(it,rows.end(),value.h,[](double v,const auto& a){return v<a.start;});
            if(high-it>16){
                auto full=range(it-rows.begin(),high-rows.begin());
                result.include(overlap(value,full.t),full.v,full.a);return result;
            }
            for(;it!=rows.end()&&it->start<=value.h;++it){
                I delta=overlap(value-I(it->start),I(0,it->h));
                result.include(I(it->start)+delta,overlap(it->vt,it->v0+delta*it->acc),it->acc);
            }
        }
        if(!result.found)throw std::runtime_error("empty absolute-time query");
        return result;
    }
    I position(I value)const{
        bool found=false;I result;
        if(value.l<0){result=initial+I(value.l,std::min(value.h,0.))*initialV;found=true;}
        if(value.h>=0){
            if(rows.empty()||value.h>rows.back().start+rows.back().h)
                throw std::runtime_error("uncovered absolute position query");
            auto it=std::lower_bound(rows.begin(),rows.end(),value.l,
                                     [](const auto& row,double goal){return row.start+row.h<goal;});
            for(;it!=rows.end()&&it->start<=value.h;++it){
                I dt=overlap(value-I(it->start),I(0,it->h));
                I x=overlap(it->xt,it->x0+dt*it->v0+sq(dt)*it->acc/I(2));
                result=found?hull(result,x):x;found=true;
            }
        }
        if(!found)throw std::runtime_error("empty absolute position query");
        return result;
    }
    I clockAt(int normal,I value)const{
        if(value.l<value.h && !stopped[index(normal)])
            return hull(clockAt(normal,I(value.l)),clockAt(normal,I(value.h)));
        bool found=false;I result;
        if(value.l<=0){
            result=-I(normal)*initial+I(value.l,std::min(0.,value.h))*(I(1)-I(normal)*initialV);found=true;
        }
        if(value.h>=0){
            if(rows.empty()||value.h>rows.back().start+rows.back().h)throw std::runtime_error("absolute clock outside history");
            auto it=std::lower_bound(rows.begin(),rows.end(),value.l,[](const auto& c,double t){return c.start+c.h<t;});
            for(;it!=rows.end()&&it->start<=value.h;++it){
                I delta=overlap(value-I(it->start),I(0,it->h));
                I k=I(it->start)-I(normal)*it->x0+delta*(I(1)-I(normal)*it->vt);
                result=found?hull(result,k):k;found=true;
            }
        }
        if(!found)throw std::runtime_error("empty absolute clock query");
        return result;
    }
};

I kernelPrime(I d){
    I base=I(1)+sq(d);
    return (I(1)-I(2)*sq(d))/(base*base*rt(base));
}
struct Evaluation3{I a,jerk;};
I signedKernel(I age){
    if(age.h<0)return -g(-age);
    if(age.l<0)return hull(-g(I(0,-age.l)),g(I(0,age.h)));
    return g(age);
}
struct YoungCell{I q,t,w,v,j,p,gamma,tau,acc,leftT,leftW,leftV,leftTau,leftGamma;};
