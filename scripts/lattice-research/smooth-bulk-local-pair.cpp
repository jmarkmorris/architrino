// Resolve the neighboring pair's closest approach after an oblique one-site release.
#define LOCAL_DIRECT_LIBRARY
#include "smooth-bulk-localized-nonlinear.cpp"
struct Closest {double t=0,dist=1e99;V3 gap,center;};
int main(int argc,char**argv){
    if(argc<16 || argc>18){std::cerr<<"a h T0 T reference xcoeff ycoeff fullcoeff out dx dy dz kick eps nonlinear|variation [pulse_width] [joint]\n";return 2;}
    double a=std::stod(argv[1]),h=std::stod(argv[2]),T0=std::stod(argv[3]),T=std::stod(argv[4]),eps=std::stod(argv[14]);
    V3 b{std::stod(argv[10]),std::stod(argv[11]),std::stod(argv[12])};bool nonlinear=std::string(argv[15])=="nonlinear";
    Nonlinear m(a,h,T0,T,b,argv[5],argv[6],argv[7],std::stod(argv[13]),eps,argv[8]);
    if(argc>=17){m.disturbanceWidth=std::stod(argv[16]);if(m.disturbanceWidth<=0||m.disturbanceWidth>m.L)throw std::runtime_error("unsupported pulse width");}
    if(argc==18 && nonlinear && std::string(argv[17])=="joint")m.enableJoint();
    int partnerId=m.index[m.address(1,0,0)];if(partnerId<0)throw std::runtime_error("pair history missing");Closest best,original;
    int nt=std::llround((T-T0)/h);std::ofstream out(argv[9]);out<<std::setprecision(17)<<"t,ref_gap,gap_x,gap_y,gap_z,center_x,center_y,center_z,ref_velocity,vx,vy,vz\n";
    auto eval=[&](double t,double end,const Grid& frame){auto r=m.at(t);V3 d{a-2*r.y,0,0};
        auto seg=m.segment(t,end,frame);auto plus=m.emit(seg,m.origin),minus=m.emit(seg,partnerId);
        return std::array<V3,3>{d,d+minus.u-plus.u,(minus.u+plus.u)*.5};};
    auto update=[&](Closest&v,double t,const std::array<V3,3>& q,int j){double norm=std::sqrt(q[j].dot(q[j]));if(norm<v.dist)v={t,norm,q[j],q[2]};};
    for(int n=0;n<=nt;++n){double t=T0+n*h;const Grid& q=m.history.back();auto z=eval(t,t,q);
        auto seg=m.segment(t,t,q);auto vp=m.emit(seg,m.origin),vm=m.emit(seg,partnerId);V3 rv=vm.v-vp.v;double refv=-2*m.at(t).v;rv.x+=refv;
        out<<t<<','<<z[0].x<<','<<z[1].x<<','<<z[1].y<<','<<z[1].z<<','<<z[2].x<<','<<z[2].y<<','<<z[2].z<<','<<refv<<','<<rv.x<<','<<rv.y<<','<<rv.z<<'\n';
        if(n>0){
            // On this short window a sign-changing longitudinal baseline crossing
            // is transverse. Minimize the actual squared gap in every step.
            for(int j=0;j<2;++j){double lo=t-h,hi=t;for(int i=0;i<44;++i){double l=lo+(hi-lo)/3,r=hi-(hi-lo)/3;
                auto x=eval(l,t,q)[j],y=eval(r,t,q)[j];if(x.dot(x)<y.dot(y))hi=r;else lo=l;}
                double u=(lo+hi)/2;update(j?best:original,u,eval(u,t,q),j);update(j?best:original,t,z,j);}
        }
        if(n==nt)break;if(nonlinear)m.step3(t);else m.step(t);
    }
    auto format=[&](const Closest&v){std::cout<<std::setprecision(17)<<v.t<<' '<<v.dist<<' '<<v.gap.x<<' '<<v.gap.y<<' '<<v.gap.z;};
    std::cout<<"reference ";format(original);std::cout<<" actual ";format(best);std::cout<<" center "<<best.center.x<<' '<<best.center.y<<' '<<best.center.z<<'\n';
}
