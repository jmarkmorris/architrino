// Complete regular point-root evaluator for two rotating polygonal rings, including mixed speeds.
#include <algorithm>
#include <array>
#include <cmath>
#include <iostream>
#include <limits>
#include <numbers>
#include <stdexcept>
#include <vector>

namespace {
constexpr double pi=std::numbers::pi;
template<class F> double zero(F f,double lo,double hi,double fl,double fh){
    if(fl==0)return lo;if(fh==0)return hi;
    for(int it=0;it<64;it++){
        double m=(lo+hi)/2, v=f(m);
        if(v==0 || hi-lo<3e-14*(1+std::abs(m)))return m;
        if((v<0)==(fl<0)){lo=m;fl=v;}else{hi=m;fh=v;}
    }
    return (lo+hi)/2;
}
template<class F> std::vector<double> split_zeros(F f,const std::vector<double>& split){
    std::vector<double> output;
    for(size_t i=1;i<split.size();i++){
        double lo=split[i-1],hi=split[i];
        if(hi<=lo)continue;
        double a=f(lo),b=f(hi);
        if(a*b>0)continue;
        double r=zero(f,lo,hi,a,b);
        if(output.empty() || r!=output.back()) output.push_back(r);
    }
    return output;
}
std::vector<double> roots(double target,double emitter,double angle,bool self){
    // alpha = omega*age and |target-emitter| <= alpha <= target+emitter.
    double lo=std::abs(target-emitter),hi=target+emitter,P=target*emitter;
    auto F=[&](double a){
        if(self && a==0)return 0.;
        double s=std::sin((angle-a)/2);
        return (a-lo)*(a+lo)-4*P*s*s;
    };
    auto Fprime=[&](double a){return a+P*std::sin(angle-a);};
    // Half of F'' equals 1-P*cos(angle-alpha). Its explicit zeros make
    // F' monotone on each subinterval and complete the derivative partition.
    std::vector<double> cuts{lo,hi};
    if(P>1){
        double offset=std::acos(1/P);
        int first=int(std::floor((lo-angle-offset)/(2*pi)))-1;
        int last=int(std::ceil((hi-angle+offset)/(2*pi)))+1;
        for(int k=first;k<=last;k++)for(double v:{angle+2*k*pi-offset,angle+2*k*pi+offset}){
            if(lo<v && v<hi)cuts.push_back(v);
        }
    }
    std::sort(cuts.begin(),cuts.end());
    std::vector<double> monotone{lo,hi};
    for(double a:split_zeros(Fprime,cuts))if(lo<a && a<hi)monotone.push_back(a);
    std::sort(monotone.begin(),monotone.end());
    auto result=split_zeros(F,monotone);
    // Axis endpoints form legitimate roots when the ray is exactly diametric.
    // Evaluate tolerance only at noncritical endpoints, not at interior folds.
    for(double a:{lo,hi})if(a>0 && std::abs(F(a))<2e-15*(1+a*a) && std::abs(Fprime(a))>.01){
        if(std::none_of(result.begin(),result.end(),[&](double u){return std::abs(u-a)<1e-12*(1+a);}))result.push_back(a);
    }
    std::sort(result.begin(),result.end());
    if(self && !result.empty() && result[0]==0)result.erase(result.begin());
    return result;
}
}
extern "C" int nested_balance(int n,int alt,int relative,double fast,double slow,double offset,double omega,
                               double* out,int* counts,double* minJ){
    if(n<1 || (alt && n%2) || fast<=0 || slow<=0 || omega<=0 || fast+slow>75) return -1;
    double speeds[2]{fast,slow}, phases[2]{0,offset};
    *minJ=1e100;
    for(int i=0;i<2;i++){
        counts[i]=0;
        double sx=0,sy=0;
        for(int ring=0;ring<2;ring++)for(int j=0;j<n;j++){
            bool self=i==ring && j==0;
            double th=phases[ring]-phases[i]+2*pi*j/n;
            int sign=(i==ring?1:relative)*((alt && j%2)?-1:1);
            for(double a:roots(speeds[i],speeds[ring],th,self)){
                if(!(a>0))return -2;
                double f=th-a,s=std::sin(f),c=std::cos(f);
                double jac=std::abs(1+speeds[i]*speeds[ring]*s/a);
                *minJ=std::min(*minJ,jac);
                if(jac<1e-7)return -3;
                double den=omega*omega+a*a;
                double factor=sign*omega/(speeds[i]*den*std::sqrt(den)*jac);
                sx+=factor*(speeds[i]-speeds[ring]*c);
                sy-=factor*speeds[ring]*s;
                counts[i]++;
            }
        }
        out[2*i]=1+sx;out[2*i+1]=sy;
    }
    return 0;
}
int main(){
    auto self=roots(pi/2,pi/2,0,true);
    if(self.size()!=1 || std::abs(self[0]-pi)>1e-12)return 1;
    auto axis=roots(.5,1.5,1.,false);
    for(auto a:axis)if(std::abs(std::hypot(.5-1.5*std::cos(1-a),1.5*std::sin(1-a))-a)>1e-12)return 2;
    // Two interlaced squares reproduce a single subwake alternating octagon
    // in geometry. As a known independent balance use instead the validated
    // alternating square as two opposite same-polarity diameters.
    double out[4],minj;int count[2];
    int status=nested_balance(2,0,-1,.4086824577102054,.4086824577102054,pi/2,.5962640899779436,out,count,&minj);
    if(status || count[0]!=3 || count[1]!=3 || std::any_of(out,out+4,[](double x){return std::abs(x)>2e-12;}))return 3;
    // Higher-winding self trajectory: three strictly positive self hits at speed 3pi/2.
    if(roots(3*pi/2,3*pi/2,0,true).size()!=3)return 4;
    std::cout<<"Independent square balance, the diametric self ray and three-hit self count passed\n";
}
