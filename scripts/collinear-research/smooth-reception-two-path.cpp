// Weak, piecewise-affine two-path research instrument, c_f=K=ell=1.
// Integrate the unchanged universal smooth reception over each time panel.
// Every source segment and propagation direction is eligible. Clock sectors
// accelerate the complete interval search. No event bounce or velocity reset.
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

using Pair=std::array<double,2>;
const double inf=std::numeric_limits<double>::infinity();
struct Knot { double t;Pair x,v; };
struct Sector {size_t start,end;bool rising;};
struct Mark { int emitter,dir;double t,level; };
struct Outcome {
    std::string stop="horizon";int births=0,folds=0,contacts=0,coTurns=0;
    double firstBoth=-1,lastTurn=-1,minEventTrans=inf,minMixed=inf,
           lastE=0,lastMargin=0,coGap=0,coLeader=0,limitRel=0,
           tailMinGap=inf,tailMaxGap=0;
};

double kernel(double d) {return d/std::pow(1+d*d,1.5);}
double meanKernel(double d0,double d1) {
    const double a=std::hypot(1.,d0),b=std::hypot(1.,d1);
    return (d0+d1)/(a*b*(a+b));
}

// Integrated acceleration over a receiver time panel and one affine source
// piece, expressed by a reference point and finite or infinite source bounds.
double impulse(double t,double x,double vr,double h,double sref,double xs,double vs,
               double slo,double shi,int n,int polarity) {
    const double mr=1-n*vr, ms=1-n*vs;
    if(ms==0) throw std::runtime_error("exactly flat trial source-clock panel");
    const double diff=(t-sref)-n*(x-xs);
    double lo=0,hi=h;
    const double point=sref+diff/ms, slope=mr/ms;
    if(slope==0) {if(point<slo||point>shi)return 0;}
    else {
        double u0=(slo-point)/slope,u1=(shi-point)/slope;
        if(u0>u1)std::swap(u0,u1);
        lo=std::max(lo,u0);hi=std::min(hi,u1);
    }
    if(!(hi>lo))return 0;
    double d0=(t-sref)-diff/ms+(1-slope)*lo;
    double d1=(t-sref)-diff/ms+(1-slope)*hi;
    if(d0<=0 && d1<=0)return 0;
    if(d0<0) {lo+=(hi-lo)*(-d0)/(d1-d0);d0=0;}
    if(d1<0) {hi=lo+(hi-lo)*d0/(d0-d1);d1=0;}
    return polarity*n*(hi-lo)*meanKernel(d0,d1)/std::abs(ms);
}

