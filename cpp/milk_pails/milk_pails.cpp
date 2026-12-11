// https://usaco.org/index.php?page=viewproblem2&cpid=615 // 
#include<iostream>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    freopen("pails.in", "r", stdin);
    freopen("pails.out", "w", stdout);

    int X, Y, M;
    cin >> X >> Y >> M;
    int ans = 0;

    for(int i = 0; i <= M / X; ++i) {
        for (int j = 0; j <= M / Y; ++j){   
            int current = i * X + j * Y;
            if (current <= M) {
                ans = max(ans, current);
            }
        }
    }
    
    cout << ans << '\n';

    return 0;
}