// Advent of Code 2026 day 1: https://adventofcode.com/2026/day/1
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<string> parse(istream& in) {
    vector<string> lines;
    for (string s; getline(in, s);) lines.push_back(s);
    return lines;
}

ll part1(const vector<string>& lines) {
    return 0;
}

ll part2(const vector<string>& lines) {
    return 0;
}

int main(int argc, char** argv) {
    // aoc.py passes the full path; default is input.txt in the current dir.
    ifstream in(argc > 1 ? argv[1] : "input.txt");
    
    unordered_map<ll, int> count;
    for (ll id; in >> id;) count[id]++;

    using P = pair<int, ll>;
    priority_queue<P, vector<P>, greater<P>> top;

    for (auto& [id, c] : count) {
        top.push({c, id});  if (top.size() > 3) top.pop();
    }

    ll product_p1 = 1;

    while (!top.empty()){
        product_p1 *= top.top().second;
        top.pop();
    }

    cout << "product part 1: " << product_p1 << "\n";
}
