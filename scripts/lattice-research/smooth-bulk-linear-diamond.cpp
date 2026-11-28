// Two-site history response in the intersection of the causal input and output cones.
#define LOCAL_IMPULSE_LIBRARY
#include "smooth-bulk-localized-variation.cpp"
int main(int argc,char**argv){
    if(argc!=14){std::cerr<<"a h T0 T reference xcoeff ycoeff out dx dy dz pulse_width guard\n";return 2;}
    double a=std::stod(argv[1]),h=std::stod(argv[2]),T0=std::stod(argv[3]),T=std::stod(argv[4]);
    V3 dir{std::stod(argv[9]),std::stod(argv[10]),std::stod(argv[11])};
    Local m(a,h,T0,T,dir,argv[5],argv[6],argv[7],.01,std::stod(argv[13]));m.disturbanceWidth=std::stod(argv[12]);
    if(!(m.disturbanceWidth>0 && m.disturbanceWidth<=m.L))throw std::runtime_error("pulse width");
    std::ofstream out(argv[8]);out<<std::setprecision(17)<<"t,ref_gap,ref_velocity,gap_dx,gap_dy,gap_dz,dvx,dvy,dvz,center_dx,center_dy,center_dz\n";
    int k1=m.index[m.address(1,0,0)],nt=std::llround((T-T0)/h);if(k1<0)throw std::runtime_error("missing partner");
    for(int i=0;i<=nt;++i){double t=T0+i*h;auto B=m.at(t);const auto &z=m.history.back();auto p=z[m.origin],q=z[k1];
        V3 d=q.u-p.u,v=q.v-p.v,c=(p.u+q.u)*.5;
        out<<t<<','<<a-2*B.y<<','<<-2*B.v<<','<<d.x<<','<<d.y<<','<<d.z<<','<<v.x<<','<<v.y<<','<<v.z<<','<<c.x<<','<<c.y<<','<<c.z<<'\n';
        if(i%64==0){out.flush();std::cout<<"through "<<t<<" of "<<T<<" stored sites "<<z.size()<<std::endl;}if(i==nt)break;m.step(t);}
}
