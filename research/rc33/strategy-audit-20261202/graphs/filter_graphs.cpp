#include <array>
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <set>
#include <tuple>
#include <vector>
using F=std::array<int,5>;
struct Fn{F a; bool perm;};
bool strongly_connected(const F& a,const F& b){
 unsigned r[5];for(int i=0;i<5;i++)r[i]=(1u<<i)|(1u<<a[i])|(1u<<b[i]);
 for(int k=0;k<5;k++)for(int i=0;i<5;i++)if(r[i]&(1u<<k))r[i]|=r[k];
 for(int i=0;i<5;i++)if(r[i]!=31u)return false;
 return true;
}
int nexts[10];unsigned forbid,co[10];
void cycles(int start,int v,unsigned seen,unsigned used,int nt,int ns){
 for(int l=0;l<2;l++){
  int e=2*v+l,w=nexts[e];int t=nt+(l==0),s=ns+(l==1);unsigned u=used|(1u<<e);
  if(w==start){
   if(t<2||s<2)forbid|=u;
   for(int a=0;a<10;a++)if(u&(1u<<a))co[a]|=u;
  }else if(w>start&&!(seen&(1u<<w)))cycles(start,w,seen|(1u<<w),u,t,s);
 }
}
int main(){
 std::vector<Fn> fs;for(int n=0;n<3125;n++){int v=n;F a;unsigned mask=0;for(int i=0;i<5;i++){a[i]=v%5;v/=5;mask|=1u<<a[i];}fs.push_back({a,mask==31u});}
 std::vector<F> ps;F perm={0,1,2,3,4};do{ps.push_back(perm);}while(std::next_permutation(perm.begin(),perm.end()));
 std::set<std::tuple<int,int,unsigned>> canonical;
 std::uint64_t raw=0,eligible=0,subset_hist[11]={},injective_hist[11]={},allowed_hist[11]={};
 for(int ai=0;ai<3125;ai++)for(int bi=0;bi<3125;bi++){
  const Fn&a=fs[ai],&b=fs[bi];if(a.perm&&b.perm)continue;if(!strongly_connected(a.a,b.a))continue;raw++;
  for(int i=0;i<5;i++){nexts[2*i]=a.a[i];nexts[2*i+1]=b.a[i];}forbid=0;std::fill(co,co+10,0u);
  for(int i=0;i<5;i++)cycles(i,i,1u<<i,0,0,0);
  unsigned allowed=1023u^forbid;allowed_hist[__builtin_popcount(allowed)]++;
  bool any=false;
  for(unsigned sub=allowed;sub;sub=(sub-1)&allowed){
   if(!a.perm&&!(sub&341u))continue;if(!b.perm&&!(sub&682u))continue;
   bool ok=true;for(int e=0;e<10;e++)if(sub&(1u<<e)){if((co[e]&sub)!=(1u<<e)){ok=false;break;}}
   if(!ok)continue;any=true;subset_hist[__builtin_popcount(sub)]++;
   unsigned seen_t=0,seen_s=0;bool inj=true;
   for(int e=0;e<10;e++)if(!(sub&(1u<<e))){unsigned&seen=(e%2)?seen_s:seen_t;unsigned bit=1u<<nexts[e];if(seen&bit){inj=false;break;}seen|=bit;}
   if(inj){
    injective_hist[__builtin_popcount(sub)]++;
    std::tuple<int,int,unsigned> best={3125,3125,1024};
    for(auto&p:ps){F aa,bb;unsigned ssub=0;for(int i=0;i<5;i++){aa[p[i]]=p[a.a[i]];bb[p[i]]=p[b.a[i]];for(int l=0;l<2;l++)if(sub&(1u<<(2*i+l)))ssub|=1u<<(2*p[i]+l);}int an=0,bn=0;for(int i=4;i>=0;i--){an=an*5+aa[i];bn=bn*5+bb[i];}best=std::min(best,std::make_tuple(an,bn,ssub));}
    canonical.insert(best);
   }
  }
  if(any)eligible++;
 }
 std::ofstream canout("canonical_cycle_injective.txt");for(auto [a,b,s]:canonical)canout<<a<<' '<<b<<' '<<s<<'\n';
 std::cout<<"raw_labelled="<<raw<<" cycle_eligible_labelled="<<eligible<<" cycle_eligible_orbits="<<eligible/120<<'\n';
 for(int i=0;i<=10;i++)std::cout<<"allowed_edges="<<i<<" graph_count="<<allowed_hist[i]<<" compatible_strict_subsets="<<subset_hist[i]<<" subset_orbits="<<subset_hist[i]/120<<" injective_labelled="<<injective_hist[i]<<" injective_orbits="<<injective_hist[i]/120<<'\n';
}