class Paths {
    double h;
    std::vector<Knot> knots;
    std::vector<Pair> slopes;
    std::array<std::array<std::vector<Sector>,2>,2> sectors;
    std::vector<Mark> turns;
    double clock(size_t k,int member,int n) const {
        return knots[k].t-n*knots[k].x[member];
    }
    size_t below(const Sector& block,int j,int n,double z) const {
        size_t a=block.start,b=block.end;
        while(a+1<b) {
            const size_t k=(a+b)/2;
            if((clock(k,j,n)<=z)==block.rising)a=k;else b=k;
        }
        return a;
    }
    double ledger(const Pair& speed,int i,int j,int n) const {
        const auto& k=knots.back();const double vr=speed[i],s= i==j?1:-1;
        const auto& initial=knots.front();
        const double initialPart=impulse(k.t,k.x[i],vr,h,0,initial.x[j],initial.v[j],-inf,0,n,s);
        double total=initialPart;
        const double z0=k.t-n*k.x[i], z1=z0+(1-n*vr)*h;
        const auto& blocks=sectors[j][n==1?1:0];
        for(const auto& block:blocks) {
            const double c0=clock(block.start,j,n), c1=clock(block.end,j,n);
            const double low=std::max(std::min(c0,c1),std::min(z0,z1));
            const double high=std::min(std::max(c0,c1),std::max(z0,z1));
            if(high<low || (low==high && z0!=z1)) continue;
            const size_t first=below(block,j,n,block.rising?low:high);
            const size_t last=below(block,j,n,block.rising?high:low);
            for(size_t q=first;q<=last;++q) {
                const auto& old=knots[q];
                total+=impulse(k.t,k.x[i],vr,h,old.t,old.x[j],slopes[q][j],old.t,knots[q+1].t,n,s);
            }
        }
        if(i!=j) total+=impulse(k.t,k.x[i],vr,h,k.t,k.x[j],speed[j],k.t,k.t+h,n,-1);
        return total;
    }
public:
    Paths(double gap,double vleft,double vright,double step):h(step) {
        knots.push_back({0,{0,gap},{vleft,vright}});
    }
    Pair impulses(const Pair& speed) const {
        Pair out{0,0};
        for(int i=0;i<2;++i)for(int j=0;j<2;++j)for(int n:{-1,1})out[i]+=ledger(speed,i,j,n);
        return out;
    }
    const Knot& current() const {return knots.back();}
    bool next(Outcome& out,std::ostream* events) {
        const auto k=knots.back();Pair avg=k.v;
        if(slopes.size()>0) for(int i=0;i<2;++i) avg[i]=2*k.v[i]-slopes.back()[i];
        auto residual=[&](const Pair& p) {const auto I=impulses(p);
            return Pair{p[0]-k.v[0]-.5*I[0],p[1]-k.v[1]-.5*I[1]};};
        auto size=[](const Pair& a){return std::max(std::abs(a[0]),std::abs(a[1]));};
        bool solved=false;
        for(int q=0;q<24;++q) {
            const auto R=residual(avg); const double err=size(R);
            if(err<=2e-13*(1+size(avg))) {solved=true;break;}
            if(q<4) {for(int i=0;i<2;++i)avg[i]-=R[i];continue;}
            double J[2][2];
            for(int j=0;j<2;++j) {
                Pair probe=avg;const double delta=std::max(5e-9,std::abs(avg[j])*2e-8);
                probe[j]+=delta;const auto r=residual(probe);
                for(int i=0;i<2;++i)J[i][j]=(r[i]-R[i])/delta;
            }
            const double det=J[0][0]*J[1][1]-J[0][1]*J[1][0];
            Pair update=R;
            if(std::abs(det)>1e-9)
                update={(J[1][1]*R[0]-J[0][1]*R[1])/det,(-J[1][0]*R[0]+J[0][0]*R[1])/det};
            bool improved=false;
            for(double a=1;a>.001;a*=.5) {
                Pair trial{avg[0]-a*update[0],avg[1]-a*update[1]};
                if(size(residual(trial))<err) {avg=trial;improved=true;break;}
            }
            if(!improved) break;
        }
        if(!solved) {out.stop="panel_iteration";return false;}
        Pair v1,x1;const double t1=knots.size()*h;
        for(int i=0;i<2;++i){v1[i]=2*avg[i]-k.v[i];x1[i]=k.x[i]+h*avg[i];}
        auto log=[&](const char* name,double time,int i,int n,double trans) {
            if(events)*events<<name<<','<<time<<','<<i<<','<<n<<','<<trans<<','<<k.x[0]<<','<<k.x[1]<<','<<k.v[0]<<','<<k.v[1]<<'\n';
        };
        for(const auto& mark:turns) {
            const int i=1-mark.emitter,n=mark.dir;
            const double ca=k.t-n*k.x[i],cb=t1-n*x1[i];
            if((ca<mark.level)!=(cb<mark.level) && cb!=ca) {
                const double alpha=(mark.level-ca)/(cb-ca),tt=k.t+h*alpha;
                if(tt>mark.t && tt>=k.t && tt<=t1) {
                    const double val=std::abs(1-n*(k.v[i]+alpha*(v1[i]-k.v[i])));
                    out.minEventTrans=std::min(out.minEventTrans,val);
                    ++out.folds;log("partner_fold",tt,i,n,val);
                }
            }
        }
        for(int i=0;i<2;++i)for(int n:{-1,1}) {
            if(n*k.v[i]<1 && n*v1[i]>=1) {
                const double alpha=(n-k.v[i])/(v1[i]-k.v[i]);
                const double tt=k.t+h*alpha,xx=k.x[i]+h*alpha*avg[i];
                turns.push_back({i,n,tt,tt-n*xx});++out.births;log("wake_birth",tt,i,n,0);
            }
            if(n*k.v[i]>1 && n*v1[i]<=1) {
                const double tt=k.t+h*(n-k.v[i])/(v1[i]-k.v[i]);
                log("downward_wake",tt,i,n,0);out.stop="downward_wake";
            }
            const bool rising=(1-n*avg[i])>0;
            auto& block=sectors[i][n==1?1:0];const auto idx=knots.size()-1;
            if(block.empty() || block.back().rising!=rising) block.push_back({idx,idx+1,rising});
            else block.back().end=idx+1;
        }
        const double oldGap=k.x[1]-k.x[0],newGap=x1[1]-x1[0];
        if((newGap<0)!=(oldGap<0)) {
            double alpha=oldGap/(oldGap-newGap);++out.contacts;log("contact",k.t+h*alpha,-1,0,std::abs(v1[0]-v1[1]));
        }
        const int orient=std::min(v1[0],v1[1])>1?1:(std::max(v1[0],v1[1])< -1?-1:0);
        if(orient) {
            if(out.firstBoth<0) {out.firstBoth=t1;log("both_superwake",t1,-1,orient,0);}
            const int lead=orient*newGap>0?1:0,trailer=1-lead;
            const double U=orient*v1[lead],D=std::abs(newGap),rel=orient*(v1[lead]-v1[trailer]);
            const double w=U-1,z=U+1,a=std::cbrt(w*w),b=std::cbrt(z*z);
            const double dstar=std::sqrt(a*b*(a+b));
            const auto V=[&](double d){return w/std::hypot(w,d)-z/std::hypot(z,d);};
            out.coGap=D;out.coLeader=U;out.lastE=.5*rel*rel+V(D);
            out.limitRel=std::sqrt(std::max(0.,2*(out.lastE-V(dstar))));
            out.lastMargin=U-1-out.limitRel;
            if((k.v[1]-k.v[0])*(v1[1]-v1[0])<0) {++out.coTurns;out.lastTurn=t1;log("relative_turn",t1,lead,orient,D);}
        }
        slopes.push_back(avg);knots.push_back({t1,x1,v1});
        return out.stop=="horizon";
    }
};

