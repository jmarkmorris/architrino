// Free one-dimensional release from tabulated complete periodic subwake histories.
// Reuse the independent signed-null-clock integrator for freely evolving panels.
#include <limits>
#define main smooth_free_line_standalone
#include "smooth-free-line.cpp"
#undef main

int main(int argc,char** argv) {
    if(argc==2 && std::string(argv[1])=="--controls"){controls();return 0;}
    if(argc!=5) {
        std::cerr<<"usage: release polarities periodic-history.csv steps-per-period periods\n";
        return 2;
    }
    try {
        std::string q=argv[1];
        const int n=static_cast<int>(q.size()), mesh=std::stoi(argv[3]), cycles=std::stoi(argv[4]);
        if(n==0||n>24||mesh<4||cycles<1)throw std::runtime_error("invalid release");
        Evolution e{n,{},{}};
        for(int j=0;j<n;++j)e.charges[j]=q[j]=='+'?1:-1;
        std::ifstream input(argv[2]);
        double largestSpeed=0,lo=std::numeric_limits<double>::infinity(),hi=-lo;
        std::string line;
        while(std::getline(input,line)){
            auto record=numbers(line.c_str());
            if(static_cast<int>(record.size())!=2*n+1)throw std::runtime_error("history dimensions");
            State y;
            for(int j=0;j<n;++j){
                y.x[j]=record[1+2*j];y.v[j]=record[2+2*j];
                lo=std::min(lo,y.x[j]);hi=std::max(hi,y.x[j]);
                if(!e.rows.empty()){
                    auto& p=e.rows.back();
                    if(record[0]<=p.t)throw std::runtime_error("history time order");
                    Cubic c(p.y.x[j],p.y.v[j],y.x[j],y.v[j],record[0]-p.t);
                    largestSpeed=std::max(largestSpeed,c.speed());
                }
            }
            e.rows.push_back({record[0],y});
        }
        if(e.rows.size()<3||e.rows.back().t!=0||!(largestSpeed<1))throw std::runtime_error("history speed or coverage");
        const double period=-e.rows.front().t;
        if(period<=hi-lo+2*largestSpeed*period/(e.rows.size()-1))throw std::runtime_error("ancient history coverage");
        const double h=period/mesh;
        std::cout<<std::setprecision(17);
        auto emit=[&](){
            const auto& p=e.rows.back();
            std::cout<<p.t;
            for(int j=0;j<n;++j)std::cout<<','<<p.y.x[j]<<','<<p.y.v[j];
            std::cout<<'\n';
        };
        emit();
        for(int k=1;k<=mesh*cycles;k++){
            e.step(h);
            if(k%std::max(1,mesh/128)==0)emit();
        }
    }catch(const Boundary& b){std::cerr<<b.what()<<'\n';return 3;}
    catch(const std::exception& b){std::cerr<<b.what()<<'\n';return 2;}
    return 0;
}
