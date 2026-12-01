// Advent of Code 2025 day 1: https://adventofcode.com/2025/day/1
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

vector<string> parse(istream& in) {
    vector<string> lines;
    for (string s; getline(in, s);) lines.push_back(s);
    return lines;
}

ll part1(const vector<string>& lines) {
    int position = 50;
    ll count_zeros = 0;

    for (const string& line : lines ){
        if (line.empty()) continue;
        int current_distance = stoi(line.substr(1)) % 100;
        if (line[0] == 'R') position = (position + current_distance)%100;
        else position = (position - current_distance + 100)%100;
        if (position == 0) count_zeros++;
    }
    return count_zeros;
}

ll part2(const vector<string>& lines) {
    int position = 50;
    ll count_zeros = 0;

    for(const string& line : lines ){
        if (line.empty()) continue;
        int current_distance = stoi(line.substr(1));
        if(line[0] == 'R'){
            count_zeros += (position + current_distance) / 100;
            position = (position + current_distance)%100;
        }else {
            if (position == 0) count_zeros += current_distance / 100;
            else if (current_distance >= position) count_zeros += (current_distance - position)/100 + 1;
            position = ((position - current_distance)%100 + 100)%100;
        }
    }
    return count_zeros;
}

int main(int argc, char** argv) {
    // aoc.py passes the full path; default is input.txt in the current dir.
    ifstream in(argc > 1 ? argv[1] : "input.txt");
    if (!in) { cerr << "cannot open input\n"; return 1; }
    auto lines = parse(in);
    cout << "part 1: " << part1(lines) << "\n";
    cout << "part 2: " << part2(lines) << "\n";
}
