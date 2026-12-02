#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <deque>
#include <iostream>
#include <numeric>
#include <string>
#include <unordered_map>
#include <vector>

using u64=std::uint64_t;
struct Point{int p,q;};
u64 key(int p,int q){return (u64(q)<<32)|unsigned(p);}

int inverse_mod(int a,int m){
    std::int64_t r=a,s=m,u=1,v=0;
    while(s){auto k=r/s;auto t=r-k*s;r=s;s=t;t=u-k*v;u=v;v=t;}
    assert(r==1);u%=m;if(u<0)u+=m;return int(u);
}

void run(u64 B,int Q){
    auto tic=std::chrono::steady_clock::now();
    std::vector<std::vector<int>> byq(Q+1);
    std::vector<unsigned char> mark(Q+1);
    std::vector<int> path;
    std::vector<Point> points;
    for(int q=2;q<=Q;++q){
        int r=std::gcd(B,u64(q));auto &out=byq[q];
        if(r>1){
            int d=q/r;
            if(byq[d].empty())continue;
            int inv=inverse_mod((B/r)%d,d);
            for(int y:byq[d]){
                int p0=u64(inv)*y%d;
                int lo=q/2+1;
                int t=std::max(0,(lo-p0+d-1)/d);
                for(int p=p0+t*d;p<q;p+=d)
                    if(std::gcd(p,q)==1)out.push_back(p);
            }
        }else{
            std::fill(mark.begin(),mark.begin()+q,0);
            u64 b=B%q;
            for(int p=q/2+1;p<q;++p){
                if(mark[p])continue;
                path.clear();int x=p;
                while(x>q/2 && mark[x]==0){
                    mark[x]=3;path.push_back(x);x=b*x%q;
                }
                bool high=x>q/2 && (mark[x]==3 || mark[x]==2);
                for(int y:path)mark[y]=high?2:1;
                if(high && std::gcd(p,q)==1)
                    out.insert(out.end(),path.begin(),path.end());
            }
        }
        std::sort(out.begin(),out.end());
        assert(std::adjacent_find(out.begin(),out.end())==out.end());
        for(int p:out)points.push_back({p,q});
    }
    int n=points.size();
    std::unordered_map<u64,int> index;index.reserve(2*n+1);
    for(int i=0;i<n;++i)index.emplace(key(points[i].p,points[i].q),i);
    std::vector<std::array<int,2>> next(n);
    std::vector<std::vector<int>> back(n);
    std::vector<unsigned char> alive(n,1);
    std::deque<int> queue;
    for(int i=0;i<n;++i){
        auto [p,q]=points[i];int g=std::gcd(B,u64(q));
        int a=(B%q)*p%q/g,d=q/g;
        auto t=index.find(key(a,d));assert(t!=index.end());next[i][0]=t->second;
        g=std::gcd(B,u64(p));a=p/g;d=(p+(B%p)*(q-p)%p)/g;
        auto s=index.find(key(a,d));next[i][1]=s==index.end()?-1:s->second;
        for(int k:next[i])if(k>=0)back[k].push_back(i);
        if(next[i][1]<0)queue.push_back(i);
    }
    while(!queue.empty()){
        int v=queue.front();queue.pop_front();
        if(!alive[v])continue;alive[v]=0;
        for(int u:back[v])if(alive[u])queue.push_back(u);
    }
    int kept=std::accumulate(alive.begin(),alive.end(),0);
    std::vector<unsigned char> seen(n);std::vector<int> order;
    for(int root=0;root<n;++root)if(alive[root]&&!seen[root]){
        std::vector<std::pair<int,int>> stack{{root,0}};seen[root]=1;
        while(!stack.empty()){
            auto [v,k]=stack.back();
            if(k==2){order.push_back(v);stack.pop_back();continue;}
            ++stack.back().second;int u=next[v][k];assert(u>=0&&alive[u]);
            if(!seen[u]){seen[u]=1;stack.emplace_back(u,0);}
        }
    }
    std::vector<int> comp(n,-1);std::vector<std::vector<int>> blocks;
    for(auto it=order.rbegin();it!=order.rend();++it)if(comp[*it]<0){
        int id=blocks.size();std::vector<int> block{*it};comp[*it]=id;
        for(std::size_t k=0;k<block.size();++k)
            for(int u:back[block[k]])if(alive[u]&&comp[u]<0){comp[u]=id;block.push_back(u);}
        blocks.push_back(std::move(block));
    }
    int terminals=0,nonperm=0,max_size=0;
    std::vector<std::vector<int>> witnesses,seeds;
    for(int c=0;c<int(blocks.size());++c){
        const auto &block=blocks[c];bool terminal=true;
        for(int v:block)for(int u:next[v])if(comp[u]!=c)terminal=false;
        if(!terminal)continue;++terminals;max_size=std::max(max_size,int(block.size()));
        bool perm=true;
        for(int g=0;g<2;++g){std::vector<int> images;for(int v:block)images.push_back(next[v][g]);
            std::sort(images.begin(),images.end());
            if(std::adjacent_find(images.begin(),images.end())!=images.end())perm=false;}
        if(!perm){++nonperm;witnesses.push_back(block);}
        else if(block.size()>=3)seeds.push_back(block);
    }
    double seconds=std::chrono::duration<double>(std::chrono::steady_clock::now()-tic).count();
    std::cout<<"{\"B\":"<<B<<",\"Q\":"<<Q<<",\"T_survivors\":"<<n
        <<",\"closed_points\":"<<kept<<",\"terminal_components\":"<<terminals
        <<",\"max_component_size\":"<<max_size<<",\"nonpermutational_components\":"<<nonperm
        <<",\"seconds\":"<<seconds<<",\"witnesses\":[";
    for(int j=0;j<int(witnesses.size());++j){if(j)std::cout<<",";std::cout<<"[";
        for(int k=0;k<int(witnesses[j].size());++k){if(k)std::cout<<",";auto x=points[witnesses[j][k]];
            std::cout<<"\""<<x.p<<"/"<<x.q<<"\"";}
        std::cout<<"]";}
    std::cout<<"],\"permutation_seeds\":[";
    for(int j=0;j<int(seeds.size());++j){if(j)std::cout<<",";std::cout<<"[";
        for(int k=0;k<int(seeds[j].size());++k){if(k)std::cout<<",";auto x=points[seeds[j][k]];
            std::cout<<"\""<<x.p<<"/"<<x.q<<"\"";}
        std::cout<<"]";}
    std::cout<<"],\"scope\":\"all finite rational components whose every reduced denominator is at most Q\"}"<<std::endl;
}

int main(int argc,char **argv){
    if(argc==5 && std::string(argv[1])=="--range"){
        int Q=std::stoi(argv[2]);u64 lo=std::stoull(argv[3]),hi=std::stoull(argv[4]);
        assert(Q>=2&&lo>=2&&hi>=lo);
        for(u64 B=lo;B<=hi;++B)run(B,Q);
        return 0;
    }
    if(argc<3){std::cerr<<"usage: bounded_scc Q B1 [B2 ...]\n";return 2;}
    int Q=std::stoi(argv[1]);assert(Q>=2);
    for(int i=2;i<argc;++i){u64 B=std::stoull(argv[i]);assert(B>=2);run(B,Q);}
}
