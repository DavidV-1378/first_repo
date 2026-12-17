//https://usaco.org/index.php?page=viewproblem2&cpid=1301//

#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    long long N, K;
    cin >> N >> K;

    long long ans = 0;
    
    vector<long long> d(N);

    for (int i = 0; i < N; ++i) {
        cin >> d[i];
    }



    return 0;
}