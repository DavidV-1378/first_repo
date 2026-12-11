// https://usaco.org/index.php?page=viewproblem2&cpid=1060 //

#include <iostream>
#include <vector>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    int average = 0;
    int ans = 0;

    cin >> N;
    vector<int> petals(N);

    for (int i = 0; i < N; ++i) {
        cin >> petals[i];
    }

    for (int l = 0; l < N; ++l) {
        
        for (int r = l; r < N; ++r) {
            int count = r - l + 1;
            int total = 0;
            
            for (int k = l; k <= r; ++k) {
                total += petals[k];
            } if (total % count == 0) {
                average = total / count;
            

            bool found = false;
            
            for (int k = l; k <= r; ++k) {
                if (petals[k] == average) {
                    found = true;
                    break;
                }
            }
                
            if (found == true) {
                    ++ans;
                }
            }
        }
    }

    cout << ans;

    return 0;
}