#include <bits/stdc++.h>
using namespace std;
using ll = long long;
using P = pair<int, ll>;

unordered_map<ll, int> parse(istream& in) {
    unordered_map<ll, int> count;
    for (ll id; in >> id;) count[id]++;
    return count;
}

ll part1(const unordered_map<ll, int>& count) {
    priority_queue<P, vector<P>, greater<P>> top;
    for (auto& [id, c] : count) {
        top.push({c, id});
        if (top.size() > 3) top.pop();
    }
    ll product = 1;
    for (; !top.empty(); top.pop()) product *= top.top().second;
    return product;
}

ll part2(const unordered_map<ll, int>& count) {
    priority_queue<P> bottom;
    for (auto& [id, c] : count) {
        bottom.push({c, id});
        if (bottom.size() > 3) bottom.pop();
    }
    ll product = 1;
    for (; !bottom.empty(); bottom.pop()) product *= bottom.top().second;
    return product;
}

int main(int argc, char** argv) {
    ifstream in(argc > 1 ? argv[1] : "input.txt");
    if (!in) { cerr << "cannot open input\n"; return 1; }
    auto count = parse(in);
    cout << "part 1: " << part1(count) << "\n";
    cout << "part 2: " << part2(count) << "\n";
}
