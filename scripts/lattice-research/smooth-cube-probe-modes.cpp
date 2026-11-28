// Sample the research cube's ordinary reception field on a grid of passive probes.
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
#include <complex>
#include <numbers>
#include <sstream>
#include <map>
#include <boost/math/special_functions/bessel.hpp>

namespace research_cube {
#include "smooth-periodic-cube.cpp"
}
using namespace research_cube;

int main(int argc,char**argv){
    if(argc!=6)return 2;
    double L=std::stod(argv[1]),T=std::stod(argv[2]);int M=std::stoi(argv[3]);
    std::ifstream in(argv[4]);std::string line;std::getline(in,line);
    std::vector<Frame> frames;std::vector<int> signs;std::vector<double> times;
    while(std::getline(in,line)){
        std::replace(line.begin(),line.end(),',',' ');std::istringstream s(line);int index,charge;double t;State z;
        if(!(s>>t>>index>>charge>>z.x.x>>z.x.y>>z.x.z>>z.v.x>>z.v.y>>z.v.z))return 3;
        if(t>T+1e-10)break;
        if(index==0){times.push_back(t);frames.emplace_back();}
        frames.back().push_back(z);if(frames.size()==1)signs.push_back(charge);
    }
    if(times.size()<2 || std::abs(times.back()-T)>1e-10)return 4;
    double h=times[1]-times[0];Cube cube(L,h,36,frames.front(),signs);
    for(size_t i=1;i<times.size();i++){
        if(std::abs(times[i]-i*h)>1e-10)return 5;
        std::vector<Coeff> cells;
        for(size_t j=0;j<signs.size();j++){
            if(cube.spanBound(frames[i-1][j],frames[i][j],h)>=1)return 6;
            cells.push_back(coefficients(frames[i-1][j],frames[i][j],h));
        }
        cube.history.push_back(std::move(cells));
    }
    cube.now=frames.back();std::vector<Coeff> complete;
    const std::vector<std::array<int,3>> modes={{{0,0,0}},{{1,0,0}},{{0,1,0}},{{0,0,1}},{{1,1,0}},{{1,-1,2}},{{2,1,-1}}};
    using C=std::complex<double>;std::vector<std::array<C,3>> sum(modes.size());
    for(int a=0;a<M;a++)for(int b=0;b<M;b++)for(int c=0;c<M;c++){
        Vec u{(a+.173)/M,(b+.369)/M,(c+.571)/M},x=L*u,E=cube.frozen(x);
        for(size_t j=0;j<signs.size();j++){
            Vec diff=x-frames[0][j].x;
            for(int i=std::ceil((diff.x-T)/L);i<=std::floor((diff.x+T)/L);i++)
            for(int j2=std::ceil((diff.y-T)/L);j2<=std::floor((diff.y+T)/L);j2++)
            for(int k=std::ceil((diff.z-T)/L);k<=std::floor((diff.z+T)/L);k++){
                Vec off=L*Vec{double(i),double(j2),double(k)},old=diff-off;
                if(norm(old)>=T)continue;
                E=E+signs[j]*(cube.solve(j,x-off,T,cube.now,complete)-row(old));
            }
        }
        for(size_t m=0;m<modes.size();m++){auto n=modes[m];C ph=std::polar(1.,-2*pi*(n[0]*u.x+n[1]*u.y+n[2]*u.z));sum[m][0]+=ph*E.x;sum[m][1]+=ph*E.y;sum[m][2]+=ph*E.z;}
    }
    std::ofstream out(argv[5]);out<<std::setprecision(17)<<"nx,ny,nz,real_x,imag_x,real_y,imag_y,real_z,imag_z\n";
    for(size_t m=0;m<modes.size();m++){auto n=modes[m];out<<n[0]<<','<<n[1]<<','<<n[2];for(auto v:sum[m]){v/=double(M)*M*M;out<<','<<v.real()<<','<<v.imag();}out<<'\n';}
}
