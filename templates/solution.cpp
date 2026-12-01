// Advent of Code {year} day {day}: https://adventofcode.com/{year}/day/{day}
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
    if (!in) { cerr << "cannot open input\n"; return 1; }
    auto lines = parse(in);
    cout << "part 1: " << part1(lines) << "\n";
    cout << "part 2: " << part2(lines) << "\n";
}
