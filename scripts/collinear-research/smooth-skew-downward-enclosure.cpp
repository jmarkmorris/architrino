// Isolates the first self-wake of a tilted, initially fast pair using the exact
// ordinary leader rows, independently of the production EOM point evolver.
#include "smooth-reception-interval.hpp"
#include <iomanip>
#include <iostream>
#include <string>

struct Accel {I x,y,shortAge,longAge;};
Accel fields(I U,I D,I y) {
    I h=rt(sq(D)-(sq(U)-I(1))*sq(y));
    I ds=(sq(D)+sq(y))/(U*D+h),dl=(U*D+h)/((U-I(1))*(U+I(1)));
    I ws=g(ds),wl=g(dl);
    return {((D-U*ds)*ws+(D-U*dl)*wl)/h,-y*(ws+wl)/h,ds,dl};
}
int main(int argc,char** argv) {
    try {
        std::cout<<std::setprecision(17);
        if(argc==2&&std::string(argv[1])=="--controls") {
            auto c=fields(I(2),I(3),I(0));
            I exact=I(1)/(I(3)*I(2)*rt(I(2)))-I(3)/(I(10)*rt(I(10)));
            if(!covers(c.shortAge,I(1))||!covers(c.longAge,I(3))||
               !covers(c.x,exact)||!covers(c.y,I(0)))throw std::runtime_error("known affine-root field failed");
            std::cout<<"exact ages 1 and 3 and signed acceleration enclosed "<<c.x<<"\n";
            return 0;
        }
        if(argc!=2)throw std::runtime_error("expected inverse dyadic step");
        const I a(.0625),U(1.+1./4096);
        const double step=1./std::stod(argv[1]);
        I h(step),w(0,step);
        I D=a,y(0),vx=U,vy=a;
        I first,firstB,firstShort,firstLong;
        bool seen=false;
        for(double t=0;t<.055;t+=step) {
            if(t+step-t!=step)throw std::runtime_error("non-dyadic clock");
            // Broad physical tubes: component accelerations are inside +/-1
            // by the row calculation below; these tubes are self-consistent.
            I vxTube=vx+I(-step,step),vyTube=vy+I(-step,step);
            I Dtube=D+w*(U-vxTube),ytube=zeroPositive(y+w*vyTube);
            auto f=fields(U,Dtube,ytube);
            if(!(Dtube.l>0&&vxTube.l>.99&&vyTube.l>.06&&f.x.h<-.04&&f.x.l>-.06&&f.y.h<1e-15&&f.y.l>-.004))
                throw std::runtime_error("projection or acceleration tube failed");
            I speed=rt(sq(vxTube)+sq(vyTube)),b=-(vxTube*f.x+vyTube*f.y)/speed;
            if(!(b.l>.039&&b.h<.062))throw std::runtime_error("deceleration bound failed");
            I nextVX=vx+h*f.x,nextVY=vy+h*f.y,nextSpeed=rt(sq(nextVX)+sq(nextVY));
            if(nextSpeed.l<=1) {
                I clock(t,t+step);
                if(seen){first=hull(first,clock);firstB=hull(firstB,b);
                         firstShort=hull(firstShort,f.shortAge);firstLong=hull(firstLong,f.longAge);}
                else {first=clock;firstB=b;firstShort=f.shortAge;firstLong=f.longAge;seen=true;}
            }
            if(nextSpeed.h<1) {
                std::cout<<"first_downward_time "<<first<<" signed_deceleration "<<firstB
                         <<" two_leader_ages "<<firstShort<<' '<<firstLong<<"\n";
                return 0;
            }
            D=D+h*(U-vxTube);y=y+h*vyTube;vx=nextVX;vy=nextVY;
        }
        throw std::runtime_error("first crossing not enclosed");
    }catch(std::exception const& e){std::cerr<<e.what()<<"\n";return 1;}
}
