// https://usaco.org/index.php?page=viewproblem2&cpid=639 //

#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    freopen("diamond.in", "r", stdin);
    freopen("diamond.out", "w", stdout);

    int N, K;
    cin >> N >> K;
    vector<int> diamonds(N);
    int ans = 0;

    for (int i = 0; i < N; ++i) {
        cin >> diamonds[i];
    }

    for (int i = 0; i < N; ++i) {
        int count = 0;
        for (int j = 0; j < N; ++j) {
            if (diamonds[j] >= diamonds[i] && diamonds[j] <= diamonds[i] + K){
                ++count;
            }
        }
        ans = max(ans, count);
    }

    cout << ans << '\n';

    return 0;
}