# Advent of Code 2026

This year, I will be participating in [Advent of Code 2026](https://adventofcode.com/), daily programming challenges throughout December. I have self-imposed goals to attempt each day's challenge within a one-hour time limit and documenting my approach, problem-solving process, and results.

| Day | Challenge | Part 1 | Part 2 |
| :--- | --- | :---: | :---: |
| 1 | [Dusty Shed](https://adventofcode.com/2026/day/1) | ✅ | ✅ |
| 2 | [Fulminating Farmland](https://adventofcode.com/2026/day/2) | ✅ | ✅ |
| 3 | [Foggy Forest](https://adventofcode.com/2026/day/3) | ✅ | ❌ |
| 4 | [Perilous Pier](https://adventofcode.com/2026/day/4) | ✅ | ✅ |
| 5 | [Rhythmic Factory](https://adventofcode.com/2026/day/5) | ✅ | ✅ |
| 6 | [Obscured Airfield](https://adventofcode.com/2026/day/6) | ✅ | ❌ |
| 7 | [Lava Flows](https://adventofcode.com/2026/day/7) | ✅ | ❌ |
| 8 | [Word Pass](https://adventofcode.com/2026/day/8) | ✅ | ✅ |
| 9 | [Peaceful Parlor](https://adventofcode.com/2026/day/9) | ❌ | ❌ |

## Running Solutions

Use `aoc.py` to execute challenge solutions from the project root.

```bash
python aoc.py <folder> <part>
```

**Arguments:**
- `folder`: Challenge directory (e.g. `day-1`).
- `part`: Solution to execute (`p1`, `p2`, or `all`).

**Examples:**

```bash
# Run Day 1, Part 1
python aoc.py day-1 p1

# Run Day 1, Part 2
python aoc.py day-1 p2

# Run both parts
python aoc.py day-1 all
```

The script automatically discovers Python scripts ending in `_p1.py` or `_p2.py` within the specified directory. Each solution uses the directory's `input.txt` file.