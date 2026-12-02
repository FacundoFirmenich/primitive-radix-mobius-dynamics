#include <algorithm>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
#ifdef _OPENMP
#include <omp.h>
#endif
using i64 = int64_t;
using i128 = __int128_t;

static i64 invmod(i64 a, i64 m) {
    if(m==1) return 0;
    i64 b=m, x=1,y=0;
    while(b) { i64 t=a/b; i64 c=a-t*b; a=b;b=c; c=x-t*y;x=y;y=c; }
    assert(a==1); x%=m; if(x<0)x+=m;return x;
}
static bool merge(i64 &r,i64 &m,i64 z,i64 n) {
    i64 g=std::gcd(m,n), delta=z-r;
    if(delta%g) return false;
    i64 nn=n/g;
    i64 k=nn==1?0:(i128(delta/g)*invmod((m/g)%nn,nn))%nn;
    if(k<0)k+=nn;
    r+=m*k;m*=nn;r%=m; return true;
}
struct Counters {
    uint64_t pairs=0,raw=0,gcd=0,geo=0,qs=0,crt_ds=0,d_divides=0,primitive=0,gates=0;
    Counters &operator+=(const Counters &z) {
        pairs+=z.pairs;raw+=z.raw;gcd+=z.gcd;geo+=z.geo;qs+=z.qs;
        crt_ds+=z.crt_ds;d_divides+=z.d_divides;primitive+=z.primitive;gates+=z.gates;
        return *this;
    }
};
#ifdef _OPENMP
#pragma omp declare reduction(countsum:Counters:omp_out+=omp_in) initializer(omp_priv=Counters{})
#endif
static std::vector<int> spf;
static std::vector<std::pair<i64,int>> factor(i64 x) {
    if(x<0)x=-x;
    std::vector<std::pair<i64,int>> f;
    while(x>1) {i64 p=spf[x]?spf[x]:x;int e=0;do{x/=p;++e;}while(x%p==0);f.emplace_back(p,e);}
    return f;
}
static std::vector<i64> divisors_product(i64 x,i64 y,i64 coprime) {
    auto f=factor(x),g=factor(y);
    f.insert(f.end(),g.begin(),g.end()); std::sort(f.begin(),f.end());
    std::vector<i64> out{1};
    for(size_t p=0;p<f.size();) {
        size_t k=p+1;int e=f[p].second;
        while(k<f.size() && f[k].first==f[p].first) {e+=f[k].second;++k;}
        i64 prime=f[p].first;p=k;
        if(coprime%prime==0)continue;
        size_t old=out.size();i64 z=1;
        for(int j=0;j<e;++j) {z*=prime;for(size_t n=0;n<old;++n)out.push_back(out[n]*z);}
    }
    return out;
}
static bool less(i64 a,i64 b,i64 c,i64 d) {return i128(a)*d<i128(c)*b;}
// Necessary and sufficient feasibility of the open real geometric cell.
static bool real_cell(int j,i64 b,i64 d,i64 s,i64 w) {
    // k=2w/d lies between the extrema of its continuous interval as y=Q/A varies.
    if(j==1) {
        if(!less(2*b-s,2*b+s,2*w,d)) return false;
        if(s<b) return less(2*w,d,3*b-s,3*b);
        return less(2*w,d,2*(2*b-s),4*b-s);
    }
    return less(3*b-s,3*b+s,2*w,d) && less(2*w,d,2*(2*b-s),4*b-s);
}
static void d_interval(int j,i64 b,i64 d,i64 s,i64 w,i64 &ln,i64 &ld,i64 &un,i64 &ud) {
    ln=1;ld=1;un=2;ud=1;
    auto lower=[&](i64 a,i64 z){if(less(ln,ld,a,z)){ln=a;ld=z;}};
    auto upper=[&](i64 a,i64 z){if(less(a,z,un,ud)){un=a;ud=z;}};
    lower(d*s+4*b*w,d*s+2*b*w); // A<C
    lower(4*b,s+2*b);          // 2A<D
    lower(d,d-w);             // D<2C
    lower(2*(2-j)*b,s+(2-j)*b);// A<E
    upper(d+2*w,d);           // C<Q
    upper(4*b-s,2*b);         // Q<2A
    upper(2*(4-j)*b,s+(4-j)*b);// E<2A
}
static bool full_core(i64 A,i64 C,i64 D,i64 Q,i64 E,int j,Counters &n) {
    if(!(A<C && C<Q && Q<2*A && 2*A<D && D<2*C && A<E && E<2*A))return false;
    if(E==Q || E%2==0 || A%2==0 || C%2==0 || D%2==0 || Q%2==0)return false;
    i64 v[]={A,C,D,Q};
    for(int r=0;r<4;++r)for(int t=r+1;t<4;++t)if(std::gcd(v[r],v[t])!=1)return false;
    if(std::gcd(A,E)!=1)return false;
    ++n.primitive;
    if((i128(E)*E-i128(Q)*Q)%A || (i128(D)*D-i128(Q)*Q)%C ||
       (i128(C)*C-4*i128(A)*A)%D || (i128(C)*C-i128(A)*A)%Q)return false;
    ++n.gates;return true;
}
static void run_pair(i64 b,i64 d,i64 ucap,Counters &n,std::ofstream &out) {
    ++n.pairs;
    for(int j:{1,-1}) {
        for(i64 u=-ucap;u<=ucap;++u) {
            if(u==0 || !((j==1)?(-b<4*u && 4*u<b):(-2*b<4*u && 4*u<-b)))continue;
            i64 s=j*b-4*u;
            if(std::gcd(b,s)!=1 || std::gcd(s,d)!=std::gcd(d,i64(3)))continue;
            for(i64 w=1;2*w<d;++w) {
                ++n.raw;
                if(!real_cell(j,b,d,s,w))continue;
                ++n.geo;
                if(std::gcd(w,d)!=1 || std::gcd(w,s)!=1 || std::gcd(w,b)!=std::gcd(b,i64(3)))continue;
                ++n.gcd;
                i64 f1=d*s-2*w*b,f2=d*s+2*w*b;
                i64 g1=d*s-8*w*b,g2=d*s+8*w*b;
                i64 F=f1*f2,G=g1*g2;
                assert(F && G && std::gcd(std::abs(F),std::abs(G))<=15);
                i64 r=2%s,m=s;
                if(!merge(r,m,1+2*w,4*w) || !merge(r,m,b-2,b) || !merge(r,m,d-1,d))continue;
                assert(m==4*b*d*s*w/std::gcd(b*d,i64(3)));
                i64 ln,ld,un,ud;d_interval(j,b,d,s,w,ln,ld,un,ud);
                assert(less(ln,ld,un,ud));
                auto qs=divisors_product(f1,f2,m);
                for(i64 Q:qs) {
                    if(Q<=b || Q<=d)continue;
                    ++n.qs;
                    i64 Dmin=i128(ln)*Q/ld+1;
                    i64 Dmax=(i128(un)*Q-1)/ud;
                    if(Dmin>Dmax)continue;
                    i64 D0=(i128(r)*Q)%m;
                    i64 k=(Dmin-D0)/m;
                    if(D0+k*m<Dmin)++k;
                    for(i64 D=D0+k*m;D<=Dmax;D+=m) {
                        ++n.crt_ds;
                        if(G%D)continue;
                        ++n.d_divides;
                        assert((2*Q-D)%s==0 && (D-Q)%(2*w)==0);
                        i64 a=(2*Q-D)/s,c=(D-Q)/(2*w);
                        i64 A=a*b,C=c*d;
                        if((D+j*A)%2)continue;
                        i64 E=(D+j*A)/2;
                        if(!full_core(A,C,D,Q,E,j,n))continue;
                        if(std::gcd(A,std::abs(E-Q))!=a || std::gcd(A,E+Q)!=b ||
                           std::gcd(C,D-Q)!=c || std::gcd(C,D+Q)!=d)continue;
#ifdef _OPENMP
#pragma omp critical(found_core)
#endif
                        {
                        out<<"{\"j\":"<<j<<",\"b\":"<<b<<",\"d\":"<<d<<",\"u\":"<<u
                           <<",\"w\":"<<w<<",\"s\":"<<s<<",\"A\":"<<A<<",\"C\":"<<C
                           <<",\"D\":"<<D<<",\"Q\":"<<Q<<",\"E\":"<<E<<",\"F\":"<<F
                           <<",\"G\":"<<G<<"}\n";
                        out.flush();
                        std::cerr<<"CANDIDATE A="<<A<<" b="<<b<<" d="<<d<<" j="<<j<<"\n";
                        }
                    }
                }
            }
        }
    }
}
int main(int argc,char **argv) {
    i64 lim=argc>1?std::atoll(argv[1]):101;
    std::string prefix=argc>2?argv[2]:"cierre_unicidad/box101";
    i64 fixed_b=argc>3?std::atoll(argv[3]):0,fixed_d=argc>4?std::atoll(argv[4]):0;
    i64 ucap=argc>5?std::atoll(argv[5]):0;
    int threads=argc>6?std::atoi(argv[6]):1;
    i64 skipbox=argc>7?std::atoll(argv[7]):0;
    i64 dlim=argc>8?std::atoll(argv[8]):lim;
    i64 bstart=argc>9?std::atoll(argv[9]):3;
    i64 maxbd=(fixed_b&&fixed_d)?fixed_b*fixed_d:lim*dlim;
    // At the implemented bound |G|<16 maxbd^2 fits signed 64-bit.
    assert(lim>=3 && dlim>=3 && bstart>=3 && bstart%2 && ucap>0 && maxbd<500000000LL && threads>=1 && threads<=32);
#ifdef _OPENMP
    omp_set_num_threads(threads);
#endif
    auto started=std::chrono::steady_clock::now();
    spf.resize(6*maxbd+1);
    for(i64 p=2;p*p<(i64)spf.size();++p)if(!spf[p])
        for(i64 k=p*p;k<(i64)spf.size();k+=p)if(!spf[k])spf[k]=p;
    Counters n;std::ofstream out(prefix+"_candidates.jsonl");
    if(fixed_b && fixed_d)run_pair(fixed_b,fixed_d,ucap,n,out);
    else {
#ifdef _OPENMP
#pragma omp parallel for reduction(countsum:n) schedule(dynamic,1)
#endif
      for(i64 b=bstart;b<=lim;b+=2) {
        for(i64 d=3;d<=dlim;d+=2)if(std::gcd(b,d)==1 && !(b<=skipbox && d<=skipbox))run_pair(b,d,ucap,n,out);
        if(b%5000==1) {
#ifdef _OPENMP
#pragma omp critical(progress)
#endif
            std::cerr<<"completed_b="<<b<<" local_cells="<<n.geo<<"\n";
        }
      }
    }
    double elapsed=std::chrono::duration<double>(std::chrono::steady_clock::now()-started).count();
    std::ofstream report(prefix+"_result.json");
    report<<"{\"completed\":true,\"limit\":"<<lim<<",\"fixed_b\":"<<fixed_b
          <<",\"fixed_d\":"<<fixed_d<<",\"d_limit\":"<<dlim<<",\"b_start\":"<<bstart<<",\"u_cap\":"<<ucap<<",\"threads\":"<<threads<<",\"excluded_prior_box\":"<<skipbox
          <<",\"pairs\":"<<n.pairs<<",\"raw_cells_after_s_filters\":"<<n.raw
          <<",\"gcd_cells\":"<<n.gcd<<",\"real_feasible_cells\":"<<n.geo
          <<",\"Q_divisors\":"<<n.qs<<",\"CRT_D_candidates\":"<<n.crt_ds
          <<",\"D_divides_G\":"<<n.d_divides<<",\"primitive_geometry\":"<<n.primitive
          <<",\"four_gates\":"<<n.gates<<",\"elapsed_seconds\":"<<elapsed<<"}\n";
    std::cout<<"completed pairs="<<n.pairs<<" cells="<<n.geo<<" candidates="<<n.gates<<" seconds="<<elapsed<<"\n";
}
