// https://usaco.org/index.php?page=viewproblem2&cpid=963 //

#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    freopen("gymnastics.in", "r", stdin);
    freopen("gymnastics.out", "w", stdout);

    int K, N;
    cin >> K >> N;

    int cows[15][25];
    int ans = 0;

    for (int s = 0; s < K; ++s) {
        for (int pos = 0; pos < N; ++pos){
            cin >> cows[s][pos];
        }
    }

    for (int A = 1; A <= N; ++A) {
    for (int B = 1; B <= N; ++B) {
        if (A == B) continue;

        bool consistent = true;
        for (int s = 0; s < K; ++s) {
            int posA = -1, posB = -1;

            for (int i = 0; i < N; ++i) {
                if (cows[s][i] == A) {
                    posA = i;
                }
                if (cows[s][i] == B) {
                    posB = i;
                }
            }

            if (posA > posB) {
                consistent = false;
                break;
            }
        }

        if (consistent) {
            ++ans;
        }
    }
}

    cout << ans;

    return 0;
}