void control(const char* name,double err,double tol) {
    std::cout<<name<<','<<err<<','<<tol<<'\n';if(!(std::abs(err)<=tol))throw std::runtime_error(name);
}
void known() {
    // Analytic independent affine arrivals, including historical/current panel
    // partitions and a self diagonal. Unit-coupling stationary pair.
    Paths rest(2,0,0,.01);auto I=rest.impulses({0,0});
    control("held left impulse",I[0]-.01*kernel(2),3e-15);
    control("held right impulse",I[1]+.01*kernel(2),3e-15);
    Paths translated(2,2,2,.01);I=translated.impulses({2,2});
    control("coasting leader",I[1],2e-14);
    control("coasting trailer",I[0]-.01*(kernel(2./3)/3-kernel(2)),2e-14);
    const double exact=(1/std::hypot(1.,.25)-1/std::hypot(1.,.8))/(.8-.25);
    control("kernel panel primitive",meanKernel(.25,.8)-exact,2e-15);
    // The source clock t-x(t)=2-C*(t-1)^2/2 has a maximum at one.
    // A stationary receiver at zero sees both positive-directed source roots.
    const double a=.6,b=2.4,t0=1.99,t1=2,dt=t1-t0;
    double expected=0;
    const int nr=10000;double rmax=std::sqrt(dt),rh=rmax/nr;
    for(int j=0;j<=nr;++j) {
        double r=j*rh,t=2-r*r;
        double z=kernel(t-1+r*std::sqrt(2/a))/std::sqrt(2*a)+kernel(t-1-r*std::sqrt(2/b))/std::sqrt(2*b);
        expected+=2*z*(j==0||j==nr?1:(j%2==1?4:2))*rh/3;
    }
    for(int pieces:{1024,4096}) {
        double measured=0;const double h=1./pieces;
        const auto X=[&](double s){double C=s<1?a:b;return s-2+C*(s-1)*(s-1)/2;};
        for(int j=0;j<pieces;++j) {
            const double s=.5+j*h,w=(X(s+h)-X(s))/h;
            measured+=impulse(t0,0,0,dt,s,X(s),w,s,s+h,1,1);
        }
        control("unequal-curvature fold impulse",measured-expected,pieces==1024?2e-6:2e-7);
    }
    const double aa=1,bb=std::cbrt(9.),d=std::sqrt(aa*bb*(aa+bb));
    Paths steady(d,2,2,1./128);Outcome out;
    for(int i=0;i<512;++i) if(!steady.next(out,nullptr))throw std::runtime_error("lost steady pair");
    control("steady superwake relative gap",steady.current().x[1]-steady.current().x[0]-d,2e-12);
}
int main(int argc,char**argv) {
    std::cout<<std::setprecision(16);
    if(argc==2&&std::string(argv[1])=="--controls"){known();return 0;}
    if(argc!=8&&argc!=9) {std::cerr<<"usage: two-path gap v_left v_right h horizon eventfile tracefile [stride]\n";return 2;}
    const double gap=std::stod(argv[1]),vl=std::stod(argv[2]),vr=std::stod(argv[3]),h=std::stod(argv[4]),T=std::stod(argv[5]);
    if(!(gap>0&&h>0&&T>0&&std::abs(vl)<1&&std::abs(vr)<1))return 2;
    std::ofstream events(argv[6]),trace(argv[7]);if(!events||!trace)return 2;
    events<<std::setprecision(17)<<"kind,t,member,dir,value,xleft_start,xright_start,vleft_start,vright_start\n";
    trace<<std::setprecision(17)<<"t,xleft,xright,vleft,vright\n";
    const int stride=argc==9?std::stoi(argv[8]):100;
    Paths paths(gap,vl,vr,h);Outcome out;
    const int steps=std::ceil(T/h);int i=0;
    for(;i<steps;++i) {
        if(!paths.next(out,&events))break;
        const auto& k=paths.current();
        if((i+1)%stride==0)trace<<k.t<<','<<k.x[0]<<','<<k.x[1]<<','<<k.v[0]<<','<<k.v[1]<<'\n';
        if(k.t>.75*T) {
            const double d=std::abs(k.x[1]-k.x[0]);out.tailMinGap=std::min(out.tailMinGap,d);out.tailMaxGap=std::max(out.tailMaxGap,d);
        }
    }
    const auto& k=paths.current();
    std::cout<<gap<<','<<vl<<','<<vr<<','<<h<<','<<T<<','<<out.stop<<','<<k.t<<','<<k.x[0]<<','<<k.x[1]<<','<<k.v[0]<<','<<k.v[1]<<','
             <<out.births<<','<<out.folds<<','<<out.contacts<<','<<out.firstBoth<<','<<out.coTurns<<','<<out.lastTurn<<','<<out.lastE<<','
             <<out.lastMargin<<','<<out.tailMinGap<<','<<out.tailMaxGap<<','<<out.minEventTrans<<'\n';
}
