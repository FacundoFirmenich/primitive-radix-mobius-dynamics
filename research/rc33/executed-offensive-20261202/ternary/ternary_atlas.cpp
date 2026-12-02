#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <string>
#include <vector>
#include <gmpxx.h>
using u64=uint64_t; using i64=int64_t; using u128=__uint128_t;
using cpp_int=mpz_class;
struct Rat {u64 n,d;};
bool less(Rat x,Rat y){return (u128)x.n*y.d<(u128)y.n*x.d;}
Rat rmax(Rat x,Rat y){return less(x,y)?y:x;}
Rat rmin(Rat x,Rat y){return less(x,y)?x:y;}
i64 egcd(i64 a,i64 b,i64 &x,i64 &y){if(!b){x=1;y=0;return a;}i64 z,w,g=egcd(b,a%b,z,w);x=w;y=z-(a/b)*w;return g;}
u64 inv(u64 a,u64 m){if(m==1)return 0;i64 x,y; i64 g=egcd(a,m,x,y);if(g!=1)throw std::runtime_error("inverse");return (x%(i64)m+(i64)m)%m;}
u64 mod128(u128 a,u64 m){return (u64)(a%m);}
bool small_merge(u64 &a,u64 &m,u64 b,u64 n){
 u64 g=std::gcd(m,n), am=a%n;
 if(am%g!=b%g)return false;
 u64 nn=n/g;
 i64 delta=((i64)b-(i64)am)/(i64)g;
 u64 rhs=(delta%(i64)nn+(i64)nn)%nn;
 u64 k=mod128((u128)rhs*inv((m/g)%nn,nn),nn);
 u64 mm=m*nn; a=(a+(u128)m*k)%mm;m=mm;return true;
}
bool big_merge(cpp_int &a,cpp_int &m,u64 b,u64 n){
 u64 am=mpz_class(a%n).get_ui(),mm=mpz_class(m%n).get_ui();
 u64 g=std::gcd(mm,n);if(am%g!=b%g)return false;
 u64 nn=n/g; i64 delta=((i64)b-(i64)am)/(i64)g;
 u64 rhs=(delta%(i64)nn+(i64)nn)%nn;
 u64 mg=mpz_class((m/g)%nn).get_ui();
 u64 k=mod128((u128)rhs*inv(mg,nn),nn);
 a+=m*k;m*=nn;a%=m;return true;
}
struct Counts {u64 pairs=0,cells=0,canonical=0,windows=0,qdiv=0,dpositions=0,dgate=0,primitive=0,four=0,realized=0;};
std::vector<uint32_t> spf;
void sieve(u64 n){spf.assign(n+1,0);for(u64 p=2;p<=n;p++)if(!spf[p]){spf[p]=p;if(p*p<=n)for(u64 k=p*p;k<=n;k+=p)if(!spf[k])spf[k]=p;}}
void add_factor(u64 n,std::map<u64,int>& fac){while(n>1){u64 p=spf[n];do{fac[p]++;n/=p;}while(n>1 && n%p==0);}}
std::vector<u64> divisors_F(u64 f1,u64 f2){
 std::map<u64,int> fac;add_factor(f1,fac);add_factor(f2,fac);fac.erase(3);
 std::vector<u64> out{1};
 for(auto [p,e]:fac){size_t z=out.size();u64 pe=1;for(int k=1;k<=e;k++){pe*=p;for(size_t i=0;i<z;i++)out.push_back(out[i]*pe);}}
 return out;
}
bool pow2div4(u64 n){return n==1||n==2||n==4;}
bool four_gates(u64 A,u64 C,u64 D,u64 Q){
 return ((u128)9*Q*Q-(u128)D*D)%A==0
 &&((u128)D*D-(u128)Q*Q)%C==0
 &&((u128)9*A*A-(u128)C*C)%D==0
 &&((u128)C*C-(u128)A*A)%Q==0;
}
void search_pair(u64 b,u64 d,Counts &co,std::ostream &out){
 if(b%3==0||d%3==0||2%std::gcd(b,d)!=0)return;co.pairs++;
 for(u64 s=3*b/2+1;s<3*b;s++){
  if(s%3==0||s==2*b||std::gcd(s,b)!=1)continue;
  int j=(s%3)*(b%3)%3;
  for(u64 t=d/2+1;t<d;t++){
   co.cells++;
   if(std::gcd(t,d)!=1||!pow2div4(std::gcd(s,t))||!pow2div4(std::gcd(s,d))||!pow2div4(std::gcd(b,t)))continue;
   co.canonical++;
   Rat lo{3,2},hi{2,1};
   lo=rmax(lo,{d*s+3*b*t,d*s+b*t});
   lo=rmax(lo,{9*b,s+3*b});lo=rmax(lo,{2*d,2*d-t});
   hi=rmin(hi,{d+t,d});hi=rmin(hi,{6*b-s,2*b});
   if(!less(lo,hi))continue;co.windows++;
   u64 r1=0,l1=1,r2=0,l2=1;bool ok1=true,ok2=true;
   std::array<u64,4> mods{s,t,b,d};std::array<i64,4> cf{3,1,-3,-1};
   for(int z=0;z<4;z++){
    u64 n=mods[z];u64 v1=(cf[z]%(i64)n+(i64)n)%n,v2=(2*cf[z]%(i64)n+(i64)n)%n;
    if(ok1)ok1=small_merge(r1,l1,v1,n);
    if(ok2)ok2=small_merge(r2,l2,v2,n);
   }
   if(!ok1&&!ok2)continue;
   u64 period=ok1?l1:l2;
   u64 F1=d*s-b*t,F2=d*s+b*t;
   u128 G=(u128)(9*b*t-d*s)*(9*b*t+d*s);
   auto qdivs=divisors_F(F1,F2);
   for(u64 Q:qdivs){
    if(Q<=d||2*Q<=3*b||(!ok1&&(Q&1)))continue;co.qdiv++;
    u64 dl=(u128)Q*lo.n/lo.d+1,du=((u128)Q*hi.n-1)/hi.d;
    if(dl>du)continue;
    u64 residue=ok1?mod128((u128)Q*r1,period):mod128((u128)(Q/2)*r2,period);
    u64 D=residue;if(D<dl)D+=((dl-D+period-1)/period)*period;
    for(;D<=du;D+=period){
     co.dpositions++;if(G%D)continue;co.dgate++;
     u64 a=(3*Q-D)/s,c=(D-Q)/t;
     if(!a||!c||((3*Q-D)%s)||((D-Q)%t))throw std::runtime_error("reconstruction");
     u64 A=a*b,C=c*d;
     if((D+j*A)%3)throw std::runtime_error("completion mod3");
     u64 E=(D+j*A)/3;
     if(E==Q||A%3==0||C%3==0||D%3==0||Q%3==0||E%3==0)continue;
     if(!(A<C&&C<Q&&Q<2*A&&3*A<D&&D<2*C&&A<E&&E<2*A))throw std::runtime_error("chamber");
     if(std::gcd(A,Q)!=1||std::gcd(C,Q)!=1||std::gcd(C,D)!=1||std::gcd(A,D)!=1||std::gcd(A,E)!=1)continue;
     if(2%std::gcd(A,C)||2%std::gcd(D,Q))continue;
     u64 emq=E>Q?E-Q:Q-E;
     if(std::gcd(A,emq)!=a||std::gcd(C,D-Q)!=c)continue;
     co.primitive++;
     if(!four_gates(A,C,D,Q))continue;co.four++;
     std::array<std::pair<u64,u64>,6> rows{{{mod128((u128)E*inv(Q%A,A),A),A},{mod128((u128)D*inv(Q%C,C),C),C},{mod128((u128)3*A*inv(C%D,D),D),D},{mod128((u128)C*inv(A%Q,Q),Q),Q},{1,E},{0,3}}};
     cpp_int B=0,M=1;bool ok=true;
     for(auto [z,m]:rows)if(!big_merge(B,M,z,m)){ok=false;break;}
     if(B<2)B+=M;
     out<<"{\"A\":"<<A<<",\"C\":"<<C<<",\"D\":"<<D<<",\"Q\":"<<Q<<",\"E\":"<<E<<",\"j\":"<<j<<",\"b\":"<<b<<",\"d\":"<<d<<",\"s\":"<<s<<",\"t\":"<<t<<",\"CRT\":"<<(ok?"true":"false");
     if(ok){co.realized++;out<<",\"base\":\""<<B<<"\",\"period\":\""<<M<<"\"";}
     out<<"}\n";out.flush();
    }
   }
  }
 }
}
int main(int argc,char**argv){
 if(argc<4){std::cerr<<"usage: ternary_atlas BMAX DMAX output-prefix [BMIN DMIN]\n";return 2;}
 u64 bm=std::stoull(argv[1]),dm=std::stoull(argv[2]),bmin=argc>4?std::stoull(argv[4]):2,dmin=argc>5?std::stoull(argv[5]):2;
 std::string prefix=argv[3];auto start=std::chrono::steady_clock::now();sieve(4*bm*dm+1);Counts co;
 std::ofstream out(prefix+".jsonl");for(u64 b=bmin;b<=bm;b++)for(u64 d=dmin;d<=dm;d++)search_pair(b,d,co,out);
 double sec=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
 std::ofstream summary(prefix+"_summary.json");
 summary<<"{\n\"BMIN\":"<<bmin<<",\"BMAX\":"<<bm<<",\"DMIN\":"<<dmin<<",\"DMAX\":"<<dm<<",\n\"pairs\":"<<co.pairs<<",\"cells\":"<<co.cells<<",\"canonical_cells\":"<<co.canonical<<",\"window_cells\":"<<co.windows<<",\"Q_divisors\":"<<co.qdiv<<",\"D_positions\":"<<co.dpositions<<",\"D_gate\":"<<co.dgate<<",\"primitive\":"<<co.primitive<<",\"four_gates\":"<<co.four<<",\"realized\":"<<co.realized<<",\"seconds\":"<<sec<<"\n}\n";
 std::cout<<co.pairs<<" pairs, "<<co.cells<<" cells, "<<co.windows<<" windows, "<<co.four<<" four gates, "<<co.realized<<" realized, "<<sec<<" sec\n";
}
