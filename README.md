# Advent of Code

This repository contains my solutions to [Advent of Code](https://adventofcode.com/) puzzles, along with the input files used to solve them.

The solutions are organized by year and day. Each day contains my personal input, the sample input, and a file solution with two functions: one for Part 1 and one for Part 2.

## Table of Contents

- [Requirements](#requirements)
- [Installation](#installation)
- [Project structure](#project-structure)
- [Initialize a day](#initialize-a-day)
- [Run a solution](#run-a-solution)
- [Run a day directly](#run-a-day-directly)
- [Benchmarks](#benchmarks)

## Requirements

- Python **3.10.11**
- `pip`

Python 3.10.11 is recommended to match the environment used to develop the solutions and benchmarks.

## Installation

From the repository root, create a virtual environment and install the dependencies:

```powershell
py -3.10 -m venv env
.\env\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell execution policies prevent activation, activate the environment temporarily with:

```powershell
.\env\Scripts\activate
```

The repository currently uses:

- `numpy`
- `tabulate`

## Project structure

```text
advent_of_code/
├── 2025/
│   └── day1/
│       ├── input.txt
│       ├── sample.txt
│       └── solution.py
├── benchmarks/
│   ├── bench_2025.txt
│   └── create_benchmark.py
├── scripts/
│   └── init_day.py
├── templates/
│   └── solution.py
├── utils/
│   ├── __init__.py
│   └── file_utils.py
├── main.py
├── requirements.txt
└── README.md
```

- `YYYY/` contains the solutions for a year.
- `YYYY/dayN/` contains the files for one day.
- `input.txt` contains the personal puzzle input.
- `sample.txt` contains the example provided in the puzzle statement.
- `solution.py` contains the two solution functions.
- `benchmarks/` contains the benchmark script and reports.
- `utils/file_utils.py` contains shared helpers for file-related operations.
- `templates/solution.py` is used as a template for creating a new solution.

## Initialize a day

Run the initializer from the repository root:

```powershell
python .\scripts\init_day.py 2026 4
```

The script fetches the puzzle title from its public Advent of Code page, then
creates empty `input.txt` and `sample.txt` files and a `solution.py` copied from
the template with its `Day X:` comment replaced by the actual day and title.
If that day's directory already exists, it exits without making a network
request or changing any files. The puzzle page must be available to fetch its
title.

## Run a solution

The main launcher requires two positional arguments:

```text
year  Year, for example 2025
day   Day, for example 1
```

Display the launcher help:

```powershell
python .\main.py -h
```

Run both parts against the sample and personal input for Day 8 of 2025:

```powershell
python .\main.py 2025 8
```

Choose a dataset with `--dataset` (`sample`, `input`, or `all`) and a part with
`--part` (`1`, `2`, or `all`). Both options default to `all`, preserving the
four-answer output:

```powershell
# Part 1 using the sample
python .\main.py 2025 8 --dataset sample --part 1

# Both parts using the personal input
python .\main.py 2025 8 --dataset input

# Part 2 using both the sample and personal input
python .\main.py 2025 8 --part 2
```

This command automatically searches for:

```text
2025/day8/solution.py
```

It imports the solution and calls its `part1` and/or `part2` functions with the
selected input file. If the solution or selected input file does not exist, the
launcher reports an error.

## Day solution format

A solution can also be run from the repository root:

```powershell
python .\2025\day8\solution.py
```

Each `solution.py` file should follow this interface:

```python
def part1(input_data: str) -> int:
    ...


def part2(input_data: str) -> int:
    ...
```

Both functions receive the complete contents of the input file as a string and usually return the answer for their corresponding part. The shared `utils.read_file(path)` helper reads a text file and returns that string.

## Benchmarks

The benchmark script reads the input once, outside the timed section, then measures the average execution time of `part1` and `part2`. Each function is executed 20 times by default using `timeit`.

### Benchmark report

Create a benchmark report for a year from the repository root:

```powershell
python .\benchmarks\create_benchmark.py 2026
```

Without a year, the script defaults to 2025:

```powershell
python .\benchmarks\create_benchmark.py
```

The report is saved to:

```text
benchmarks/bench_year.txt
```

For each implemented day containing a valid input, the script generates two measurements:

| Column | Description |
| --- | --- |
| `Day` | Day number |
| `Part 1` | Average time for Part 1 |
| `Part 2` | Average time for Part 2 |

Days without `solution.py`, `input.txt`, or an implemented function are ignored. Units are automatically displayed in microseconds (`µs`), milliseconds (`ms`), or seconds (`s`).

Reports are already available for 2025 and 2026:

- [benchmarks/bench_2025.txt](benchmarks/bench_2025.txt)
- [benchmarks/bench_2026.txt](benchmarks/bench_2026.txt)

### Day Benchmark

You can benchmark one day without writing a report. By default, both parts are
measured on `input.txt` and the result is printed; use `--part` to select one
part and `--number` to change the number of executions:

```powershell
# Both parts of Day 3, 20 runs per part
python .\benchmarks\create_benchmark.py 2026 --day 3

# Only Part 1, averaged over 100 runs
python .\benchmarks\create_benchmark.py 2026 --day 3 --part 1 --number 100
```

