// Nonlinear full Cartesian causal correction. The smooth unperturbed receiving
// field is tabulated locally; the changing nearest partner and changed sources
// retain their individual exact retarded roots.
#define LOCAL_DIRECT_LIBRARY
#include "smooth-bulk-localized-nonlinear.cpp"
struct Interpolated : Nonlinear {
    int degree,samples=0;double worstInterpolation=0;
    Interpolated(double a,double h,double T0,double T,V3 b,std::string r,std::string x,std::string y,double kick,
                 double eps,std::string full,int d): Nonlinear(a,h,T0,T,b,r,x,y,kick,eps,full),degree(d){
        if(d!=2 && d!=4 && d!=6)throw std::runtime_error("supported even degrees are 2,4,6");
    }
    bool partner(const Physical&r)const{return r.x==1&&r.y==0&&r.z==0;}
    struct Hit{V3 vec;double age;};
    Hit nomHit(V3 pos,const Physical&r,double time)const{
        double age=r.age,J=1;V3 d;bool ok=false;
        for(int it=0;it<32;++it){Ref u=at(time-age);d=pos-r.anchor;d.x-=r.p*u.y;
            double R=std::sqrt(d.dot(d));J=R>0?1-r.p*u.v*d.x/R:1;
            if(std::abs(R-age)<1e-13*(1+R)){age=R;ok=true;break;}
            age=std::max(0.,age-(age-R)/J);}
        if(!ok)throw std::runtime_error("nominal displaced root failed");
        return{row(d,r.p,J),age};
    }
    V3 smoothField(double time,V3 center,V3 cold,const std::vector<Physical>&rows,V3 shift)const{
        if(shift.dot(shift)==0)return {};
        V3 pos=center+shift,acc=frozen3(pos)-cold;double front=time+L;
        for(const auto&r:rows){
            V3 dx=pos-r.anchor;bool regular=!(r.self||partner(r));
            if(dx.dot(dx)>=front*front){if(regular)acc+=r.old-r.baseline;else if(r.self)acc+=r.old;else acc+=r.old-row(dx,r.p);continue;}
            acc+=r.old-row(dx,r.p);
            if(regular)acc+=nomHit(pos,r,time).vec-r.baseline;
        }return acc;
    }
    std::vector<double> weights(double x)const{
        std::vector<double> v(degree+1);double sum=0;
        for(int i=0;i<=degree;++i){
            double node=i*2==degree?0:-std::cos(std::acos(-1.)*i/degree);
            if(std::abs(x-node)<4e-15){std::fill(v.begin(),v.end(),0.);v[i]=1.;return v;}
            v[i]=((i%2)?-1.:1.)*(i==0||i==degree?.5:1.)/(x-node);sum+=v[i];}
        for(double &z:v)z/=sum;return v;
    }
    V3 interp(const std::vector<V3>&grid,V3 x,double D)const{
        const auto X=weights(x.x/D),Y=weights(x.y/D),Z=weights(x.z/D);V3 result;int l=0;
        for(auto a:X)for(auto b:Y)for(auto c:Z)result+=grid[l++]*(a*b*c);
        return result;
    }
    Grid ratesFast(double t,const Grid& trial,bool audit){
        Ref now=at(t);V3 center{now.y,0,0},cold=frozen3(center);
        Grid out(sites.size());double D=1e-11;int worstSite=origin;
        for(std::size_t j=0;j<trial.size();++j){auto d=trial[j].u;
            double m=std::max({std::abs(d.x),std::abs(d.y),std::abs(d.z)});if(m>D){D=m;worstSite=j;}}
        if(D>.85)throw std::runtime_error("unchanged-field interpolation box exceeded");
        D*=1.08;auto rows=nominalRows(t,now,std::max(.75,1.74*D+.02));int n=degree+1,mid=degree/2;std::vector<V3> grid(n*n*n);
        std::vector<double> x(n);for(int i=0;i<n;++i)x[i]=(i==mid?0:-std::cos(std::acos(-1.)*i/degree))*D;
        auto idx=[&](int a,int b,int c){return (a*n+b)*n+c;};
        for(int i=0;i<n;++i)for(int j=mid;j<n;++j)for(int k=j;k<n;++k){
            V3 v=smoothField(t,center,cold,rows,{x[i],x[j],x[k]});if(j==mid)v.y=0;if(k==mid)v.z=0;
            for(int swap:{0,1})for(int sy:{-1,1})for(int sz:{-1,1}){
                int l=swap?k:j,m=swap?j:k;V3 u{v.x,sy*(swap?v.z:v.y),sz*(swap?v.y:v.z)};
                grid[idx(i,sy>0?l:degree-l,sz>0?m:degree-m)]=u;}
        }
        if(audit){
            const int adjacent=index[address(1,0,0)];
            std::array<int,5> checks{worstSite,origin,adjacent,origin,origin};
            for(std::size_t j=0;j<trial.size();++j){
                if(std::abs(trial[j].u.y)>std::abs(trial[checks[3]].u.y))checks[3]=int(j);
                if(std::abs(trial[j].u.z)>std::abs(trial[checks[4]].u.z))checks[4]=int(j);
            }
            std::sort(checks.begin(),checks.end());
            for(auto entry=checks.begin();entry!=checks.end();++entry){
                int j=*entry;if(j<0 || (entry!=checks.begin()&&j==*(entry-1)))continue;
                auto shift=trial[j].u*sites[j].p;
                auto diff=smoothField(t,center,cold,rows,shift)-interp(grid,shift,D);
                worstInterpolation=std::max(worstInterpolation,std::sqrt(diff.dot(diff)));++samples;
            }
        }
        double cutoff=t-T0+L+2*Y+1.74*D+.02;
        const auto bound2 = cutoff*cutoff;
        const auto local=std::find_if(rows.begin(),rows.end(),[&](const Physical&r){return partner(r);});
        std::vector<V3> shifts(sites.size());std::vector<double> mags(sites.size());
        for(std::size_t i=0;i<sites.size();++i){const auto &s=sites[i];out[i].u=trial[i].v;
            if(s.length>t-T0+L+2*Y+.001)continue;
            auto shift=trial[i].u*s.p;shifts[i]=shift;mags[i]=std::sqrt(shift.dot(shift));
            V3 acc=mags[i]>0?interp(grid,shift,D):V3{};
            if(mags[i]>0 && local!=rows.end())acc+=nomHit(center+shift,*local,t).vec-local->baseline;
            out[i].v=acc*s.p;
        }
        // Each changed source can contribute only if both its own input front
        // and this reception fit in the available time. Order by source radius
        // to avoid visiting the empty exterior for every possible receiver.
        for(const auto&r:rows){
            if(r.self||r.anchor.dot(r.anchor)>bound2)continue;
            double available=t-r.age-(T0-L)+2*Y+.01;
            for(std::size_t j=0;j<sites.size();++j){
                const auto &src=sites[j];if(src.length>available+4.34*D)break;
                int recp=src.p*r.p,ix=src.x-recp*r.x,iy=src.y-recp*r.y,iz=src.z-recp*r.z;
                if(std::max({std::abs(ix),std::abs(iy),std::abs(iz)})>radius)continue;
                int i=index[address(ix,iy,iz)];if(i<0 || sites[i].length>t-T0+L+2*Y+.001 || src.length>available+2.5*mags[i])continue;
                V3 pos=center+shifts[i];Hit h0=mags[i]>0?nomHit(pos,r,t):Hit{r.baseline,r.age};
                auto z=get(t-h0.age,t,trial,int(j),recp);
                if(z.u.dot(z.u)+z.v.dot(z.v)==0)continue;
                out[i].v+=(dynamic(pos,r,t,trial,int(j),recp,true)-h0.vec)*recp;
            }
        }
        return out;
    }
    void evolve(double t,bool audit){
        if(joint){advanceTogether(t,[&](double time,const Grid&trial,int stage){return ratesFast(time,trial,audit&&stage==0);});return;}
        auto k1=ratesFast(t,history.back(),audit),k2=ratesFast(t+h/2,add(k1,h/2),false);
        auto k3=ratesFast(t+h/2,add(k2,h/2),false),k4=ratesFast(t+h,add(k3,h),false);
        Grid z=history.back();for(std::size_t j=0;j<z.size();++j){z[j].u+=(k1[j].u+k2[j].u*2+k3[j].u*2+k4[j].u)*(h/6);
            z[j].v+=(k1[j].v+k2[j].v*2+k3[j].v*2+k4[j].v)*(h/6);
            auto old=history.back()[j];V3 ctrl=(z[j].u-old.u)*(3/h)-z[j].v-old.v;
            auto r=at(t),q=at(t+h);double speed=std::max({std::sqrt(z[j].v.dot(z[j].v)),std::sqrt(ctrl.dot(ctrl)),std::sqrt(old.v.dot(old.v))});
            double baseSpeed=std::max({std::abs(q.v),std::abs(r.v),std::abs(3*(q.y-r.y)/h-r.v-q.v)});
            if(speed+baseSpeed>.90)throw std::runtime_error("nonlinear history slope bound");}
        history.push_back(std::move(z));
    }
};

