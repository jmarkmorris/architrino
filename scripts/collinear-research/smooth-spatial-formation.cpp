// Weak acceleration integral on piecewise affine spatial paths. Positive-delay
// roots only. Each elementary integration cell has a constant branch census.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>

using Real=long double;
struct V { Real x=0,y=0,z=0; };
V operator+(V p,V q){return {p.x+q.x,p.y+q.y,p.z+q.z};}
V operator-(V p,V q){return {p.x-q.x,p.y-q.y,p.z-q.z};}
V operator*(V p,Real k){return {p.x*k,p.y*k,p.z*k};}
Real dot(V p,V q){return p.x*q.x+p.y*q.y+p.z*q.z;}
Real length(V p){return std::sqrt(dot(p,p));}
V cross(V a,V b){return {a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}

struct Segment {
    Real start,end;
    V x,v;
    bool ancient=false;
    V at(Real t)const{return x+v*(t-start);}
};

struct Range { Real lo,hi; };
Range range(Real a,Real b){return {std::min(a,b),std::max(a,b)};}
Range unite(Range a,Range b){return {std::min(a.lo,b.lo),std::max(a.hi,b.hi)};}
Range minus(Range a,Range b){return {a.lo-b.hi,a.hi-b.lo};}
Range multiply(Range a,Range b){
    std::array<Real,4> c={a.lo*b.lo,a.hi*b.lo,a.lo*b.hi,a.hi*b.hi};
    return {*std::min_element(c.begin(),c.end()),*std::max_element(c.begin(),c.end())};
}
Range squared(Range a){
    Real a2=a.lo*a.lo,b2=a.hi*a.hi;
    return {a.lo*a.hi<=0?0:std::min(a2,b2),std::max(a2,b2)};
}
struct Box {Range w,h,y,z;};
Box box(const Segment&s){
    V a=s.x,b=s.at(s.end);
    return {range(a.x-s.start,b.x-s.end),range(a.x+s.start,b.x+s.end),range(a.y,b.y),range(a.z,b.z)};
}
Box unite(Box a,Box b){return {unite(a.w,b.w),unite(a.h,b.h),unite(a.y,b.y),unite(a.z,b.z)};}
bool possible(Box rx,Box tx){
    Range axial=multiply(minus(rx.w,tx.w),minus(rx.h,tx.h)), transverse=squared(minus(rx.y,tx.y));
    Range zz=squared(minus(rx.z,tx.z));
    transverse.lo+=zz.lo;transverse.hi+=zz.hi;
    Real err=3e-15L*(1+std::max(std::abs(axial.lo),std::abs(axial.hi))+transverse.hi+
              std::max(std::abs(rx.h.lo),std::abs(rx.h.hi)));
    return axial.lo+transverse.lo<=err && axial.hi+transverse.hi>=-err;
}

struct Roots {
    std::array<Real,2> xs{};
    int n=0;
};
Roots quadratic(Real a,Real b,Real c){
    Roots out;
    if(a==0){if(b!=0)out.xs[out.n++]=-c/b;return out;}
    Real dis=b*b-4*a*c;
    if(dis<0)return out;
    Real q=-.5L*(b+std::copysign(std::sqrt(dis),b));
    if(q==0){out.xs[out.n++]=-b/(2*a);return out;}
    out.xs[out.n++]=q/a;
    Real second=c/q;
    if(dis>0)out.xs[out.n++]=second;
    return out;
}
struct Measure { V impulse{},moment{}; int cells=0; };
Measure operator+(Measure a,Measure b){return {a.impulse+b.impulse,a.moment+b.moment,a.cells+b.cells};}
Measure scaled(Measure a,Real k){return {a.impulse*k,a.moment*k,a.cells};}

struct Quadrature {
    std::vector<Real> frac,weight;
    explicit Quadrature(int n){
        const Real pi=std::acos(-1.L);
        for(int i=0;i<n;i++){
            Real z=std::cos(pi*(i+.75L)/(n+.5L)),dp=0;
            for(int it=0;it<12;it++){
                Real p=1,p0=0;
                for(int k=1;k<=n;k++){
                    Real next=((2*k-1)*z*p-(k-1)*p0)/k;p0=p;p=next;
                }
                dp=n*(z*p-p0)/(z*z-1);
                Real dz=p/dp;z-=dz;
                if(std::abs(dz)<5e-19L)break;
            }
            Real u=(1+z)/2;
            // Both endpoints are quadratic in u or 1-u. This removes the
            // integrable inverse-square-root singularity at either simple fold.
            frac.push_back(std::pow(std::sin(pi*u/2),2));
            weight.push_back(pi*std::sin(pi*u)/(2*(1-z*z)*dp*dp));
        }
    }
};

Measure integrate(const Segment&rx,const Segment&tx,const Quadrature& quad){
    Real h=rx.end-rx.start, age0=rx.start-tx.start;
    V b=rx.x-tx.at(rx.start),dv=rx.v-tx.v;
    Real c=1-dot(tx.v,tx.v);
    std::array<Real,10> cuts{};int ncuts=0;
    cuts[ncuts++]=0;cuts[ncuts++]=h;
    auto add=[&](Roots r){for(int i=0;i<r.n;i++)if(r.xs[i]>0&&r.xs[i]<h)cuts[ncuts++]=r.xs[i];};
    auto edge=[&](Real s){
        Real tau=rx.start-s;V e=rx.x-tx.at(s);
        add(quadratic(1-dot(rx.v,rx.v),2*(tau-dot(e,rx.v)),tau*tau-dot(e,e)));
    };
    if(!tx.ancient)edge(tx.start);
    edge(tx.end);
    // The spatial discriminant is |b|²-|b cross v_s|².
    if(b.y==0 && dv.y==0 && tx.v.y==0 && b.z==0 && dv.z==0 && tx.v.z==0){
        if(dv.x!=0)add(quadratic(0,dv.x,b.x));
    }else if(c<0){
        V a1=cross(b,tx.v),a2=cross(dv,tx.v);
        add(quadratic(dot(dv,dv)-dot(a2,a2),2*(dot(b,dv)-dot(a1,a2)),dot(b,b)-dot(a1,a1)));
    }
    std::sort(cuts.begin(),cuts.begin()+ncuts);
    auto field=[&](Real elapsed,int& cnt){
        V p=b+dv*elapsed,acc{};
        Real pv=dot(p,tx.v),p2=dot(p,p);
        V area=cross(p,tx.v);
        Real ds=p2-dot(area,area);
        if(ds<=0)return acc;
        Real sd=std::sqrt(ds), denom=std::abs(c),large=pv+std::copysign(sd,pv);
        std::array<Real,2> d{};int nr=0;
        if(denom<1e-18L){if(pv!=0)d[nr++]=-p2/(2*pv);}
        else if(large!=0){d[nr++]=large/c;d[nr++]=-p2/large;}
        for(int k=0;k<nr;k++){
            Real tau=d[k];
            if(tau<=0)continue;
            Real src_rel=age0+elapsed-tau;
            if((!tx.ancient && src_rel<0)||src_rel>tx.end-tx.start)continue;
            Real one=1+tau*tau;
            acc=acc+(p+tx.v*tau)*(tau/(one*std::sqrt(one)*sd));
            ++cnt;
        }
        return acc;
    };
    Measure out;
    for(int i=0;i+1<ncuts;i++){
        Real l=cuts[i],r=cuts[i+1],width=r-l;
        if(width<=1e-17L*(1+h))continue;
        int count=0;field((l+r)/2,count);
        if(!count)continue;
        out.cells+=count;
        for(size_t j=0;j<quad.frac.size();j++){
            Real elapsed=l+width*quad.frac[j];int n=0;
            V a=field(elapsed,n)*(width*quad.weight[j]);
            out.impulse=out.impulse+a;
            out.moment=out.moment+a*(h-elapsed);
        }
    }
    return out;
}

struct Node {Box bounds;int left=-1,right=-1,panel=-1,depth=0;};
struct History {
    Segment ancient;
    std::vector<Segment> panels;
    std::vector<Node> nodes;
    std::vector<int> forest;
    explicit History(V p,V v):ancient({0,0,p,v,true}){}
    void append(const Segment&s){
        int k=panels.size();panels.push_back(s);
        int id=nodes.size();nodes.push_back({box(s),-1,-1,k,0});
        while(!forest.empty()&&nodes[forest.back()].depth==nodes[id].depth){
            int a=forest.back();forest.pop_back();
            Node parent={unite(nodes[a].bounds,nodes[id].bounds),a,id,-1,nodes[id].depth+1};
            id=nodes.size();nodes.push_back(parent);
        }
        forest.push_back(id);
    }
    void retireBehind(Real front){
        // Once both forward coordinates increase, an old emission whose most
        // forward point is already behind both receivers can never return.
        std::vector<Segment> keep;
        for(const auto&panel:panels)if(box(panel).w.hi>=front)keep.push_back(panel);
        panels.clear();nodes.clear();forest.clear();
        for(const auto&panel:keep)append(panel);
    }
    Measure sum(int id,Box query,const Segment&rx,const Quadrature&quad)const{
        const Node&nd=nodes[id];
        if(!possible(query,nd.bounds))return {};
        if(nd.panel>=0)return integrate(rx,panels[nd.panel],quad);
        return sum(nd.left,query,rx,quad)+sum(nd.right,query,rx,quad);
    }
    Measure retained(const Segment&rx,const Quadrature&quad)const{
        Measure m;Box query=box(rx);
        for(int id:forest)m=m+sum(id,query,rx,quad);
        return m;
    }
    Measure whole(const Segment&rx,const Quadrature&quad)const{
        return integrate(rx,ancient,quad)+retained(rx,quad);
    }
};

struct PeriodicPast {
    std::array<History,4> source={History({},{}),History({},{}),History({},{}),History({},{})};
    Real period=0,radius=0;

    void read(const std::string& path,std::array<V,4>& x,std::array<V,4>& v) {
        std::ifstream in(path);
        int samples=0;
        if(!(in>>samples>>period)||samples<4||period<=0)throw std::runtime_error("periodic archive header");
        std::array<V,4> first{},previous{};
        for(int k=0;k<=samples;k++){
            for(int j=0;j<4;j++){
                V p;
                if(!(in>>p.x>>p.y>>p.z))throw std::runtime_error("periodic archive position");
                radius=std::max(radius,length(p));
                if(k==0)first[j]=p;
                else{
                    Real h=period/samples;V slope=(p-previous[j])*(1/h);
                    if(!(length(slope)<1))throw std::runtime_error("non-subwake periodic past");
                    source[j].append({(k-1)*h,k*h,previous[j],slope});
                }
                previous[j]=p;
            }
        }
        for(int j=0;j<4;j++){
            if(length(previous[j]-first[j])>1e-13L)throw std::runtime_error("periodic archive seam");
            if(!(in>>v[j].x>>v[j].y>>v[j].z)||length(v[j])>=1)throw std::runtime_error("periodic launch velocity");
            x[j]=first[j];
        }
        radius+=1e-12L*(1+radius);
    }

    Measure before(int j,const Segment& rx,const Quadrature& quad)const{
        // All old sources are contained in the same ball in every period.
        // Shift both clocks into the stored copy for each potentially causal period.
        Real x0=length(rx.x),x1=length(rx.at(rx.end));
        Real ageMax=std::max(x0,x1)+radius;
        Real ageMin=std::max(Real(0),std::min(x0,x1)-length(rx.v)*(rx.end-rx.start)-radius);
        int lo=static_cast<int>(std::floor((rx.start-ageMax)/period))-1;
        int hi=std::min(-1,static_cast<int>(std::floor((rx.end-ageMin)/period))+1);
        Measure result;
        for(int m=lo;m<=hi;m++){
            Segment shifted=rx;shifted.start-=m*period;shifted.end-=m*period;
            result=result+source[j].retained(shifted,quad);
        }
        return result;
    }
};

void controls(){
    Quadrature quad(16);
    Segment rx{0,.125,{2,0},{0,0}},tx{0,0,{0,0},{0,0},true};
    Measure m=integrate(rx,tx,quad);
    Real exact=2/std::pow(5.L,1.5L);
    if(std::abs(m.impulse.x-exact*.125L)>2e-14L||std::abs(m.moment.x-exact*.125L*.125L/2)>2e-14L)
        throw std::runtime_error("stationary age and impulse check");
    // Off-axis receiver at rest. Swap the order of integration: the
    // midpoint-born pair maps to a source interval, on which the bounded
    // smooth vector kernel has an elementary antiderivative.
    Real U=2,y=.1L,x=2,fold=(x+y*std::sqrt(U*U-1))/U;
    rx={fold-.032L,fold+.041L,{x,y},{0,0}};tx={0,2,{0,0},{U,0}};
    Real t=rx.end;
    Roots s=quadratic(1-U*U,-2*t+2*x*U,t*t-x*x-y*y);
    auto primitive=[&](Real z){
        Real w=x-U*z,g=1/std::sqrt(1+y*y+w*w);
        return V{g/U,-y*w*g/(U*(1+y*y))};
    };
    V target=primitive(std::max(s.xs[0],s.xs[1]))-primitive(std::min(s.xs[0],s.xs[1]));
    m=integrate(rx,tx,quad);
    if(length(m.impulse-target)>3e-11L||m.cells!=2)throw std::runtime_error("positive-delay fold weak impulse check");
    // Rotate the fold about the x-axis. Its third component follows without
    // solving for an additional theorem or evaluating it in planar coordinates.
    rx.x.y=.6L*y;rx.x.z=.8L*y;
    m=integrate(rx,tx,quad);
    if(length(m.impulse-V{target.x,.6L*target.y,.8L*target.y})>3e-11L)
        throw std::runtime_error("spatial fold covariance check");
    History tree({0,0},{.2L,.1L});
    for(int k=0;k<17;k++)tree.append({Real(k)/16,Real(k+1)/16,{Real(k)/80,Real(k)/160},{.2L,.1L}});
    rx={1.2L,1.3L,{.7L,.15L},{1.4L,.1L}};
    Measure brute=integrate(rx,tree.ancient,quad);
    for(const auto&src:tree.panels)brute=brute+integrate(rx,src,quad);
    if(length(tree.whole(rx,quad).impulse-brute.impulse)>2e-14L)throw std::runtime_error("spatial index check");
    PeriodicPast past;
    past.period=1;past.radius=1e-12L;
    past.source[0].append({0,1,{},{}});rx={8,8.125L,{20,0,0},{}};
    m=past.before(0,rx,quad);
    Real remote=20/std::pow(401.L,1.5L);
    if(std::abs(m.impulse.x-remote/8)>2e-14L || std::abs(m.moment.x-remote/128)>2e-14L)
        throw std::runtime_error("remote periodic copy impulse");
    std::cout<<"Stationary row, oblique fold, rotated fold, history index and remote periodic copy passed\n";
}

int main(int argc,char**argv){
    try{
        if(argc==2&&std::string(argv[1])=="--controls"){controls();return 0;}
        bool periodic=argc==7 && std::string(argv[1])=="--periodic-four";
        bool four=periodic || (argc==12 && std::string(argv[1])=="--rest-four");
        if(argc!=9 && argc!=13 && !four){std::cerr<<"gap drift impact vy0 vy1 step horizon quadrature-order [z1 vz0 vz1 right-drift]\n"
            <<"--rest-four gap0 gap1 bend x3 y3 z3 polarities step horizon quadrature-order\n";return 2;}
        bool triple=std::string(argv[1])=="--rest-three";
        bool stationary=triple||four;
        int count=four?4:(triple?3:2);
        Real gap=periodic?0:std::stold(argv[stationary?2:1]);
        Real w=stationary?0:std::stold(argv[2]),impact=stationary?0:std::stold(argv[3]);
        int k=periodic?4:(four?9:6);
        Real h=std::stold(argv[k]),end=std::stold(argv[k+1]);int nq=std::stoi(argv[k+2]);
        if(!(h>0&&end>=h&&nq>=4&&nq<=64))throw std::runtime_error("invalid integration range or quadrature");
        Quadrature quad(nq);
        std::array<V,4> x={V{0,0},V{gap,impact},V{},V{}},v{};
        std::array<int,4> charge{1,-1,1,-1};
        PeriodicPast past;
        if(periodic){
            past.read(argv[2],x,v);
            std::string signs=argv[3];
            if(signs.size()!=4||signs.find_first_not_of("+-")!=std::string::npos)throw std::runtime_error("four periodic polarities needed");
            for(int i=0;i<4;i++)charge[i]=signs[i]=='+'?1:-1;
        }else if(stationary){
            Real separation=std::stold(argv[3]),angle=std::stold(argv[4]);
            x[2]={gap+separation*std::cos(angle),separation*std::sin(angle)};
            if(four)x[3]={std::stold(argv[5]),std::stold(argv[6]),std::stold(argv[7])};
            std::string signs=argv[four?8:5];
            if(int(signs.size())!=count||signs.find_first_not_of("+-")!=std::string::npos)
                throw std::runtime_error("one polarity per member required");
            for(int i=0;i<count;i++)charge[i]=signs[i]=='+'?1:-1;
        }else{
            v[0]={w,std::stold(argv[4])};v[1]={w,std::stold(argv[5])};
        }
        bool spatial=argc==13;
        if(spatial){
            x[1].z=std::stold(argv[9]);v[0].z=std::stold(argv[10]);v[1].z=std::stold(argv[11]);
            v[1].x=std::stold(argv[12]);
        }
        if(length(v[0])>=1 || length(v[1])>=1)throw std::runtime_error("preparation speed must be subwake");
        std::array<History,4> hist={History(x[0],v[0]),History(x[1],v[1]),History(x[2],v[2]),History(x[3],v[3])};
        auto sourceResponse=[&](int j,const Segment& rx){
            return periodic?hist[j].retained(rx,quad)+past.before(j,rx,quad):hist[j].whole(rx,quad);
        };
        std::cout<<std::setprecision(16)<<"t";
        if(four){
            for(int i=0;i<count;i++)for(const char* label:{"x","y","z","vx","vy","vz"})std::cout<<','<<label<<i;
        }else{
            std::cout<<",x0,y0,vx0,vy0,x1,y1,vx1,vy1,d,d_rate,picard_steps";
            if(spatial)std::cout<<",z0,vz0,z1,vz1";
            if(triple)std::cout<<",x2,y2,vx2,vy2";
        }
        std::cout<<"\n";
        Real cadence=.02L;
        if(const char* value=std::getenv("ARCHITRINO_SPATIAL_TRACE_CADENCE"))cadence=std::stold(value);
        int stride=std::max(1,int(cadence/h)),maxsteps=std::llround(end/h);
        Real pruneAfter=std::numeric_limits<Real>::infinity();
        if(const char* v=std::getenv("ARCHITRINO_SPATIAL_PRUNE_AFTER"))pruneAfter=std::stold(v);
        bool active=false;
        for(int step=0;step<maxsteps;step++){
            Real t=step*h;
            std::array<V,4> mid=v;std::array<Measure,4> total;
            std::array<Segment,4> seg;
            int iter=0;
            for(;iter<48;iter++){
                for(int i=0;i<count;i++)seg[i]={t,t+h,x[i],mid[i]};
                Real err=0;std::array<V,4> updated;
                for(int i=0;i<count;i++){
                    total[i]=sourceResponse(i,seg[i]);
                    // Same-panel self chords have no strict positive age on a
                    // nonsonic affine path. Every distinct source is included.
                    for(int j=0;j<count;j++)if(i!=j){
                        int sign=charge[i]*charge[j];
                        total[i]=total[i]+scaled(sourceResponse(j,seg[i]),sign);
                        total[i]=total[i]+scaled(integrate(seg[i],seg[j],quad),sign);
                    }
                    updated[i]=v[i]+total[i].moment*(1/h);
                    err=std::max(err,length(updated[i]-mid[i]));
                }
                if(err<1e-12L)break;
                for(int i=0;i<count;i++)mid[i]=mid[i]*.35L+updated[i]*.65L;
            }
            if(iter==48){std::cerr<<"panel iteration stopped at "<<double(t)<<"\n";return 3;}
            for(int i=0;i<count;i++){
                V next=v[i]+total[i].impulse;
                if(length(v[i])>1&&length(next)<=1){
                    std::cerr<<"descending wake-speed boundary at "<<double(t)<<" member "<<i<<"\n";
                    return 4;
                }
                hist[i].append(seg[i]);x[i]=seg[i].at(t+h);v[i]=next;
            }
            if(active&&(std::min(v[0].x,v[1].x)<=1||std::min(mid[0].x,mid[1].x)<=1)){
                std::cerr<<"retained forward projection ended at "<<double(t)<<"\n";return 5;
            }
            if(!stationary && t>=pruneAfter && step%1024==0 && std::min(v[0].x,v[1].x)>1){
                active=true;
                Real low=std::min(x[0].x,x[1].x)-(t+h)-1e-12L*(1+t);
                hist[0].retireBehind(low);hist[1].retireBehind(low);
            }
            if((step+1)%stride==0||step==maxsteps-1){
                if(four){
                    std::cout<<double(t+h);
                    for(int i=0;i<count;i++)for(Real q:{x[i].x,x[i].y,x[i].z,v[i].x,v[i].y,v[i].z})std::cout<<','<<double(q);
                    std::cout<<"\n";
                    continue;
                }
                V d=x[0]-x[1],rel=v[0]-v[1];
                std::cout<<double(t+h)<<','<<double(x[0].x)<<','<<double(x[0].y)<<','<<double(v[0].x)<<','<<double(v[0].y)
                         <<','<<double(x[1].x)<<','<<double(x[1].y)<<','<<double(v[1].x)<<','<<double(v[1].y)
                         <<','<<double(length(d))<<','<<double(dot(d,rel)/length(d))<<','<<iter;
                if(triple)std::cout<<','<<double(x[2].x)<<','<<double(x[2].y)<<','<<double(v[2].x)<<','<<double(v[2].y);
                if(spatial)std::cout<<','<<double(x[0].z)<<','<<double(v[0].z)<<','<<double(x[1].z)<<','<<double(v[1].z);
                std::cout<<"\n";
            }
        }
    }catch(const std::exception&e){std::cerr<<e.what()<<"\n";return 1;}
}
