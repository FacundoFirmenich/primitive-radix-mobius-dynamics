#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <vector>
#include <deque>
#include <iostream>
#include <cassert>
using R=mpq_class;using I=std::pair<R,R>;using V=std::vector<I>;
int B=207;const R H(1,2),U(1);
int floorq(R x){mpz_class z;mpz_fdiv_q(z.get_mpz_t(),x.get_num_mpz_t(),x.get_den_mpz_t());return z.get_si();}
R inv(int g,int k,R y){if(!g)return R((y+k)/B);return R(B*y/(1+(B-1+k)*y));}
R f(int g,int k,R x){if(!g)return R(B*x-k);return R(x/(B-(B-1+k)*x));}
int digit(int g,R x){return floorq(g?R(B*(1/x-1)):R(B*x));}
V cross(const V&a,const V&b){V c;size_t i=0,j=0;while(i<a.size()&&j<b.size()){R l=std::max(a[i].first,b[j].first),u=std::min(a[i].second,b[j].second);if(l<u)c.emplace_back(l,u);if(a[i].second<b[j].second)++i;else if(b[j].second<a[i].second)++j;else{++i;++j;}}return c;}
V init(){V a[2];for(int g=0;g<2;++g){for(int k=0;k<B;++k){R l=std::max(H,inv(g,k,H)),u=std::min(U,inv(g,k,U));if(l<u)a[g].emplace_back(l,u);}std::sort(a[g].begin(),a[g].end());}return cross(a[0],a[1]);}
std::pair<int,int> hit(const V&d,R l,R u){return {std::upper_bound(d.begin(),d.end(),l,[](const R&x,const I&y){return x<y.second;})-d.begin(),std::lower_bound(d.begin(),d.end(),u,[](const I&x,const R&y){return x.first<y;})-d.begin()};}
int main(int argc,char**argv){if(argc>1)B=std::stoi(argv[1]);bool alternate=argc>2;V d=init();for(int depth=1;depth<=10;++depth){if(d.size()>5000000)return 2;int n=d.size();std::vector<std::array<int,2>> counts(n),ks(n);std::vector<std::array<std::pair<int,int>,2>> edges(n);std::vector<std::vector<std::pair<int,int>>> back(n);std::deque<int> queue;std::vector<char> alive(n,1);for(int i=0;i<n;++i){auto[l,u]=d[i];for(int g=0;g<2;++g){int k=digit(g,(l+u)/2);ks[i][g]=k;R a=f(g,k,l),b=f(g,k,u);assert(H<=a&&a<b&&b<=U);auto [s,t]=hit(d,a,b);edges[i][g]={s,t};counts[i][g]=t-s;if(!alternate)for(int j=s;j<t;++j)back[j].emplace_back(i,g);}if(!counts[i][0]||!counts[i][1])queue.push_back(i);}
if(!alternate){while(!queue.empty()){int j=queue.front();queue.pop_front();if(!alive[j])continue;alive[j]=0;for(auto[i,g]:back[j])if(alive[i]&&!--counts[i][g])queue.push_back(i);}}else{std::vector<int> pref(n+1);bool changed=true;while(changed){changed=false;for(int i=0;i<n;++i)pref[i+1]=pref[i]+alive[i];for(int i=0;i<n;++i)if(alive[i]){for(int g=0;g<2;++g){auto[s,t]=edges[i][g];counts[i][g]=pref[t]-pref[s];}if(!counts[i][0]||!counts[i][1]){alive[i]=0;changed=true;}}}}
int core=0,amb=0;for(int i=0;i<n;++i)if(alive[i]){++core;if(counts[i][0]!=1&&counts[i][1]!=1)++amb;}std::cout<<depth<<" "<<n<<" "<<core<<" "<<amb<<std::endl;if(!amb){for(int i=0;i<n;++i)if(alive[i]){int g=counts[i][0]==1?0:1;int j=edges[i][g].first;while(!alive[j])++j;assert(j<edges[i][g].second);std::cout<<i<<" "<<d[i].first<<" "<<d[i].second<<" "<<g<<" "<<ks[i][g]<<" "<<j<<"\n";}return 0;}V next;for(int i=0;i<n;++i)if(alive[i]){V a[2];for(int g=0;g<2;++g){auto[s,t]=edges[i][g];for(int j=s;j<t;++j)if(alive[j]){R l=std::max(d[i].first,inv(g,ks[i][g],d[j].first)),u=std::min(d[i].second,inv(g,ks[i][g],d[j].second));if(l<u)a[g].emplace_back(l,u);}}V c=cross(a[0],a[1]);next.insert(next.end(),c.begin(),c.end());}d.swap(next);}return 3;}

