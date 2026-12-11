#include <iostream>
#include <vector>
#include <utility>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(nullptr);

    int N;
    cin >> N;

    int min_liars = N;

    vector<pair<char, int>> clues(N);

    for (int i = 0; i < N; ++i) {
        cin >> clues[i].first >> clues[i].second;
    }
    
    for (int j = 0; j < N; ++j) {
        int liars = 0;
        int x = clues[j].second;
        
        for (int i = 0; i < N; ++i) {
            if (clues[i].first == 'G'){
                if (x < clues[i].second) {
                    ++liars;
                }
            }
            if (clues[i].first == 'L'){
                if (x > clues[i].second) {
                    ++liars;
                }
            }
        }
        if (liars < min_liars) {
            min_liars = liars;
        }
    }

    cout << min_liars;

    return 0;
}