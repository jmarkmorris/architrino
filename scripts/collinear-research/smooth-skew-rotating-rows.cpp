// Complete root census of a rigid two-member rotating history, for research fits.
// beta_i=omega R_i; the point trigonometric calculation is a candidate search.
#include <algorithm>
#include <array>
#include <cmath>
#include <limits>
#include <vector>

namespace {
const double pi=std::acos(-1.);
template<class G> double bisect(G f,double lo,double hi) {
    bool start=f(lo)>0;
    for(int i=0;i<62;++i){
        double mid=(lo+hi)/2;if(mid==lo||mid==hi)break;
        if((f(mid)>0)==start)lo=mid;else hi=mid;
    }
    return (lo+hi)/2;
}
void unique(std::vector<double>& t) {
    std::sort(t.begin(),t.end());
    t.erase(std::unique(t.begin(),t.end(),[](double a,double b){return std::abs(a-b)<2e-13;}),t.end());
}
template<class G> std::vector<double> rootsBetween(G f,const std::vector<double>& knots,double epsilon) {
    std::vector<double> result;
    double prev=f(knots[0]);
    if(std::abs(prev)<=epsilon)result.push_back(knots[0]);
    for(size_t i=1;i<knots.size();++i) {
        double now=f(knots[i]);
        if((now>0)!=(prev>0) && std::abs(now)>epsilon && std::abs(prev)>epsilon)
            result.push_back(bisect(f,knots[i-1],knots[i]));
        if(std::abs(now)<=epsilon)result.push_back(knots[i]);
        prev=now;
    }
    unique(result);return result;
}
std::vector<double> hitAngles(double a,double b,double phase,bool self) {
    const double low=std::abs(a-b),high=a+b,B=a*b;
    if(self && a<=1)return {};
    auto G=[&](double u){return u-B*std::sin(u+phase);};
    auto F=[&](double u){double s=std::sin((u+phase)/2);return (u-low)*(u+low)-4.*B*s*s;};
    std::vector<double> knots{low,high};
    if(B>=1) {
        double c=std::acos(1/B);
        for(int k=(int)std::floor((low+phase)/(2*pi))-1;k<=(int)std::ceil((high+phase)/(2*pi))+1;++k)
            for(double key:{2*pi*k-phase-c,2*pi*k-phase+c})if(key>low&&key<high)knots.push_back(key);
    }
    unique(knots);
    auto turning=rootsBetween(G,knots,1e-14);
    turning.push_back(low);turning.push_back(high);unique(turning);
    auto hits=rootsBetween(F,turning,3e-15*(1+B));
    if(self&&!hits.empty() && hits.front()<1e-12)hits.erase(hits.begin());
    return hits;
}
}

extern "C" int circle_hits(double a,double b,double phase,int self,double* coordinate,int limit) {
    auto hits=hitAngles(a,b,phase,self);
    if(hits.size()>(size_t)limit)return -1;
    std::copy(hits.begin(),hits.end(),coordinate);return (int)hits.size();
}

extern "C" int circle_balance(double beta0,double beta1,double phase,double omega,double* output) {
    if(!(beta0>0&&beta1>0&&omega>0))return -1;
    const double beta[]={beta0,beta1},angles[]={0,phase};
    int n=0;
    for(int i=0;i<2;++i) {
        double residual[2]{1,0};
        for(int j=0;j<2;++j) {
            const double delta=angles[i]-angles[j],sigma=i==j?1:-1;
            auto hits=hitAngles(beta[i],beta[j],delta,i==j);
            for(double u:hits) {
                const double theta=delta+u, tangent=std::sin(theta);
                const double factor=std::abs(1-beta[i]*beta[j]*tangent/u);
                if(u<=0||!(factor>1e-10))return -1;
                const double age=u/omega;
                const double v=sigma/(factor*std::pow(1+age*age,1.5)*omega*omega);
                residual[0]+=v*(1-beta[j]/beta[i]*std::cos(theta));
                residual[1]+=v*beta[j]/beta[i]*tangent;
                ++n;
            }
        }
        output[2*i]=residual[0];output[2*i+1]=residual[1];
    }
    return n;
}