// Assess each material pair on common reference epochs, allowing its maximum
// to shift within the cycle. Two different pairs may attain the extrema of
// the simultaneous gap envelope, so that envelope alone can miss a cycle.
void writeMaterialCycles(const std::string& path,const Interpolated& m,int stride){
    std::vector<int> lows;
    std::vector<double> gaps;
    std::vector<int> steps;
    for(int i=0;i<int(m.history.size());i+=stride){
        double t=m.T0+i*m.h;
        gaps.push_back(m.a-2*m.at(t).y);steps.push_back(i);
    }
    for(int k=1;k+1<int(gaps.size());++k){
        if(std::abs(gaps[k])<std::abs(gaps[k-1])&&std::abs(gaps[k])<=std::abs(gaps[k+1]))lows.push_back(k);
    }
    std::ofstream out(path+".cycles.csv");
    out<<std::setprecision(17)<<"start,nominal_peak,end,minimum_common_epoch_excursion,minimum_individual_peak_excursion,failed_common_epoch_pairs,failed_individual_peak_pairs,tracked_pairs,worst_i,worst_j,worst_k\n";
    for(std::size_t n=1;n<lows.size();++n){
        int left=lows[n-1],right=lows[n],top=left;
        for(int k=left+1;k<right;++k)if(std::abs(gaps[k])>std::abs(gaps[top]))top=k;
        double nominal=std::abs(gaps[top])-std::max(std::abs(gaps[left]),std::abs(gaps[right]));
        double minCommon=nominal,minIndividual=nominal;int failedCommon=0,failedIndividual=0,tracked=0;
        Site worst{};
        for(std::size_t i=0;i<m.sites.size();++i){
            const auto &site=m.sites[i];int px=site.x+site.p;
            int partner=std::abs(px)<=m.radius?m.index[m.address(px,site.y,site.z)]:-1;
            if(site.p<0 && partner>=0)continue;
            ++tracked;
            const auto atGap=[&](int k){
                const auto& state=m.history[steps[k]];
                auto diff=((partner<0?V3{}:state[partner].u)-state[i].u)*site.p;
                diff.x+=gaps[k];return std::sqrt(diff.dot(diff));
            };
            double ends=std::max(atGap(left),atGap(right)),common=atGap(top)-ends,peak=common;
            for(int k=left+1;k<right;++k)peak=std::max(peak,atGap(k)-ends);
            minCommon=std::min(minCommon,common);
            if(peak<minIndividual){minIndividual=peak;worst=site;if(site.p<0)--worst.x;}
            failedCommon+=common<=0;failedIndividual+=peak<=0;
        }
        const auto time=[&](int k){return m.T0+steps[k]*m.h;};
        out<<time(left)<<','<<time(top)<<','<<time(right)<<','<<minCommon<<','<<minIndividual<<','<<failedCommon<<','<<failedIndividual<<','<<tracked<<','<<worst.x<<','<<worst.y<<','<<worst.z<<'\n';
    }
}

