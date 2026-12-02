#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>

// Exhaustive residue enumeration of the original local contract.
// No derived density formula, sign decomposition or CRT shortcut is used
// to accept a tuple with an active modulus. A base residue is tested directly.
int main() {
    std::vector<std::pair<int,int>> cases = {
        {3,1},{5,1},{7,1},{11,1},{13,1},{17,1},{19,1},
        {3,2},{3,3},{5,2},{7,2}
    };
    for (auto [p,n] : cases) {
        int modulus=1;
        for(int i=0;i<n;++i) modulus*=p;
        std::vector<int> power(modulus);
        for(int a=0;a<modulus;++a) power[a]=std::gcd(a,modulus);
        for(int j : {1,-1}) {
            std::array<std::uint64_t,5> counts{};
            for(int A=0;A<modulus;++A)
            for(int C=0;C<modulus;++C)
            for(int Q=0;Q<modulus;++Q)
            for(int E=0;E<modulus;++E) {
                int D=(2*E-j*A)%modulus;
                if(D<0) D+=modulus;
                std::array<int,4> v{A,C,D,Q};
                int zero_count=0,which=0;
                for(int k=0;k<4;++k) if(v[k]%p==0) {++zero_count;which=k+1;}
                if(zero_count>1 || (A%p==0 && E%p==0)) continue;
                if(zero_count==0) {
                    // All four gate moduli are units. B=1 works for E;
                    // because p is odd it has an even integer lift.
                    ++counts[0]; continue;
                }
                int a=power[A],c=power[C],d=power[D],q=power[Q],e=power[E];
                if((E*E-Q*Q)%a || (D*D-Q*Q)%c ||
                   (C*C-4*A*A)%d || (C*C-A*A)%q) continue;
                bool exists=false;
                for(int B=0;B<modulus && !exists;++B) {
                    exists=(B*Q-E)%a==0 && (B*Q-D)%c==0 &&
                           (B*C-2*A)%d==0 && (B*A-C)%q==0 && (B-1)%e==0;
                }
                if(exists) ++counts[which];
            }
            std::uint64_t total=std::accumulate(counts.begin(),counts.end(),std::uint64_t{0});
            std::cout << "{\"p\":" << p << ",\"n\":" << n
                      << ",\"modulus\":" << modulus << ",\"j\":" << j
                      << ",\"residues_examined\":" << std::uint64_t(modulus)*modulus*modulus*modulus
                      << ",\"accepted\":" << total << ",\"by_active_modulus\":[";
            for(int i=0;i<5;++i) std::cout << (i?",":"") << counts[i];
            std::cout << "]}\n";
        }
    }
}
