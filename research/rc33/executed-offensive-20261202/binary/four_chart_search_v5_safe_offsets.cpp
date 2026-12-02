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
static std::vector<uint64_t> divisor_offsets;
static std::vector<uint32_t> divisor_values;
// Every linear factor is odd. Store its positive divisors in sorted CSR rows.
static void build_odd_divisor_table(i64 n) {
    size_t rows=(n+1)/2;
    std::vector<uint64_t> count(rows,0);
    for(i64 p=1;p<=n;p+=2)for(i64 v=p;v<=n;v+=2*p)++count[v/2];
    divisor_offsets.resize(rows+1,0);
    for(size_t v=0;v<rows;++v)divisor_offsets[v+1]=divisor_offsets[v]+count[v];
    divisor_values.resize(divisor_offsets.back());
    for(size_t v=0;v<rows;++v)count[v]=divisor_offsets[v];
    for(i64 p=1;p<=n;p+=2)for(i64 v=p;v<=n;v+=2*p)divisor_values[count[v/2]++]=p;
}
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
// Every geometric condition is alpha*(D/Q)+beta > 0.
static bool oriented_interval(int j,int eps,int eta,i64 b,i64 d,i64 S,i64 w,
                              i64 &ln,i64 &ld,i64 &un,i64 &ud) {
    ln=1;ld=1;un=2;ud=1;
    bool ok=true;
    auto add=[&](i64 alpha,i64 beta) {
        if(alpha>0) {if(less(ln,ld,-beta,alpha)){ln=-beta;ld=alpha;}}
        else if(alpha<0) {if(less(beta,-alpha,un,ud)){un=beta;ud=-alpha;}}
        else if(beta<=0)ok=false;
    };
    add(d*S+2*eps*b*w,-eta*d*S-4*b*w); // A<C
    add(-d,eta*d+2*w);                 // C<Q
    add(-2*eps*b,4*b-S);              // Q<2A
    add(S+2*eps*b,-4*b);              // 2A<D
    add(d-w,-eta*d);                  // D<2C
    add(S+eps*(2-j)*b,-2*(2-j)*b);    // A<E
    add(-eps*(4-j)*b-S,2*(4-j)*b);    // E<2A
    return ok && less(ln,ld,un,ud);
}
static void oriented_w_interval(int j,int eps,int eta,i64 b,i64 d,i64 S,i64 &lo,i64 &hi) {
    // z=D/Q ranges over (zmn/zmd,zxn/zxd). For eta=+ the k=2w/d
    // intervals increase with z; for eta=- they are nested as z increases.
    i64 zmn,zmd,zxn,zxd;
    if(eps==1) {
        if(j==1) {zmn=4*b;zmd=2*b+S;}
        else {zmn=6*b;zmd=3*b+S;}
        if(j==1 && S<b) {zxn=6*b;zxd=3*b+S;}
        else {zxn=4*b-S;zxd=2*b;}
    } else {
        if(j==1 && S<6*b) {zmn=4*b;zmd=S-2*b;zxn=2;zxd=1;}
        else if(j==1) {zmn=S-4*b;zmd=2*b;zxn=6*b;zxd=S-3*b;}
        else if(S<7*b) {zmn=6*b;zmd=S-3*b;zxn=2;zxd=1;}
        else {zmn=S-4*b;zmd=2*b;zxn=2;zxd=1;}
    }
    assert(zmn>zmd && zmd>0 && zxn>zxd && zxd>0);
    if(eta==1) {
        lo=i128(d)*(zmn-zmd)/(2*zmd)+1;
        hi=(i128(d)*(zxn-zxd)-1)/zxn;
    } else {
        lo=i128(d)*(zmn+zmd)/(2*zmd)+1;
        hi=(i128(d)*(zmn+zmd)-1)/zmn;
    }
}
static void oriented_pair(i64 b,i64 d,int eps,int eta,Counters &n,std::ofstream &out) {
    ++n.pairs;
    for(int j:{1,-1}) {
        i64 ulo,uhi;
        if(eps==1) {ulo=-b;uhi=b;}
        else {ulo=(5*b)/4+1;uhi=(j==1)?2*b-1:(7*b-1)/4;}
        for(i64 u=ulo;u<=uhi;++u) {
            if(eps==1 && (u==0 || !((j==1)?(-b<4*u && 4*u<b):(-2*b<4*u && 4*u<-b))))continue;
            if(eps==-1 && !((j==1)?(5*b<4*u && 4*u<8*b):(5*b<4*u && 4*u<7*b)))continue;
            i64 s=j*b-4*u,S=eps*s;
            if(S<=0)continue;
            i64 k=2*eps-eta,ell=2*eps+eta;
            if(std::gcd(b,u)!=1 || std::gcd(S,d)!=std::gcd(d,std::abs(ell)))continue;
            i64 wlo=eta==1?1:d+1,whi=eta==1?(d-1)/2:2*d-1;
            n.raw+=whi-wlo+1;
            i64 g_lo,g_hi;oriented_w_interval(j,eps,eta,b,d,S,g_lo,g_hi);
            wlo=std::max(wlo,g_lo);whi=std::min(whi,g_hi);
            for(i64 w=wlo;w<=whi;++w) {
                ++n.geo;
                if(std::gcd(w,d)!=1 || std::abs(k)%std::gcd(w,S)!=0 ||
                   std::gcd(w,b)!=std::gcd(b,std::abs(ell)))continue;
                ++n.gcd;
                i64 ln,ld,un,ud;
                bool possible=oriented_interval(j,eps,eta,b,d,S,w,ln,ld,un,ud);
                assert(possible);
                i64 f1=d*S-2*w*b,f2=d*S+2*w*b;
                i64 g1=d*S-8*w*b,g2=d*S+8*w*b;
                i64 F=f1*f2,G=g1*g2;
                if(!F || !G)continue;
                i64 gxy=std::gcd(d*S,2*w*b);
                assert(gxy==1 || gxy==3);
                assert((15*gxy*gxy)%std::gcd(std::abs(F),std::abs(G))==0);
                i64 r=((2*eps)%S+S)%S,m=S;
                if(!merge(r,m,eta+2*w,4*w) || !merge(r,m,(b-2*eps)%b,b) ||
                   !merge(r,m,(d-eta)%d,d))continue;
                assert(gxy==3 || std::gcd(std::abs(F),m)==1);
                auto pstart=divisor_values.begin()+divisor_offsets[std::abs(f1)/2];
                auto pend=divisor_values.begin()+divisor_offsets[std::abs(f1)/2+1];
                auto qstart=divisor_values.begin()+divisor_offsets[std::abs(f2)/2];
                auto qend=divisor_values.begin()+divisor_offsets[std::abs(f2)/2+1];
                i64 minQ=std::max(b*b,d*d);
                for(auto pi=pstart;pi!=pend;++pi) {
                  if(gxy==3 && *pi%3==0)continue;
                  auto qi=std::upper_bound(qstart,qend,minQ/(*pi));
                  for(;qi!=qend;++qi) {
                    if(gxy==3 && *qi%3==0)continue;
                    i64 Q=i64(*pi)*(*qi);
                    // This chart requires b<=a and d<=c. Every primitive core
                    // lies in exactly one of the four charts with that rule.
                    assert(Q>minQ);
#ifdef CHECK_ALL_Q_UNITS
                    assert(std::gcd(Q,m)==1);
#endif
                    ++n.qs;
                    i64 Dmin=i128(ln)*Q/ld+1,Dmax=(i128(un)*Q-1)/ud;
                    if(Dmin>Dmax)continue;
                    i64 D0=(i128(r)*Q)%m;
                    i64 v=(Dmin-D0)/m;if(D0+v*m<Dmin)++v;
                    for(i64 D=D0+v*m;D<=Dmax;D+=m) {
                        ++n.crt_ds;
                        if(G%D)continue;
                        ++n.d_divides;
                        assert((2*eps*Q-D)%s==0 && (D-eta*Q)%(2*w)==0);
                        i64 a=(2*eps*Q-D)/s,c=(D-eta*Q)/(2*w);
                        if(a<b || c<d)continue;
                        i64 A=a*b,C=c*d;
                        if((D+j*A)%2)continue;
                        i64 E=(D+j*A)/2;
                        if(!full_core(A,C,D,Q,E,j,n))continue;
                        if(std::gcd(A,std::abs(E-eps*Q))!=a || std::gcd(A,std::abs(E+eps*Q))!=b ||
                           std::gcd(C,D-eta*Q)!=c || std::gcd(C,D+eta*Q)!=d)continue;
#ifdef _OPENMP
#pragma omp critical(oriented_found)
#endif
                        {
                        out<<"{\"j\":"<<j<<",\"eps\":"<<eps<<",\"eta\":"<<eta
                           <<",\"b\":"<<b<<",\"d\":"<<d<<",\"u\":"<<u<<",\"w\":"<<w
                           <<",\"s\":"<<s<<",\"A\":"<<A<<",\"C\":"<<C<<",\"D\":"<<D
                           <<",\"Q\":"<<Q<<",\"E\":"<<E<<",\"F\":"<<F<<",\"G\":"<<G<<"}\n";
                        out.flush();
                        std::cerr<<"ORIENTED CANDIDATE A="<<A<<" b="<<b<<" d="<<d<<" eps="<<eps<<" eta="<<eta<<"\n";
                        }
                    }
                  }
                }
            }
        }
    }
}
static int known_control(const std::string &prefix) {
    const i64 A=1089859,C=1627375,D=3121631,Q=2087631,E=2105745;const int j=1;
    std::ofstream out(prefix+"_known_control.jsonl");
    for(int eps:{1,-1})for(int eta:{1,-1}) {
        i64 a=std::gcd(A,std::abs(E-eps*Q)),b=A/a;
        i64 c=std::gcd(C,D-eta*Q),d=C/c;
        i64 u=(E-eps*Q)/(2*a),w=(D-eta*Q)/(2*c),s=j*b-4*u,S=eps*s;
        assert(S>0 && A==a*b && C==c*d && E-eps*Q==2*u*a && D-eta*Q==2*w*c);
        assert(2*eps*Q-D==s*a);
        i64 k=2*eps-eta,ell=2*eps+eta;
        assert(std::gcd(b,u)==1 && std::gcd(d,w)==1);
        assert(std::gcd(S,d)==std::gcd(d,std::abs(ell)));
        assert(std::gcd(b,w)==std::gcd(b,std::abs(ell)));
        assert(std::abs(k)%std::gcd(S,w)==0);
        i64 ln,ld,un,ud;
        assert(oriented_interval(j,eps,eta,b,d,S,w,ln,ld,un,ud));
        assert(i128(ln)*Q<i128(ld)*D && i128(ud)*D<i128(un)*Q);
        i64 r=((2*eps)%S+S)%S,m=S;
        assert(merge(r,m,eta+2*w,4*w) && merge(r,m,(b-2*eps)%b,b) && merge(r,m,(d-eta)%d,d));
        assert((i128(r)*Q-D)%m==0);
        i64 F=d*d*S*S-4*w*w*b*b,G=d*d*S*S-64*w*w*b*b;
        assert(F%Q==0 && G%D==0 && std::gcd(Q,m)==1 && std::gcd(D,m)==1);
        Counters n;assert(full_core(A,C,D,Q,E,j,n));
        out<<"{\"eps\":"<<eps<<",\"eta\":"<<eta<<",\"b\":"<<b<<",\"d\":"<<d
           <<",\"a\":"<<a<<",\"c\":"<<c<<",\"u\":"<<u<<",\"w\":"<<w<<",\"s\":"<<s
           <<",\"gcd_S_w\":"<<std::gcd(S,w)<<",\"F\":"<<F<<",\"G\":"<<G
           <<",\"CRT_modulus\":"<<m<<",\"CRT_r\":"<<r<<",\"small_factor_eligible\":"
           <<((b<=a && d<=c)?"true":"false")<<",\"all_checks_pass\":true}\n";
    }
    std::cout<<"four genuine known-core orientations verified\n";return 0;
}
int main(int argc,char **argv) {
    if(argc>1 && std::string(argv[1])=="--control-known")
        return known_control(argc>2?argv[2]:"cierre_unicidad/fourchart");
    i64 lim=argc>1?std::atoll(argv[1]):101;
    std::string prefix=argc>2?argv[2]:"cierre_unicidad/fourchart101";
    int threads=argc>3?std::atoi(argv[3]):1;
    int mode=argc>4?std::atoi(argv[4]):0; // 0 all four, 1 excludes old (+,+), 2 only old
    assert(lim>=3 && lim*lim<100000000LL && threads>=1 && threads<=32);
#ifdef _OPENMP
    omp_set_num_threads(threads);
#endif
    auto started=std::chrono::steady_clock::now();
    build_odd_divisor_table(13*lim*lim);
    Counters n;std::ofstream out(prefix+"_candidates.jsonl");
#ifdef _OPENMP
#pragma omp parallel for reduction(countsum:n) schedule(dynamic,1)
#endif
    for(i64 b=3;b<=lim;b+=2) {
        for(i64 d=3;d<=lim;d+=2)if(std::gcd(b,d)==1)
            for(int eps:{1,-1})for(int eta:{1,-1}) {
                if(mode==1 && eps==1 && eta==1)continue;
                if(mode==2 && !(eps==1 && eta==1))continue;
                oriented_pair(b,d,eps,eta,n,out);
            }
        if(b%50==1) {
#ifdef _OPENMP
#pragma omp critical(oriented_progress)
#endif
            std::cerr<<"completed_b="<<b<<" local_cells="<<n.geo<<"\n";
        }
    }
    double elapsed=std::chrono::duration<double>(std::chrono::steady_clock::now()-started).count();
    std::ofstream report(prefix+"_result.json");
    report<<"{\"completed\":true,\"limit\":"<<lim<<",\"mode\":"<<mode<<",\"threads\":"<<threads
          <<",\"small_factor_rule\":\"b<=a,d<=c\",\"oriented_pairs\":"<<n.pairs
          <<",\"raw_cells_after_s_filters\":"<<n.raw<<",\"gcd_cells\":"<<n.gcd
          <<",\"real_feasible_cells\":"<<n.geo<<",\"Q_divisors\":"<<n.qs
          <<",\"CRT_D_candidates\":"<<n.crt_ds<<",\"D_divides_G\":"<<n.d_divides
          <<",\"primitive_geometry\":"<<n.primitive<<",\"four_gates\":"<<n.gates
          <<",\"elapsed_seconds\":"<<elapsed<<"}\n";
    std::cout<<"completed oriented_pairs="<<n.pairs<<" cells="<<n.geo<<" candidates="<<n.gates<<" seconds="<<elapsed<<"\n";
}
