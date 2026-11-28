// A periodic cube released from rest or a finite coast after whole-past rest. All accepted history
// spans are subwake. Square/cube vector and Hermite primitives are shared.
#define main finite_checkerboard_standalone
#include "smooth-finite-lattice-trajectory.cpp"
#undef main
#include <complex>
#include <numbers>
#include <sstream>
#include <map>
#include <boost/math/special_functions/bessel.hpp>
#include "smooth-periodic-static-grid.hpp"

static constexpr double pi=std::numbers::pi;
static Vec row(Vec d,Vec v={}){
    double r=norm(d),w=1+dot(d,d);if(r==0)return {};
    return (1/(w*std::sqrt(w)*(1-dot(d,v)/r)))*d;
}
struct StaticField{
    struct Mode{int i,j,k;Vec wave;double c,s;};
    int limit;double frequency;std::vector<Mode> modes;
    PeriodicStaticGrid grid;
    StaticField(double L,double cutoff,const Frame& initial,const std::vector<int>& signs):limit(int(std::ceil(cutoff*L/(2*pi)))),frequency(2*pi/L){
        if(grid.loadFromEnvironment(L,cutoff,initial,signs))return;
        std::map<int,double> weight;
        for(int i=0;i<=limit;++i)for(int j=-limit;j<=limit;++j)for(int k=-limit;k<=limit;++k){
            if(i==0 && (j<0 || (j==0 && k<=0)))continue;
            int g=i*i+j*j+k*k;double n=std::sqrt(double(g)),wave=n*frequency;
            if(wave>cutoff)continue;
            auto [entry,fresh]=weight.try_emplace(g,0.);
            if(fresh)entry->second=(8*pi/(L*L*L))*boost::math::cyl_bessel_k(1,wave)/n;
            double c=0,s=0;
            for(std::size_t l=0;l<signs.size();++l){Vec x=initial[l].x;double u=frequency*(i*x.x+j*x.y+k*x.z);c+=signs[l]*std::cos(u);s+=signs[l]*std::sin(u);}
            modes.push_back({i,j,k,entry->second*Vec{double(i),double(j),double(k)},c,s});
        }
    }
    Vec operator()(Vec position)const{
        if(grid.active())return grid(position);
        using C=std::complex<double>;std::array<std::vector<C>,3> powers;
        double xyz[]={position.x,position.y,position.z};
        for(int d=0;d<3;++d){auto&q=powers[d];q.resize(2*limit+1);q[limit]=1.;C w=std::polar(1.,frequency*xyz[d]);for(int i=1;i<=limit;++i){q[limit+i]=q[limit+i-1]*w;q[limit-i]=std::conj(q[limit+i]);}}
        Vec value{};
        int oldi=-1,oldj=-limit-1;C plane;
        for(const auto&m:modes){
            if(m.i!=oldi||m.j!=oldj){plane=powers[0][limit+m.i]*powers[1][limit+m.j];oldi=m.i;oldj=m.j;}
            C u=plane*powers[2][limit+m.k];value=value+(u.imag()*m.c-u.real()*m.s)*m.wave;
        }
        return value;
    }
};
struct Guard{double speed;};
struct Cube{
    double L,h,coast,guard=.975,maxSpeed=0,maxResidual=0,minJ=1;
    std::uint64_t movingRows=0,nonzeroImages=0,selfImages=0,coastRows=0;
    Frame initial,ancient,now;std::vector<int> signs;StaticField frozen;
    std::vector<std::vector<Coeff>> history;
    static Frame restAnchors(Frame start,double duration){
        for(auto &s:start){s.x=s.x-duration*s.v;s.v={};}
        return start;
    }
    Cube(double L,double h,double K,Frame start,std::vector<int> p,double duration=0):
        L(L),h(h),coast(duration),initial(start),ancient(restAnchors(start,duration)),now(start),signs(p),frozen(L,K,ancient,p){
        for(const auto&s:start)maxSpeed=std::max(maxSpeed,norm(s.v));
        if(maxSpeed>=guard)throw std::runtime_error("initial velocity exceeds the subwake instrument range");
    }
    Vec affineRow(int j,Vec receiver,double t){
        // Continue the known line to reception time; only the root itself
        // must be inside [-coast,0]. Rationalize the negative-dot branch.
        Vec v=initial[j].v,d=receiver-(initial[j].x+t*v);
        double a=1-dot(v,v),b=dot(d,v),square=dot(d,d),r=std::sqrt(b*b+a*square);
        double age=b>=0?(b+r)/a:square/(r-b);
        Vec chord=d+age*v;double length=norm(chord);
        maxResidual=std::max(maxResidual,std::abs(age-length));
        if(length>0)minJ=std::min(minJ,1-dot(chord,v)/length);
        ++coastRows;
        return row(chord,v);
    }
    static double spanBound(State l,State r,double w){
        return std::max({norm(l.v),norm(r.v),norm((3/w)*(r.x-l.x)-l.v-r.v)});
    }
    State sample(int j,double s,double t,const Frame& trial,const std::vector<Coeff>& partial)const{
        if(s<=0)return initial[j];
        double b=history.size()*h;
        if(s>=b){if(t<=b||s>=t)return trial[j];return eval(partial[j],t-b,(s-b)/(t-b));}
        auto k=std::min(std::size_t(s/h),history.size()-1);
        return eval(history[k][j],h,(s-k*h)/h);
    }
    Vec solve(int j,Vec imageReceiver,double t,const Frame& trial,const std::vector<Coeff>& partial){
        double lo=0,hi=t,age=std::min(t,norm(imageReceiver-trial[j].x));
        for(int n=0;n<55;++n){
            State e=sample(j,t-age,t,trial,partial);Vec d=imageReceiver-e.x;double r=norm(d);
            if(r==0&&age==0)return {};
            double jac=r>0?1-dot(d,e.v)/r:1;minJ=std::min(minJ,jac);
            if(!(jac>0))throw std::runtime_error("nonpositive emission clock");
            double residual=age-r;
            if(std::abs(residual)<2e-13*(1+r)){maxResidual=std::max(maxResidual,std::abs(residual));return row(d,e.v);}
            if(residual>0)hi=age;else lo=age;
            double next=age-residual/jac;age=(lo<next&&next<hi)?next:(lo+hi)/2;
        }throw std::runtime_error("source clock did not converge");
    }
    Frame rates(double t,const Frame& trial){
        Frame out(trial.size());double b=history.size()*h;std::vector<Coeff> partial;
        if(t>b){partial.reserve(trial.size());for(std::size_t j=0;j<trial.size();++j){
                // RK trial polynomials can overshoot the endpoint speed. A safe
                // trial stays on the same strictly ordered emission chart.
                double bound=spanBound(now[j],trial[j],t-b);if(bound>=.997)throw Guard{bound};
                partial.push_back(coefficients(now[j],trial[j],t-b));
        }}
        for(std::size_t i=0;i<trial.size();++i){
            Vec x=trial[i].x;Vec acc=signs[i]*frozen(x)-row(x-ancient[i].x);
            for(std::size_t j=0;j<trial.size();++j){
                Vec d=x-ancient[j].x;
                const double elapsed=t+coast;
                int ax=std::ceil((d.x-elapsed)/L),bx=std::floor((d.x+elapsed)/L);
                int ay=std::ceil((d.y-elapsed)/L),by=std::floor((d.y+elapsed)/L);
                int az=std::ceil((d.z-elapsed)/L),bz=std::floor((d.z+elapsed)/L);
                for(int a=ax;a<=bx;++a)for(int k=ay;k<=by;++k)for(int c=az;c<=bz;++c){
                    bool central=(a==0&&k==0&&c==0);if(i==j&&central)continue;
                    Vec shift=L*Vec{double(a),double(k),double(c)};Vec old=d-shift;
                    if(dot(old,old)>=elapsed*elapsed)continue;
                    Vec receiver=x-shift,atRelease=receiver-initial[j].x;
                    Vec current=coast>0 && dot(atRelease,atRelease)>=t*t
                        ?affineRow(j,receiver,t):solve(j,receiver,t,trial,partial);
                    acc=acc+(signs[i]*signs[j])*(current-row(old));
                    ++movingRows;if(!central)++nonzeroImages;if(i==j)++selfImages;
                }
            }
            out[i]={trial[i].v,acc};
        }return out;
    }
    Frame shift(const Frame& k,double dt)const{auto q=now;for(std::size_t i=0;i<q.size();++i){q[i].x=q[i].x+dt*k[i].x;q[i].v=q[i].v+dt*k[i].v;}return q;}
    void advance(){
        double t=history.size()*h;auto k1=rates(t,now),k2=rates(t+h/2,shift(k1,h/2)),k3=rates(t+h/2,shift(k2,h/2)),k4=rates(t+h,shift(k3,h));
        auto q=now;std::vector<Coeff> spans;spans.reserve(q.size());double highest=0;
        for(std::size_t i=0;i<q.size();++i){
            q[i].x=q[i].x+(h/6)*(k1[i].x+2*k2[i].x+2*k3[i].x+k4[i].x);
            q[i].v=q[i].v+(h/6)*(k1[i].v+2*k2[i].v+2*k3[i].v+k4[i].v);
            highest=std::max(highest,spanBound(now[i],q[i],h));spans.push_back(coefficients(now[i],q[i],h));}
        if(highest>=guard)throw Guard{highest};maxSpeed=std::max(maxSpeed,highest);
        history.push_back(std::move(spans));now=std::move(q);
    }
};
static void controls(){
    // A neutral dipole at half-period separation is exactly balanced by
    // inversion through each site, including all post-release image arrivals.
    Frame a={{{0,0,0},{}},{{.5,0,0},{}}};Cube held(1.,1./32,24,a,{1,-1});
    for(int n=0;n<80;++n)held.advance();
    if(norm(held.now[0].v)+norm(held.now[1].v)>2e-11 || !held.selfImages)throw std::runtime_error("balanced images control failed");
    // All particles move on prescribed straight paths after release. Quadratic
    // affine emission ages give an independent answer for every arrived image.
    Frame z={{{.1,.3,.6},{}},{{.35,.55,.71},{}}};Cube probe(1.,1./16,24,z,{1,-1});
    std::vector<Vec> v={{.15,-.11,.09},{-.07,.21,.03}};double T=1.375;
    for(int k=0;k<int(T/probe.h);++k){std::vector<Coeff> c;for(int j=0;j<2;++j)c.push_back({z[j].x+(k*probe.h)*v[j],v[j],{}, {}});probe.history.push_back(c);}
    for(int j=0;j<2;++j)probe.now[j]={z[j].x+T*v[j],v[j]};
    auto actual=probe.rates(T,probe.now);double err=0;
    for(int i=0;i<2;++i){Vec pos=probe.now[i].x;Vec ref=probe.signs[i]*probe.frozen(pos)-row(pos-z[i].x);
        for(int j=0;j<2;++j)for(int x=-4;x<=4;++x)for(int y=-4;y<=4;++y)for(int w=-4;w<=4;++w){
            if(i==j&&!x&&!y&&!w)continue;Vec offset{double(x),double(y),double(w)};Vec old=pos-z[j].x-offset;
            if(norm(old)>=T)continue;Vec d=pos-probe.now[j].x-offset;double B=1-dot(v[j],v[j]),b=dot(d,v[j]);
            double age=(b+std::sqrt(b*b+B*dot(d,d)))/B;
            ref=ref+(probe.signs[i]*probe.signs[j])*(row(d+age*v[j],v[j])-row(old));
        }err=std::max(err,norm(ref-actual[i].v));}
    if(err>2e-11||probe.selfImages==0)throw std::runtime_error("affine image control failed");
    // Relabel a prepared affine run's time origin at two different times.
    // The complete incoming histories, including each winding, are identical.
    double coastError=0;std::uint64_t preparedRows=0;
    for(double D:{.75,T}){
        Frame release=z;for(int j=0;j<2;++j)release[j]={z[j].x+D*v[j],v[j]};
        Cube coast(1.,probe.h,24,release,{1,-1},D);
        coast.history.assign(probe.history.begin()+int(D/probe.h),probe.history.end());
        coast.now=probe.now;auto a=coast.rates(T-D,coast.now);
        for(int j=0;j<2;++j)coastError=std::max(coastError,norm(a[j].v-actual[j].v));
        if(!coast.coastRows||!coast.selfImages)throw std::runtime_error("affine preparation control row census failed");
        preparedRows+=coast.coastRows;
    }
    if(coastError>2e-11)throw std::runtime_error("time-shifted affine preparation failed");
    std::cout<<std::setprecision(17)<<"{\"balancedSpeed\":"<<held.maxSpeed<<",\"balancedSelfImageRows\":"<<held.selfImages<<",\"affineImageError\":"<<err<<",\"affineSelfImageRows\":"<<probe.selfImages<<",\"coastTimeShiftError\":"<<coastError<<",\"coastControlRows\":"<<preparedRows<<"}\n";
}
static void oddControls(){
    // Only the first Cartesian Fourier shell remains with L=2pi, cutoff=1.1.
    // The tabulated K1(1) value supplies the independent coefficient.
    Frame single={{{0,0,0},{}}};
    StaticField first(2*pi,1.1,single,{1});
    Vec target=(8*pi/std::pow(2*pi,3)*.60190723019723457474)*Vec{1,0,-1};
    double modeError=norm(first({pi/2,pi,3*pi/2})-target);
    Frame launch={{{.12,.19,.43},{.02,-.03,.01}},{{.72,.51,.11},{-.04,.01,.02}},{{.27,.32,.65},{.01,.01,-.03}}};
    Cube plus(1.,1./64,32.,launch,{1,-1,1},.75),minus(1.,1./64,32.,launch,{-1,1,-1},.75);
    Cube fine(1.,1./128,40.,launch,{1,-1,1},.75),still(1.,1./32,24.,single,{1});
    for(int i=0;i<12;++i){plus.advance();minus.advance();fine.advance();fine.advance();}
    for(int i=0;i<68;++i)still.advance();
    double flip=0,mesh=0;
    for(int j=0;j<3;++j){
        flip=std::max({flip,norm(plus.now[j].x-minus.now[j].x),norm(plus.now[j].v-minus.now[j].v)});
        mesh=std::max(mesh,norm(plus.now[j].x-fine.now[j].x));
    }
    if(modeError>2e-14||flip>2e-13||mesh>1e-4||still.maxSpeed>1e-13||!still.selfImages)
        throw std::runtime_error("nonneutral mean-free field control failed");
    std::cout<<std::setprecision(17)<<"{\"oneShellError\":"<<modeError<<",\"oddFlipStateError\":"<<flip
        <<",\"oddThreeMeshPosition\":"<<mesh<<",\"oneSiteSpeed\":"<<still.maxSpeed<<",\"oneSiteWindingRows\":"<<still.selfImages<<"}\n";
}
int main(int argc,char**argv){
    if(argc==2&&std::string(argv[1])=="--control"){controls();return 0;}
    if(argc==2&&std::string(argv[1])=="--odd-control"){oddControls();return 0;}
    bool meanFree=argc==11&&std::string(argv[10])=="--mean-free";
    if(argc!=9 && argc!=10 && !meanFree){std::cerr<<"L h T sample_interval max_wavenumber initial.csv trajectory.csv status.json [coast_duration [--mean-free]]\n";return 2;}
    double L=std::stod(argv[1]),h=std::stod(argv[2]),T=std::stod(argv[3]),sample=std::stod(argv[4]),K=std::stod(argv[5]);
    double duration=argc>=10?std::stod(argv[9]):0.;
    if(!(L>0&&h>0&&T>=0&&sample>0&&K>0&&duration>=0))return 2;
    std::ifstream in(argv[6]);std::string line;std::getline(in,line);Frame z;std::vector<int> p;
    while(std::getline(in,line)){std::replace(line.begin(),line.end(),',',' ');std::istringstream parse(line);int s;Vec x,v{};
        if(!(parse>>s>>x.x>>x.y>>x.z)||std::abs(s)!=1)throw std::runtime_error("invalid initial row");
        parse>>std::ws;if(!parse.eof() && !(parse>>v.x>>v.y>>v.z))throw std::runtime_error("invalid initial velocity");
        parse>>std::ws;if(!parse.eof())throw std::runtime_error("extra initial data");
        p.push_back(s);z.push_back({x,v});}
    int charge=0;for(auto s:p)charge+=s;
    if(z.empty() || (charge && !meanFree)){std::cerr<<"neutral population required by default; --mean-free explicitly selects the zero spatial mode convention\n";return 2;}
    Cube cube(L,h,K,z,p,duration);std::ofstream out(argv[7]);out<<std::setprecision(17)<<"t,site,p,x,y,z,vx,vy,vz,ax,ay,az\n";
    const int stride=std::max(1,int(std::lround(sample/h))),nt=int(std::ceil(T/h-1e-10));
    int last=-1;auto emit=[&]{int k=cube.history.size();if(k==last)return;double t=k*h;Frame r=cube.rates(t,cube.now);
        for(std::size_t i=0;i<z.size();++i){auto b=cube.now[i];auto a=r[i].v;out<<t<<','<<i<<','<<p[i]<<','<<b.x.x<<','<<b.x.y<<','<<b.x.z<<','<<b.v.x<<','<<b.v.y<<','<<b.v.z<<','<<a.x<<','<<a.y<<','<<a.z<<'\n';}out.flush();last=k;};
    std::string status="reached";double attempt=0;
    try{for(int k=0;k<=nt;++k){if(k%stride==0||k==nt)emit();if(k==nt)break;cube.advance();if(k%256==255)std::cout<<"t "<<(k+1)*h<<" of "<<T<<std::endl;}}
    catch(const Guard& b){status="speed_guard";attempt=b.speed;emit();}
    std::ofstream st(argv[8]);st<<std::setprecision(17)<<"{\"status\":\""<<status<<"\",\"L\":"<<L<<",\"N\":"<<z.size()<<",\"h\":"<<h<<",\"T\":"<<T<<",\"last\":"<<cube.history.size()*h<<",\"maxWavenumber\":"<<K<<",\"maxCommittedSpeedBound\":"<<cube.maxSpeed<<",\"polaritySum\":"<<charge<<",\"meanFreeOptIn\":"<<(meanFree?"true":"false")<<",\"coastDuration\":"<<duration<<",\"coastRows\":"<<cube.coastRows<<",\"guardAttempt\":"<<attempt<<",\"maxRootResidual\":"<<cube.maxResidual<<",\"minJacob\":"<<cube.minJ<<",\"dynamicRows\":"<<cube.movingRows<<",\"noncentralImageRows\":"<<cube.nonzeroImages<<",\"selfImageRows\":"<<cube.selfImages<<"}\n";
}
