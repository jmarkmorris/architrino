// Periodic samples of the same truncated frozen Fourier field as StaticField.
// All generating source coordinates, polarities and mode parameters are checked.
#pragma once
#include <cstdint>

class PeriodicStaticGrid {
    int size_ = 0;
    double scale_ = 0;
    std::vector<std::array<float,3>> values_;

    template<class T> static T read(std::istream& in) {
        T result{};
        if (!in.read(reinterpret_cast<char*>(&result), sizeof(T))) {
            throw std::runtime_error("incomplete periodic field file");
        }
        return result;
    }
    void stencil(double x, std::array<int,6>& indices, std::array<double,6>& weights) const {
        double u = std::fmod(x * scale_, double(size_));
        if (u < 0) u += size_;
        const int origin = int(std::floor(u));
        const double t = u - origin;
        constexpr std::array<double,6> denominators{-120,24,-12,12,-24,120};
        for (int j=0; j<6; ++j) {
            indices[j] = (origin-2+j+size_)%size_;
            double product = 1.;
            for (int l=0; l<6; ++l) if (j!=l) product *= t+2-l;
            weights[j] = product/denominators[j];
        }
    }
public:
    bool active() const {return size_ != 0;}
    bool loadFromEnvironment(double side, double cutoff, const Frame& sources, const std::vector<int>& signs) {
        const char* path = std::getenv("ARCHITRINO_PERIODIC_STATIC_GRID");
        if (!path || !*path) return false;
        std::ifstream in(path, std::ios::binary);
        if (read<std::uint64_t>(in)!=0x314446505241ULL) throw std::runtime_error("bad periodic field header");
        auto size=read<std::uint32_t>(in), n=read<std::uint32_t>(in);
        if (size<8 || size>1024 || n!=sources.size() || read<double>(in)!=side || read<double>(in)!=cutoff)
            throw std::runtime_error("periodic field parameters mismatch");
        for (std::size_t j=0; j<n; ++j) {
            double sign=read<double>(in), x=read<double>(in), y=read<double>(in), z=read<double>(in);
            if (sign!=signs[j] || norm(sources[j].x-Vec{x,y,z})>1e-12*(1+side))
                throw std::runtime_error("periodic field sources mismatch");
        }
        static_assert(sizeof(std::array<float,3>)==12);
        values_.resize(std::size_t(size)*size*size);
        if (!in.read(reinterpret_cast<char*>(values_.data()),values_.size()*sizeof(values_[0])) || in.peek()!=EOF)
            throw std::runtime_error("periodic field payload size mismatch");
        size_=int(size); scale_=size/side; return true;
    }
    Vec operator()(Vec x) const {
        std::array<int,6> ix,iy,iz;
        std::array<double,6> wx,wy,wz;
        stencil(x.x,ix,wx); stencil(x.y,iy,wy); stencil(x.z,iz,wz);
        Vec result{};
        for (int i=0;i<6;++i) for(int j=0;j<6;++j) {
            const auto* plane=&values_[(std::size_t(ix[i])*size_+iy[j])*size_];
            const double xy=wx[i]*wy[j];
            for(int k=0;k<6;++k) {
                const auto& v=plane[iz[k]]; const double w=xy*wz[k];
                result.x+=w*v[0];result.y+=w*v[1];result.z+=w*v[2];
            }
        }
        return result;
    }
};
