//https://usaco.org/index.php?page=viewproblem2&cpid=736//

#include <iostream>
#include <string>
#include <vector>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    freopen("cownomics.in", "r", stdin);
    freopen("cownomics.out", "w", stdout);

    int N, M;
    cin >> N >> M;

    int ans = 0;

    vector<string> spotty(N), plain(N);

    for (int i = 0; i < N; ++i) {
        cin >> spotty[i];
    }
    for (int i = 0; i < N; ++i) {
        cin >> plain[i];
    }

    for (int j = 0; j < M; ++j) {
        bool valid = true;
        
        for (int s = 0; s < N; ++s) {
            
            for (int p = 0; p < N; ++p) {
                
                if (spotty[s][j] == plain[p][j]) {
                    valid = false;
                    break;
                }
            }
        }
        
        if (valid) {
            ++ans;
        }
        
    }

    cout << ans;

    return 0;
}