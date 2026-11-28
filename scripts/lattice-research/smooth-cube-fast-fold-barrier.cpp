// Uniform bounds on the other old emissions before one selected fold.
#define main tangent_driver
#include "smooth-cube-fast-fold.cpp"
#undef main
#include <atomic>
#include <thread>

struct Bound {double sum=0;unsigned uncertain=0,ends=0;unsigned long possible=0;};
struct Key {int i,j,ix,iy,iz;};
Bound cover(const std::vector<Member>& sites,int i,double L,double D,double T,double M,Key target){
    Bound result;auto xi=sites[i].x.as<double>(),vi=sites[i].v.as<double>();
    const double position=M*T*T*.5;
    // Each operation involves at most O(10) factors, |r|<11, |v|<5.1.
    // Geometric bounds are padded absolutely, independent of proximity to a fold.
    const double small=2e-13;
    for(int j=0;j<int(sites.size());j++){
        auto v=sites[j].v.as<double>();double u2=v.dot(v),u=std::sqrt(u2),A=u2-1;
        if(A<.01)throw std::runtime_error("barrier constants require |u|^2-1>=.01");
        auto r0=xi-sites[j].x.as<double>(),w=vi-v,rMid=r0+w*(.5*T);
        auto oldMid=r0+v*D+vi*(.5*T);
        double difference=std::sqrt(w.dot(w))*T*.5+position+small;
        double oldRadius=std::sqrt(vi.dot(vi))*T*.5+position+T*.5+small;
        double ext=D+T*(1+std::sqrt(vi.dot(vi)))+position+small;
        auto box=[&](double b,double speed){
            return std::array<int,2>{int(std::ceil((b+std::min(0.,D*speed)-ext)/L)),int(std::floor((b+std::max(0.,D*speed)+ext)/L))};
        };
        auto bx=box(r0.x,v.x),by=box(r0.y,v.y),bz=box(r0.z,v.z);
        for(int k=bx[0];k<=bx[1];k++)for(int l=by[0];l<=by[1];l++)for(int h=bz[0];h<=bz[1];h++){
            Vec<double> image={L*k,L*l,L*h};auto rold=oldMid-image;
            if(std::abs(std::sqrt(rold.dot(rold))-D-.5*T)<=oldRadius){
                result.ends++;
                std::cerr<<"front receiver="<<i<<" source="<<j<<" image="<<k<<","<<l<<","<<h
                         <<" normal relative speed="<<std::setprecision(12)<<rold.dot(vi)/std::sqrt(rold.dot(rold))-1<<"\n";
            }
            if(i==j&&k==0&&l==0&&h==0)continue;
            if(i==target.i&&j==target.j&&k==target.ix&&l==target.iy&&h==target.iz)continue;
            auto r=rMid-image;double b=v.dot(r),r2=r.dot(r);
            if(b>u*difference+small)continue;
            double diff=std::fma(-A,r2,b*b);
            double projected=std::abs(b*v.dot(w)-A*r.dot(w))*T;
            double e=position+small;
            double variation=projected+std::max(1.,A)*(w.dot(w)*T*T*.25
                 +2*(std::sqrt(r2)+std::sqrt(w.dot(w))*T*.5)*e+e*e)+1e-11;
            if(diff+variation<0)continue;
            // Equivalent unconstrained enclosing interval around the age vertex.
            double vertex=-b/A, gap=std::sqrt(std::max(0.,diff+variation))/A;
            double error=u*difference/A+2e-10;
            if(vertex+gap+error<0||vertex-gap-error>D+T)continue;
            if(diff<=variation){
                result.uncertain++;
                std::cerr<<"uncertain receiver="<<i<<" source="<<j<<" image="<<k<<","<<l<<","<<h<<"\n";
                continue;
            }
            double rad=std::sqrt(diff-variation),low=rad/A;
            for(int direction:{-1,1}){
                double dLo=vertex+(direction<0?-gap:low)-error;
                double dHi=vertex+(direction<0?-low:gap)+error;
                if(dHi<0||dLo>D+T)continue;
                double d=std::min(dHi,D+T+small);
                // Drop one square-root factor in the denominator. This uses only
                // elementary arithmetic and an upper bound monotone in d.
                result.sum+=d*d/(rad*(1+d*d))+1e-13;
                result.possible++;
            }
        }
    }
    result.sum*=1.000001;
    return result;
}
int main(int argc,char**argv){
    if(argc!=13)throw std::runtime_error("input L D T M receiver|-1 omit_i omit_j omit_x omit_y omit_z out");
    std::ifstream f(argv[1]);std::vector<Member> members;std::string line;std::getline(f,line);
    while(std::getline(f,line)){
        std::replace(line.begin(),line.end(),',',' ');Member m;std::istringstream s(line);
        if(!(s>>m.p>>m.x.x>>m.x.y>>m.x.z>>m.v.x>>m.v.y>>m.v.z))throw std::runtime_error("invalid input");
        members.push_back(m);
    }
    double L=std::stod(argv[2]),D=std::stod(argv[3]),T=std::stod(argv[4]),M=std::stod(argv[5]);
    int selected=std::stoi(argv[6]);Key key{std::stoi(argv[7]),std::stoi(argv[8]),std::stoi(argv[9]),std::stoi(argv[10]),std::stoi(argv[11])};
    std::vector<Bound> bounds(members.size());std::atomic<int> next{0};
    auto worker=[&](){while(true){int i=next++;if(i>=int(members.size()))break;if(selected<0||selected==i)bounds[i]=cover(members,i,L,D,T,M,key);}};
    std::vector<std::thread> threads;for(int j=0;j<(selected>=0?1:6);j++)threads.emplace_back(worker);for(auto&thread:threads)thread.join();
    std::ofstream out(argv[12]);out<<std::setprecision(16)<<"receiver,row_sum_upper,unresolved_discriminants,possible_old_endpoints,covered_rows\n";
    for(int i=0;i<int(members.size());i++)if(selected<0||i==selected){auto b=bounds[i];out<<i<<','<<b.sum<<','<<b.uncertain<<','<<b.ends<<','<<b.possible<<'\n';}
}