#ifndef LOCAL_INTERPOLATED_LIBRARY
int main(int argc,char**argv){
    if(argc<16 || argc>18){std::cerr<<"a h T0 T baseline xcoeff ycoeff fullcoeff out dx dy dz baseline_kick eps interpolation_degree [joint [pulse_width]]\n";return 2;}
    double a=std::stod(argv[1]),h=std::stod(argv[2]),T0=std::stod(argv[3]),T=std::stod(argv[4]),eps=std::stod(argv[14]);
    V3 d{std::stod(argv[10]),std::stod(argv[11]),std::stod(argv[12])};
    Interpolated m(a,h,T0,T,d,argv[5],argv[6],argv[7],std::stod(argv[13]),eps,argv[8],std::stoi(argv[15]));
    if(argc>=17){
        if(std::string(argv[16])!="joint")throw std::runtime_error("expected joint background integration");
        m.enableJoint();
    }
    if(argc==18){
        m.disturbanceWidth=std::stod(argv[17]);
        if(!(m.disturbanceWidth>0 && m.disturbanceWidth<=m.L))throw std::runtime_error("pulse width outside stored past");
    }
    std::ofstream out(argv[9]);
    out<<std::setprecision(16)<<"t,norm,peak,origin_x,origin_y,origin_z,origin_vx,origin_vy,origin_vz,position_gap_at_origin,old_field_audit,degree,max_physical_Hermite_speed,max_position_shift,min_pair_gap,max_pair_gap\n";
    std::ofstream pair(std::string(argv[9])+".pair.csv");
    pair<<std::setprecision(17)<<"t,ref_gap,ref_velocity,gap_x,gap_y,gap_z,vx,vy,vz,center_x,center_y,center_z\n";
    int nt=std::llround((T-T0)/h),stride=std::max(1,int(std::llround(.125/h)));
    for(int k=0;k<=nt;++k){double t=T0+k*h;{
            const auto&z=m.history.back();int id=m.index[m.address(1,0,0)];auto tr=m.at(t);
            {const UV adjacent=id>=0?z[id]:UV{};
                V3 sep=adjacent.u-z[m.origin].u,vel=adjacent.v-z[m.origin].v,center=(adjacent.u+z[m.origin].u)*.5;
                sep.x+=a-2*tr.y;vel.x-=2*tr.v;
                pair<<t<<','<<a-2*tr.y<<','<<-2*tr.v<<','<<sep.x<<','<<sep.y<<','<<sep.z<<','<<vel.x<<','<<vel.y<<','<<vel.z<<','<<center.x<<','<<center.y<<','<<center.z<<'\n';
                if(k%32==0)pair.flush();}}
        if(k%stride==0 || k==nt){double norm=0,peak=0,positionPeak=0;auto&z=m.history.back();
            const double referenceGap=a-2*m.at(t).y;
            double leastGap=std::abs(referenceGap),greatestGap=leastGap;
            for(std::size_t i=0;i<z.size();++i){
                const auto &v=z[i];double q=v.u.dot(v.u),n=q+v.v.dot(v.v);
                norm+=n;peak=std::max(peak,n);positionPeak=std::max(positionPeak,q);
                if(q==0)continue;
                const auto &s=m.sites[i];int partnerX=s.x+s.p;
                int paired=std::abs(partnerX)<=m.radius?m.index[m.address(partnerX,s.y,s.z)]:-1;
                V3 gap=V3{referenceGap,0,0}+((paired<0?V3{}:z[paired].u)-v.u)*s.p;
                double length=std::sqrt(gap.dot(gap));
                leastGap=std::min(leastGap,length);greatestGap=std::max(greatestGap,length);
            }
            auto c=z[m.origin];int neighbor=m.index[m.address(1,0,0)];V3 gap{referenceGap,0,0};gap+=(neighbor>=0?z[neighbor].u:V3{})-c.u;
            out<<t<<','<<std::sqrt(norm)<<','<<std::sqrt(peak)<<','<<c.u.x<<','<<c.u.y<<','<<c.u.z<<','<<c.v.x<<','<<c.v.y<<','<<c.v.z<<','<<std::sqrt(gap.dot(gap))<<','<<m.worstInterpolation<<','<<m.degree<<','<<m.maxPhysicalSpeed<<','<<std::sqrt(positionPeak)<<','<<leastGap<<','<<greatestGap<<'\n';out.flush();}
        if(k==nt)break;if(k && k%16==0)std::cout<<"progress "<<t<<'/'<<T<<" field checks "<<m.samples<<" max "<<m.worstInterpolation<<std::endl;
        m.evolve(t,k%16==0);}
    std::ofstream terminalSites(std::string(argv[9])+".sites.csv");
    terminalSites<<std::setprecision(17)<<"i,j,k,p,ux,uy,uz,vx,vy,vz\n";
    const auto& last=m.history.back();
    for(std::size_t i=0;i<last.size();++i){
        const auto& site=m.sites[i];const auto& d=last[i];
        if(d.u.dot(d.u)+d.v.dot(d.v)==0)continue;
        terminalSites<<site.x<<','<<site.y<<','<<site.z<<','<<site.p<<','<<d.u.x<<','<<d.u.y<<','<<d.u.z<<','<<d.v.x<<','<<d.v.y<<','<<d.v.z<<'\n';
    }
    writeMaterialCycles(argv[9],m,stride);
}
#endif
