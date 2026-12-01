# Advent of Code

My [Advent of Code](https://adventofcode.com) solutions in Python, one folder per day: `YEAR/dayNN/solution.py`.

## Setup (once)

1. Log in at https://adventofcode.com (GitHub login works).
2. Copy the `session` cookie: DevTools → Application → Cookies → adventofcode.com → `session`.
3. Save it outside the repo:
   ```sh
   mkdir -p ~/.config/aoc && chmod 700 ~/.config/aoc
   echo 'PASTE_COOKIE' > ~/.config/aoc/session && chmod 600 ~/.config/aoc/session
   ```
   The cookie lasts about a month. If downloads start returning 400 or 500, grab a new one.

## Daily loop

```sh
./aoc.py new 1            # make 2026/day01/ from the template and download input.txt
# paste the puzzle's example into 2026/day01/example.txt, then write part1()
./aoc.py run 1 -e         # check against the example
./aoc.py run 1            # run on the real input
./aoc.py submit 1 1 <ans> # earns the star (also fine to paste the answer on the site)
```

Puzzles unlock at midnight US Eastern, which is 10:30 IST.

Inputs are gitignored because AoC asks people not to share them. Each input is downloaded once and then cached.
