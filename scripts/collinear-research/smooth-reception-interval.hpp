#pragma once

// Outward IEEE-754 binary64 primitives used by collinear research enclosures.
#include <algorithm>
#include <array>
#include <cmath>
#include <limits>
#include <ostream>
#include <stdexcept>

const double infinity=std::numeric_limits<double>::infinity();
double down(double x){return std::nextafter(x,-infinity);}
double up(double x){return std::nextafter(x,infinity);}
struct I {
    double l,h;
    I():l(0),h(0){}
    explicit I(double a):l(a),h(a){}
    I(double a,double b):l(a),h(b){if(!(a<=b))throw std::runtime_error("unordered interval");}
    double width()const{return h-l;}
};
I input(double a,double b){return {down(a),up(b)};}
I operator+(I a,I b){return {down(a.l+b.l),up(a.h+b.h)};}
I operator-(I a,I b){return {down(a.l-b.h),up(a.h-b.l)};}
I operator-(I a){return {-a.h,-a.l};}
I operator*(I a,I b){std::array<double,4> z{a.l*b.l,a.l*b.h,a.h*b.l,a.h*b.h};
    return {down(*std::min_element(z.begin(),z.end())),up(*std::max_element(z.begin(),z.end()))};}
I inverse(I a){if(a.l<=0 && a.h>=0)throw std::runtime_error("interval division includes zero");return {down(1/a.h),up(1/a.l)};}
I operator/(I a,I b){return a*inverse(b);}
I hull(I a,I b){return {std::min(a.l,b.l),std::max(a.h,b.h)};}
I overlap(I a,I b){if(a.h<b.l||b.h<a.l)throw std::runtime_error("incompatible interval constraints");
    return {std::max(a.l,b.l),std::min(a.h,b.h)};}
I sq(I a){ if(a.l>=0) return {std::max(0.,down(a.l*a.l)),up(a.h*a.h)};
    if(a.h<=0) return sq(-a);
    return {0,up(std::max(a.l*a.l,a.h*a.h))};}
I rt(I a){if(a.l<0)throw std::runtime_error("negative square root");
    return {std::max(0.,down(std::sqrt(a.l))),up(std::sqrt(a.h))};}
I phi(I x){return inverse(rt(I(1)+sq(x)));}
I pointg(I x){I r=rt(I(1)+sq(x));return x/(r*r*r);}
I g(I x){
    if(x.h<0)throw std::runtime_error("negative causal age");
    x.l=std::max(0.,x.l);I l=pointg(I(x.l)),r=pointg(I(x.h));
    if(x.h<.7071067811865474)return {std::max(0.,l.l),r.h};
    if(x.l>.7071067811865477)return {std::max(0.,r.l),l.h};
    return {std::max(0.,std::min(l.l,r.l)),.3850000000000001};
}
I zeroPositive(I x){if(x.h<0)throw std::runtime_error("impossible past-root age");return {std::max(0.,x.l),x.h};}
bool covers(I a,I b){return a.l<=b.l && b.h<=a.h;}
std::ostream& operator<<(std::ostream& o,I a){return o<<'['<<a.l<<','<<a.h<<']';}

