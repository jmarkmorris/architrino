// The flight instrument owns the affine-panel root and weak-integral algebra.
// Reuse it unchanged. This research entry point adds a finite checkerboard.
#define main spatial_flight_cli
#include "../collinear-research/smooth-spatial-formation.cpp"
#undef main

int main(int argc,char**argv) {
    if(argc==2 && std::string(argv[1])=="--controls"){controls();return 0;}
    if(argc!=11){std::cerr<<"n dim a rest|affine|compact|uniform kick h horizon nq stride output\n";return 2;}
    int n=std::stoi(argv[1]),dim=std::stoi(argv[2]),nq=std::stoi(argv[8]);
    Real a=std::stold(argv[3]),kick=std::stold(argv[5]),h=std::stold(argv[6]),end=std::stold(argv[7]);
    std::string mode=argv[4];int stride=std::max(1,int(std::llround(std::stold(argv[9])/h)));
    if(n<1 || dim<1 || dim>3 || h<=0 || std::abs(kick)>=1 || nq<4)return 2;
    std::vector<V> x,v;
    std::vector<int> polarity;
    for(int i=0;i<n;++i)for(int j=0;j<(dim>1?n:1);++j)for(int k=0;k<(dim>2?n:1);++k){
        x.push_back({(i-(n-1)*.5L)*a,dim>1?(j-(n-1)*.5L)*a:0,dim>2?(k-(n-1)*.5L)*a:0});
        polarity.push_back((i+j+k)%2?-1:1);
    }
    int N=x.size(),center=0;
    for(int i=1;i<N;++i)if(length(x[i])<length(x[center]))center=i;
    std::vector<History> past;
    for(int i=0;i<N;++i){
        V b{};if(mode=="uniform" || (mode!="rest" && i==center))b=V{1,2,3}*(kick/std::sqrt(14.L));
        v.push_back(b);
        if(mode=="compact" && i==center){
            // Smooth C1 prepared displacement b*t*(1+t/L)^2, sampled on dyadic affine chords.
            Real width=.25L;int count=std::max(32,int(std::ceil(width/h)));
            past.emplace_back(x[i],V{});past.back().ancient.start=-width;past.back().ancient.end=-width;
            auto prep=[&](Real t){return x[i]+b*(t*(1+t/width)*(1+t/width));};
            for(int j=0;j<count;++j){
                Real sl=-width+width*j/count,sr=-width+width*(j+1)/count;
                V p=prep(sl);past.back().append({sl,sr,p,(prep(sr)-p)*(1/(sr-sl))});
            }
        }else past.emplace_back(x[i],b);
    }
    Quadrature q(nq);std::vector<Segment> seg(N);std::vector<Measure> total(N);std::vector<V> mid(N),next(N);
    std::vector<bool> crossed(N,false);
    std::ofstream out(argv[10]);out<<std::setprecision(16)<<"t,site,p,x,y,z,vx,vy,vz\n";
    Real maxPanelError=0;
    for(int step=0;step<=std::llround(end/h);++step){
        Real t=step*h;
        if(step%stride==0 || step==std::llround(end/h)){
            for(int i=0;i<N;++i)out<<t<<','<<i<<','<<polarity[i]<<','<<x[i].x<<','<<x[i].y<<','<<x[i].z<<','<<v[i].x<<','<<v[i].y<<','<<v[i].z<<'\n';
            out.flush();
        }
        if(step==std::llround(end/h))break;
        if(step>0 && step%128==0)std::cout<<"progress "<<t<<'/'<<end<<std::endl;
        mid=v;
        int iter=0;Real last=1;
        for(;iter<40;++iter){
            for(int i=0;i<N;++i)seg[i]={t,t+h,x[i],mid[i]};
            Real error=0;
            for(int i=0;i<N;++i){
                Measure sum=past[i].whole(seg[i],q);
                for(int j=0;j<N;++j)if(i!=j){
                    int sign=polarity[i]*polarity[j];sum=sum+scaled(past[j].whole(seg[i],q),sign);
                    sum=sum+scaled(integrate(seg[i],seg[j],q),sign);
                }
                total[i]=sum;next[i]=v[i]+sum.moment*(1/h);error=std::max(error,length(next[i]-mid[i]));
            }
            if(error<1e-11L){maxPanelError=std::max(maxPanelError,error);break;}
            Real relaxation=error<.85L*last?1.L:.5L;
            for(int i=0;i<N;++i)mid[i]=mid[i]*(1-relaxation)+next[i]*relaxation;
            last=error;
        }
        if(iter==40){std::cout<<"STOP fixed-point failure t="<<t<<std::endl;return 0;}
        for(int i=0;i<N;++i){
            V vel=v[i]+total[i].impulse;
            if(length(v[i])>1 && length(vel)<=1){std::cout<<"STOP downward wake t in ["<<t<<','<<t+h<<"] site "<<i<<std::endl;return 0;}
            if(!crossed[i] && length(vel)>1){std::cout<<"upward wake t in ["<<t<<','<<t+h<<"] site "<<i<<std::endl;crossed[i]=true;}
            past[i].append(seg[i]);x[i]=seg[i].at(t+h);v[i]=vel;
        }
    }
    std::cout<<"completed "<<end<<" max fixed point defect "<<maxPanelError<<std::endl;
}
