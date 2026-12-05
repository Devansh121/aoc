// Advent of Code 2026 day 2: https://adventofcode.com/2026/day/2
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<string> parse(istream& in) {
    vector<string> lines;
    for (string s; getline(in, s);) lines.push_back(s);
    return lines;
}

ll part1(const vector<string>& lines) {
    const string colours = "roygbv";
    int cur=0;
    ll total=0;

    for (const string& line: lines){
        for (char ch : line) {
        size_t c = colours.find(ch);    
        if (c == string::npos) continue;
        int steps = ((int)c - cur + 6) % 6;
        if (steps == 0) steps = 6;
        total += steps;
        cur = c;
        }
    }

    return total;
}

ll part2(const vector<string>& lines) {
    const string colours = "roygbv";
    ll cnt[6]={};
    
    for (const string& line : lines ){
        for (char ch : line ){
            size_t c = colours.find(ch);
            if (c != string::npos) cnt[c]++;
        }
    }
    
    const int order[6] = {0, 5, 4, 3, 2, 1};
    int prev = 0;
    ll total = 0;

    for (int c: order){
        if (cnt[c] == 0) continue;
        int first = (c - prev + 6) % 6;
        if (first == 0) first = 6;
        total += first + 6 * (cnt[c] - 1);
        prev = c;
    }

    return total;
}

int main(int argc, char** argv) {
    // aoc.py passes the full path; default is input.txt in the current dir.
    ifstream in(argc > 1 ? argv[1] : "input.txt");
    if (!in) { cerr << "cannot open input\n"; return 1; }
    auto lines = parse(in);
    cout << "part 1: " << part1(lines) << "\n";
    cout << "part 2: " << part2(lines) << "\n";
}
