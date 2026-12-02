#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <map>
#include <numeric>
#include <string>
#include <vector>
using i64=long long; using i128=__int128_t;
struct Rat {i64 n,d;};
bool lt(Rat a,Rat b){return (i128)a.n*b.d<(i128)b.n*a.d;}
struct Window {
 Rat lo{1,1},hi{2,1}; bool ok=true;
 void gt(i64 a,i64 b){
  if(a==0){if(b>=0)ok=false;return;}
  if(a>0){Rat q{b,a};if(lt(lo,q))lo=q;}
  else{Rat q{-b,-a};if(lt(q,hi))hi=q;}
 }
};
i64 mod(i128 a,i64 m){i64 r=(i64)(a%m);return r<0?r+m:r;}
i64 egcd(i64 a,i64 b,i64 &x,i64 &y){
 if(!b){x=1;y=0;return a;}i64 u,v,g=egcd(b,a%b,u,v);x=v;y=u-(a/b)*v;return g;
}
bool merge(i64 &r,i64 &m,i64 a,i64 n){
 a=mod(a,n);i64 g=std::gcd(m,n),delta=a-r;
 if(delta%g)return false;i64 nn=n/g;
 if(nn==1)return true;i64 x,y;egcd(m/g,nn,x,y);
 i64 k=mod((i128)(delta/g)*x,nn);
 i128 mm=(i128)m*nn;
 if(mm>INT64_MAX){std::cerr<<"CRT overflow\n";std::exit(2);}
 r=mod((i128)r+(i128)m*k,(i64)mm);m=(i64)mm;return true;
}
std::vector<int> spf;
void add_factors(i64 n,std::map<i64,int>& factors){
 if(n<0)n=-n;while(n>1){i64 p=spf.at((size_t)n);int k=0;do{n/=p;++k;}while(n%p==0);if(p!=2)factors[p]+=k;}
}
std::vector<i64> divisors(i64 u,i64 v,i64 M){
 std::map<i64,int> factors;add_factors(u,factors);add_factors(v,factors);
 std::vector<i64> out{1};
 for(auto [p,k]:factors){if(M%p==0)continue;size_t n=out.size();i64 power=1;
  for(int j=1;j<=k;++j){power*=p;for(size_t z=0;z<n;++z)out.push_back(out[z]*power);}}
 return out;
}
bool core(i64 A,i64 C,i64 D,i64 Q,i64 E,int j){
 if(!(A<C&&C<Q&&Q<2*A&&2*A<D&&D<2*C&&A<E&&E<2*A&&E!=Q))return false;
 if(((A|C|D|Q|E)&1)==0)return false;
 for(i64 x:{A,C,D,Q,E})if((x&1)==0)return false;
 i64 vals[]={A,C,D,Q};for(int i=0;i<4;i++)for(int k=i+1;k<4;k++)if(std::gcd(vals[i],vals[k])!=1)return false;
 if(std::gcd(A,E)!=1||D!=2*E-j*A)return false;
 return ((i128)E*E-(i128)Q*Q)%A==0&&((i128)D*D-(i128)Q*Q)%C==0
  &&((i128)C*C-4*(i128)A*A)%D==0&&((i128)C*C-(i128)A*A)%Q==0;
}
int main(int argc,char** argv){
 if(argc!=4&&argc!=6){std::cerr<<"usage: dual_dq_atlas EMAX FMAX OUTPUT_PREFIX [EMIN FMIN]\n";return 2;}
 i64 em=std::stoll(argv[1]),fm=std::stoll(argv[2]),emin=argc==6?std::stoll(argv[4]):3,fmin=argc==6?std::stoll(argv[5]):3;
 if(emin<3||fmin<3||em<emin||fm<fmin||(i128)3*em*fm>100000000){std::cerr<<"invalid supported factor bounds\n";return 2;}
 std::string prefix=argv[3];auto start=std::chrono::steady_clock::now();
 int bound=(int)(3*em*fm);spf.resize(bound+1);for(int i=2;i<=bound;i++)if(!spf[i]){spf[i]=i;if((i64)i*i<=bound)for(i64 k=(i64)i*i;k<=bound;k+=i)if(!spf[k])spf[k]=i;}
 std::ofstream out(prefix+".jsonl");if(!out)return 2;
 uint64_t pairs=0,cells=0,windows=0,crt_ok=0,a_divisors=0,c_positions=0,divisor_gate=0,primitive_four_gates=0;
 for(i64 e=emin+(emin%2==0);e<=em;e+=2)for(i64 f=fmin+(fmin%2==0);f<=fm;f+=2){
  if(std::gcd(e,f)!=1)continue;++pairs;
  for(int theta:{-1,1})for(int zeta:{-1,1}){
   i64 vlo=theta==1?1:e+1,vhi=theta==1?(e-1)/2:2*e-1;
   if(vlo%2==0)++vlo;
   i64 tlo=zeta==1?1:f/2+1,thi=zeta==1?(f-1)/4:f-1;
   for(i64 v=vlo;v<=vhi;v+=2){if(std::gcd(v,e)!=1)continue;
    for(i64 t=tlo;t<=thi;++t){if(std::gcd(t,f)!=1)continue;
     for(int j:{-1,1}){
      ++cells;Window W;
      W.gt(f-2*t,zeta*f);W.gt(-f,-4*t-zeta*f);W.gt(-theta*e,2*v-2*e);
      W.gt(theta*e+2*v,2*e);W.gt(-theta*e,(2-j)*v-2*e);W.gt(theta*e,2*e-(4-j)*v);
      if(!W.ok||!lt(W.lo,W.hi))continue;++windows;
      i64 R=0,M=1;if(!merge(R,M,2*theta,v)||!merge(R,M,zeta+2*t,4*t)||!merge(R,M,-2*theta,e)||!merge(R,M,-zeta,f))continue;++crt_ok;
      i64 X=f*v,Y=e*t,F=X*X-Y*Y,G=X*X-16*Y*Y;
      if(F==0||G==0){std::cerr<<"unexpected zero resultant\n";return 3;}
      for(i64 A:divisors(X-Y,X+Y,M)){++a_divisors;if(A<=1)continue;
       i64 low=(i64)(((i128)W.lo.n*A)/W.lo.d)+1;
       i64 high=(i64)(((i128)W.hi.n*A-1)/W.hi.d);
       if(low>high)continue;i64 residue=mod((i128)R*A,M);
       i64 C=low+mod((i128)residue-low,M);
       for(;C<=high;C+=M){++c_positions;if(G%C)continue;++divisor_gate;
        i128 dn=(i128)e*(2*A-theta*C),qn=(i128)f*(C-zeta*A);
        if(dn%v||qn%(2*t))continue;i64 D=(i64)(dn/v),Q=(i64)(qn/(2*t));
        if((D+j*A)%2)continue;i64 E=(D+j*A)/2;
        if(!core(A,C,D,Q,E,j))continue;
        if(e!=D/std::gcd(D,2*A-theta*C)||f!=Q/std::gcd(Q,C-zeta*A))continue;
        ++primitive_four_gates;
        out<<"{\"j\":"<<j<<",\"A\":"<<A<<",\"C\":"<<C<<",\"D\":"<<D<<",\"Q\":"<<Q<<",\"E\":"<<E
           <<",\"e\":"<<e<<",\"f\":"<<f<<",\"v\":"<<v<<",\"t\":"<<t<<",\"theta\":"<<theta<<",\"zeta\":"<<zeta<<"}\n";
       }
      }
     }
    }
   }
  }
 }
 out.close();double seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
 std::ofstream summary(prefix+"_summary.json");
 summary<<"{\"completed\":true,\"e_min\":"<<emin<<",\"e_max\":"<<em<<",\"f_min\":"<<fmin<<",\"f_max\":"<<fm
 <<",\"pairs\":"<<pairs<<",\"cofactor_cells\":"<<cells<<",\"real_windows\":"<<windows<<",\"CRT_cells\":"<<crt_ok
 <<",\"A_divisors\":"<<a_divisors<<",\"C_positions\":"<<c_positions<<",\"C_divisibility_pass\":"<<divisor_gate
 <<",\"primitive_four_gates\":"<<primitive_four_gates<<",\"seconds\":"<<seconds<<"}\n";
 std::cout<<prefix<<" completed in "<<seconds<<" seconds; candidates="<<primitive_four_gates<<"\n";
}
