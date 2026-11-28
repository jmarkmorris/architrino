// Research-only response evaluated on the certified EOM solver's retarded brackets.
#include "architrino/eom/ExactPairBatch.hpp"
#include "architrino/eom/History.hpp"
#include <cmath>
#include <iomanip>
#include <iostream>
#include <fstream>
#include <numbers>
#include <sstream>
#include <stdexcept>
#include <vector>

namespace e = architrino::eom;
using I=e::Interval;
using Vec=e::IntervalVector;
std::string tok(double v){
    std::ostringstream s; s<<std::setprecision(17)<<v; return s.str();
}
Vec pos(const e::RetainedHistory& path, const I& t){
    auto analytic=path.uniform_circular_analytic_state(t);
    return analytic?analytic->position:path.position_hull(t);
}
Vec vel(const e::RetainedHistory& path, const I& t){
    auto analytic=path.uniform_circular_analytic_state(t);
    return analytic?analytic->velocity:path.velocity_hull(t);
}
struct Result { Vec a; int roots; double width; std::vector<I> ages; };
Result row(const e::RetainedHistory& receiver,const e::RetainedHistory& source,
           int sign,const std::string& lower,const std::string& tolerance,int expected,
           const std::string& upper="0"){
    auto cert=e::certify_exact_pair({
        .row_id=receiver.history_id()+"<-"+source.history_id(),
        .receiver=&receiver,.source=&source,
        .receiver_path_id=receiver.history_id(),.source_path_id=source.history_id(),
        .reception_time="0",.search_lower=lower,.search_upper=upper,
        .field_speed="1",.root_tolerance=tolerance
    });
    if(cert.status!="certified_complete" || !cert.root_free_complement)
        throw std::runtime_error(cert.row_id+" "+cert.status+" "+cert.failure_code+" "+cert.diagnostic_detail);
    I zero=I::point(0),one=I::point(1);
    if(expected>=0 && int(cert.roots.size())!=expected) throw std::runtime_error("unexpected number of roots in "+cert.row_id);
    Result result{{zero,zero,zero},int(cert.roots.size()),0,{}};
    for(const auto& root:cert.roots){
        I s(I::decimal_token(root.lower).lower(),I::decimal_token(root.upper).upper());
        auto r=e::subtract(pos(receiver,zero),pos(source,s));
        auto source_v=vel(source,s);
        I R=e::norm(r);
        I J=e::interval_absolute(one-e::dot(e::divide(r,R),source_v));
        if(J.lower()<=0) throw std::runtime_error("unresolved source weight");
        I base=one+e::interval_square(R);
        result.a=e::add(result.a,e::scale(I::point(sign)/(base*e::interval_sqrt(base)*J),r));
        result.width=std::max(result.width,s.width());
        result.ages.push_back(zero-s);
    }
    return result;
}
e::RetainedHistory stationary(const std::string& id,const std::string& x){
    std::array<std::string,4> zero{"0","0","0","0"};
    return e::RetainedHistory(id,{e::CubicHistorySegment("-4","0",{{{x,"0","0","0"},zero,zero}})});
}
void controls(){
    auto a=stationary("a","1.125"),b=stationary("b","0");
    auto d=row(a,b,-1,"-4","1e-10",1);
    double expect=-1.125/std::pow(1+1.125*1.125,1.5);
    if(!(d.a[0].lower()<=expect && expect<=d.a[0].upper() && d.a[1].contains_zero()
            && row(a,a,1,"-4","1e-10",0).roots==0 && d.roots==1))
        throw std::runtime_error("stationary pair control failed");
    std::cout<<"Known stationary pair analytic acceleration, one past partner root and zero self roots passed\n";
}
e::RetainedHistory affine(const std::string& id,int depth,double speed,double lag,double height){
    std::array<std::string,4> x{tok(-depth*speed-lag),tok(speed),"0","0"};
    std::array<std::string,4> y{tok(height),"0","0","0"},z{"0","0","0","0"};
    return e::RetainedHistory(id,{e::CubicHistorySegment(std::to_string(-depth),"0",{x,y,z})});
}
void translating(double speed,double lag,double height,const std::string& tolerance,bool known){
    if(speed<=1 || lag<=0 || lag*lag<=(speed*speed-1)*height*height)
        throw std::runtime_error("geometry outside regular trailing cone");
    int depth=static_cast<int>(std::ceil(lag/(speed-1)+3));
    auto leader=affine("leader",depth,speed,0,0);
    auto trailer=affine("trailer",depth,speed,lag,height);
    std::string start=std::to_string(-depth);
    row(leader,leader,1,start,tolerance,0);
    row(trailer,trailer,1,start,tolerance,0);
    row(leader,trailer,-1,start,tolerance,0);
    auto to_trailer=row(trailer,leader,-1,start,tolerance,2);
    if(known){
        // U=2, lag=3, both roots at integer times. The incident vectors
        // are (3,0,0) and (-1,0,0), with absolute Jacobians 1 and 3.
        double ax=-3/std::pow(10.,1.5)+1/(3*std::sqrt(8.));
        std::vector<double> ages;
        for(auto a:to_trailer.ages)ages.push_back(a.midpoint());
        std::sort(ages.begin(),ages.end());
        if(std::abs(ages.at(0)-1)>1e-9 || std::abs(ages.at(1)-3)>1e-9 ||
           ax<to_trailer.a[0].lower() || ax>to_trailer.a[0].upper())
            throw std::runtime_error("two-root known solution failed");
        std::cout<<"Exact roots 1 and 3, all four directed pair counts, and signed-vector acceleration passed\n";
        return;
    }
    std::cout<<std::setprecision(17)<<"U,lag,height,self_leader,self_trailer,into_leader,into_trailer,ax_lo,ax_hi,ay_lo,ay_hi,az_lo,az_hi,first_age_lo,first_age_hi,second_age_lo,second_age_hi\n";
    std::cout<<speed<<","<<lag<<","<<height<<",0,0,0,2";
    for(auto a:to_trailer.a)std::cout<<","<<a.lower()<<","<<a.upper();
    for(auto a:to_trailer.ages)std::cout<<","<<a.lower()<<","<<a.upper();
    std::cout<<"\n";
}
void finite_coast(double U,int L,double D,const std::string& tol){
    if(U<=1 || (U-1)*L<=D+1+U)throw std::runtime_error("uncleared launch interval");
    int depth=static_cast<int>(std::ceil(U*(L+.5)+D+L+4));
    auto history=[&](std::string id,double offset){
        double old=-U*(L+.5)+offset;
        using Cubic=std::array<std::string,4>;
        Cubic zero{"0","0","0","0"};
        std::vector<e::CubicHistorySegment> segs;
        auto add=[&](double a,double b,Cubic x,bool rounded=false){
            auto err=rounded?tok(2e-13*(1+std::abs(old)+U)):"0";
            segs.emplace_back(tok(a),tok(b),e::CubicCoefficientTokens{x,zero,zero},err,err);
        };
        add(-depth,-L-1,{tok(old),"0","0","0"});
        add(-L-1,-L-.5,{tok(old),"0","0",tok(2*U/3)},true);
        add(-L-.5,-L,{tok(old+U/12),tok(U/2),tok(U),tok(-2*U/3)},true);
        add(-L,0,{tok(-U*L+offset),tok(U),"0","0"});
        return e::RetainedHistory(id,std::move(segs));
    };
    auto leader=history("leader",0.),trailer=history("trailer",-D);
    const e::RetainedHistory* pair[2]={&leader,&trailer};
    std::cout<<std::setprecision(17)<<"target,source,roots,ax_lo,ax_hi,ordered_brackets_in_age\n";
    for(int i:{0,1})for(int j:{0,1}){
        auto r=row(*pair[i],*pair[j],i==j?1:-1,std::to_string(-depth),tol,(i==1 && j==0)?3:1);
        std::cout<<pair[i]->history_id()<<","<<pair[j]->history_id()<<","<<r.roots<<","<<r.a[0].lower()<<","<<r.a[0].upper();
        for(auto a:r.ages)std::cout<<","<<a.lower()<<","<<a.upper();
        std::cout<<"\n";
    }
}
void exact_trace(const std::string& file,const std::string& tol,bool spatial,const std::string& signs="+-",bool prefix=false){
    std::ifstream input(file);
    if(signs.empty()||signs.find_first_not_of("+-")!=std::string::npos)throw std::runtime_error("invalid polarities");
    int count=static_cast<int>(signs.size());
    std::vector<std::vector<e::CubicHistorySegment>> s(count);
    std::string line,earliest,last_start;
    while(std::getline(input,line)){
        std::istringstream data(line);std::string a,b;
        if(!(data>>a>>b))throw std::runtime_error("invalid exact segment");
        if(earliest.empty())earliest=a;
        last_start=a;
        for(int j=0;j<count;j++){
            e::CubicCoefficientTokens coeff;
            for(int k=0;k<3;k++)for(auto& token:coeff[k]){
                token="0";
                if((k==0||spatial)&&!(data>>token))throw std::runtime_error("invalid exact cubic");
            }
            s[j].emplace_back(a,b,coeff);
        }
    }
    std::vector<e::RetainedHistory> histories;
    for(int j=0;j<count;j++)histories.emplace_back("member-"+std::to_string(j),std::move(s[j]));
    for(int i=0;i<count;i++)for(int j=0;j<count;j++){
        // The explicit prefix mode checks only the declared earlier search interval.
        // Its caller owns the mathematical exclusion of the final panel.
        std::string upper=prefix?last_start:"0";
        if(i==j && earliest!=last_start){
            auto v=histories[j].velocity_hull(I(I::decimal_token(last_start).lower(),0));
            // A subwake segment has no self chord. A forward or backward
            // superwake component excludes a chord by projection alone.
            if(e::norm(v).upper()<1)upper=last_start;
            for(const auto& vk:v)if(vk.lower()>1||vk.upper()<-1)upper=last_start;
        }
        auto each=row(histories[i],histories[j],signs[i]==signs[j]?1:-1,earliest,tol,-1,upper);
        std::cout<<std::setprecision(17)<<i<<","<<j<<","<<each.roots<<","<<each.a[0].lower()<<","<<each.a[0].upper();
        if(spatial)for(int k=1;k<3;k++)std::cout<<","<<each.a[k].lower()<<","<<each.a[k].upper();
        for(const auto& age:each.ages)std::cout<<","<<age.lower()<<","<<age.upper();
        std::cout<<std::endl;
    }
}
int main(int argc,char** argv){
    if(argc==2 && std::string(argv[1])=="--controls"){
        controls();translating(2,3,0,"1e-10",true);
        return 0;
    }
    if(argc==4 && (std::string(argv[1])=="--exact-trace"||std::string(argv[1])=="--spatial-trace")){
        exact_trace(argv[2],argv[3],std::string(argv[1])=="--spatial-trace");return 0;
    }
    if(argc==6 && (std::string(argv[1])=="--ensemble-trace" || std::string(argv[1])=="--prefix-ensemble-trace")){
        exact_trace(argv[2],argv[3],std::stoi(argv[5])==3,argv[4],std::string(argv[1])=="--prefix-ensemble-trace");return 0;
    }
    if(argc==6 && std::string(argv[1])=="--translating"){
        translating(std::stod(argv[2]),std::stod(argv[3]),std::stod(argv[4]),argv[5],false);return 0;
    }
    if(argc==6 && std::string(argv[1])=="--finite-coast"){
        finite_coast(std::stod(argv[2]),std::stoi(argv[3]),std::stod(argv[4]),argv[5]);return 0;
    }
    if(argc!=7){std::cerr<<"Usage: count radius speed omega max-history-step root-tolerance\n";return 2;}
    int n=std::stoi(argv[1]); if(n<4 || n%2!=0)return 2;
    std::string lower=std::to_string(-std::ceil(2*std::stod(argv[2])+2));
    std::vector<e::RetainedHistory> paths;
    for(int j=0;j<n;j++)
        paths.push_back(e::RetainedHistory::uniform_circular("p"+std::to_string(j),
            {lower,"0",argv[5],argv[2],"0",argv[4],argv[3],tok(2*std::numbers::pi*j/n)}));
    std::cout<<std::setprecision(17)<<"receiver,partner_roots,self_roots,max_root_width,dx_lo,dx_hi,dy_lo,dy_hi,dz_lo,dz_hi\n";
    for(int i=0;i<n;i++){
        auto z=I::point(0);Vec a{z,z,z};int roots=0,self=0;double width=0;
        for(int j=0;j<n;j++){
            auto each=row(paths[i],paths[j],((i+j)%2)?-1:1,lower,argv[6],i==j?0:1);
            a=e::add(a,each.a); if(i==j)self+=each.roots;else roots+=each.roots;
            width=std::max(width,each.width);
        }
        auto d=e::subtract(a,paths[i].uniform_circular_analytic_state(z)->acceleration);
        std::cout<<i<<","<<roots<<","<<self<<","<<width;
        for(const auto& c:d) std::cout<<","<<c.lower()<<","<<c.upper();
        std::cout<<"\n";
    }
}
