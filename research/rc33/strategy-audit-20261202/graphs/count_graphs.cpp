#include <array>
#include <algorithm>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <numeric>
#include <vector>
using F=std::array<int,5>;
struct Fn{F a; bool perm;};
bool commutes(const F& a,const F& p){for(int i=0;i<5;i++)if(a[p[i]]!=p[a[i]])return false;return true;}
bool strongly_connected(const F& a,const F& b){
 unsigned r[5];for(int i=0;i<5;i++)r[i]=(1u<<i)|(1u<<a[i])|(1u<<b[i]);
 for(int k=0;k<5;k++)for(int i=0;i<5;i++)if(r[i]&(1u<<k))r[i]|=r[k];
 for(int i=0;i<5;i++)if(r[i]!=31u)return false;
 return true;
}
int main(){
 const std::vector<std::pair<F,int>> classes={
 {{0,1,2,3,4},1},{{1,0,2,3,4},10},{{1,0,3,2,4},15},
 {{1,2,0,3,4},20},{{1,2,0,4,3},20},{{1,2,3,0,4},30},{{1,2,3,4,0},24}};
 std::uint64_t total=0,total_sc=0,total_sc_n=0,total_sc_pp=0,total_sc_nn=0;
 std::cout<<"class_index,class_size,commuting_functions,all_fixed_pairs,sc_fixed_pairs,sc_nonperm_fixed_pairs,sc_bothperm_fixed_pairs,sc_bothnonperm_fixed_pairs\n";
 for(int ci=0;ci<(int)classes.size();ci++){
  auto [p,sz]=classes[ci];std::vector<Fn> fs;
  for(int n=0;n<3125;n++) {int v=n;F a;unsigned mask=0;for(int i=0;i<5;i++){a[i]=v%5;v/=5;mask|=1u<<a[i];}if(commutes(a,p))fs.push_back({a,mask==31u});}
  std::uint64_t sc=0,non=0,pp=0,nn=0;
  for(const auto&a:fs)for(const auto&b:fs)if(strongly_connected(a.a,b.a)){sc++;if(a.perm&&b.perm)pp++;else non++;if(!a.perm&&!b.perm)nn++;}
  auto all=std::uint64_t(fs.size())*fs.size();
  std::cout<<ci<<','<<sz<<','<<fs.size()<<','<<all<<','<<sc<<','<<non<<','<<pp<<','<<nn<<'\n';
  total+=sz*all;total_sc+=sz*sc;total_sc_n+=sz*non;total_sc_pp+=sz*pp;total_sc_nn+=sz*nn;
 }
 std::cout<<"orbits_all="<<total/120<<" orbits_sc="<<total_sc/120<<" orbits_sc_at_least_one_nonperm="<<total_sc_n/120<<" orbits_sc_bothperm="<<total_sc_pp/120<<" orbits_sc_bothnonperm="<<total_sc_nn/120<<'\n';
 std::cout<<"burnside_remainders="<<total%120<<','<<total_sc%120<<','<<total_sc_n%120<<','<<total_sc_pp%120<<','<<total_sc_nn%120<<'\n';
}
