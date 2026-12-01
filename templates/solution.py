"""Advent of Code {year} day {day}: https://adventofcode.com/{year}/day/{day}"""
import sys
from pathlib import Path


def parse(text: str):
    return text.strip().splitlines()


def part1(data):
    return None


def part2(data):
    return None


if __name__ == "__main__":
    name = sys.argv[1] if len(sys.argv) > 1 else "input.txt"
    data = parse((Path(__file__).parent / name).read_text())
    print("part 1:", part1(data))
    print("part 2:", part2(data))
