// Exact permutation/reflection reduction for an alternating d-dimensional 2^d block.
// Complete past is either stationary or affine through a simultaneous common contact.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <vector>

using F = long double;
struct Node { F t, a, v; };
struct Rates { F a, v; };

static Node cubic(Node l, Node r, F t) {
    F dt = r.t-l.t;
    if (dt==0 || t<=l.t) return l;
    if (t>=r.t) return r;
    F u=(t-l.t)/dt, b=(r.a-l.a)/dt;
    F c=3*b-2*l.v-r.v, d=l.v+r.v-2*b;
    return {t, l.a+dt*u*(l.v+u*(c+u*d)), l.v+u*(2*c+3*u*d)};
}
static int choose(int n,int k) {
    if(k<0 || k>n) return 0;
    if(n==2 && k==1) return 2;
    return 1;
}
struct Field {
    int dim;
    std::vector<Node> knots;
    F worstResidual=0, maxSpeed=0;
    Node sample(F s,Node trial) const {
        if(s<=0) return {s,knots[0].a+knots[0].v*s,knots[0].v};
        if(s>knots.back().t) return cubic(knots.back(),trial,s);
        auto it=std::lower_bound(knots.begin(),knots.end(),s,[](Node l,F t){return l.t<t;});
        if(it==knots.begin()) return *it;
        return cubic(*(it-1),*it,s);
    }
    F accel(Node now) {
        F sum=0;
        if(now.a==0) return 0;
        for(int k=1;k<=dim;++k) {
            F tau=std::sqrt(F(k))*std::abs(now.a);
            Node past{};
            F plus=0,minus=0,r=0,jac=0;
            for(int n=0;n<65;++n) {
                past=sample(now.t-tau,now);
                plus=(now.a+past.a)/2;
                minus=(now.a-past.a)/2;
                r=std::hypot(std::sqrt(F(k))*plus,std::sqrt(F(dim-k))*minus);
                if(r==0) throw std::runtime_error("nonzero receiver with singular chord");
                jac=1-past.v*((dim-k)*minus-k*plus)/(2*r);
                if(!(jac>0)) throw std::runtime_error("subwake chart left");
                F residual=tau-r;
                if(std::abs(residual)<=1e-17L*(1+r) || n==64) {
                    worstResidual=std::max(worstResidual,std::abs(residual));
                    if (std::abs(residual)>5e-14L*(1+r)) throw std::runtime_error("no root convergence");
                    break;
                }
                tau-=residual/jac;
            }
            F magnitude=1+r*r;
            F signedFactor=(k%2?-2:2)/(magnitude*std::sqrt(magnitude)*jac);
            sum+=signedFactor*(choose(dim-1,k-1)*plus+choose(dim-1,k)*minus);
        }
        return sum;
    }
    Rates slopes(Node n) { return {n.v,accel(n)}; }
    void step(F h) {
        Node l=knots.back();
        auto add=[l](F t,Rates r){return Node{l.t+t,l.a+t*r.a,l.v+t*r.v};};
        auto k1=slopes(l), k2=slopes(add(h/2,k1)), k3=slopes(add(h/2,k2)), k4=slopes(add(h,k3));
        Node next=add(h,{(k1.a+2*k2.a+2*k3.a+k4.a)/6,(k1.v+2*k2.v+2*k3.v+k4.v)/6});
        maxSpeed=std::max(maxSpeed,std::abs(next.v)*std::sqrt(F(dim))/2);
        if(maxSpeed>=.95L) throw std::runtime_error("subwake chart speed safety margin reached");
        knots.push_back(next);
    }
};
int main(int argc,char**argv) {
    if(argc!=8) {std::cerr<<"dimension initial-side initial-rate stop max-step stride output-prefix\n"; return 2;}
    Field f{std::atoi(argv[1]),{}};
    F a=std::strtold(argv[2],0),v=std::strtold(argv[3],0),stop=std::strtold(argv[4],0),
      maxStep=std::strtold(argv[5],0), stride=std::strtold(argv[6],0);
    if(f.dim<1 || f.dim>3 || maxStep<=0 || stride<=0 || stop<0) return 2;
    f.knots.push_back({0,a,v});
    std::ofstream trace(std::string(argv[7])+".csv"), events(std::string(argv[7])+"-events.csv");
    trace<<"t,a,v,accel\n"<<std::setprecision(20);
    events<<"event,t,side,velocity\n"<<std::setprecision(20);
    F nextOut=0;
    while(true) {
        Node l=f.knots.back();
        if(l.t>=nextOut || l.t>=stop) {
            trace<<l.t<<','<<l.a<<','<<l.v<<','<<f.accel(l)<<'\n';
            nextOut=l.t+stride;
        }
        if(l.t>=stop) break;
        F h=std::min(maxStep,stop-l.t);
        f.step(h);
        Node z=f.knots.back();
        for(int kind=0;kind<2;++kind) {
            auto val=[kind](Node n){return kind==0?n.a:n.v;};
            if(val(l)*val(z)>=0) continue;
            F lt=l.t,rt=z.t;
            for(int i=0;i<70;++i) {
                F m=(lt+rt)/2;
                if(val(cubic(l,z,m))*val(l)>0)lt=m;else rt=m;
            }
            Node hit=cubic(l,z,(lt+rt)/2);
            events<<(kind==0?"contact":"turn")<<','<<hit.t<<','<<hit.a<<','<<hit.v<<'\n';
        }
    }
    std::cout<<std::setprecision(12)<<"d "<<f.dim<<" a0 "<<a<<" end "<<f.knots.back().a<<" velocity "<<f.knots.back().v
             <<" knots "<<f.knots.size()<<" maxSpeed "<<f.maxSpeed<<" rootResidual "<<f.worstResidual<<'\n';
    return 0;
}
