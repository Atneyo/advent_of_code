import argparse
import importlib.util
import sys
from pathlib import Path

from utils import read_file

BASE_DIR = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description="Run a solution of Advent of Code.")

    parser.add_argument("year", type=int, help="Year (ex: 2025)")
    parser.add_argument("day", type=int, help="Day (ex: 1)")
    parser.add_argument(
        "-d",
        "--dataset",
        choices=("all", "input", "sample"),
        default="all",
        help="Dataset to use (default: both sample and input)",
    )
    parser.add_argument(
        "-p",
        "--part",
        choices=("all", "1", "2"),
        default="all",
        help="Puzzle part to run (default: both parts)",
    )

    args = parser.parse_args()

    print(f"AOC - Year: {args.year} - Day: {args.day}")

    day_dir = BASE_DIR / str(args.year) / f"day{args.day}"
    solution_path = day_dir / "solution.py"
    if not solution_path.is_file():
        parser.error(f"No solution for this day: {solution_path} not found.")

    module_name = f"aoc_{args.year}_day_{args.day}"
    spec = importlib.util.spec_from_file_location(module_name, solution_path)
    if spec is None or spec.loader is None:
        parser.error(f"Could not load solution: {solution_path}")

    solution = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = solution
    spec.loader.exec_module(solution)

    datasets = ("sample", "input") if args.dataset == "all" else (args.dataset,)
    parts = ("1", "2") if args.part == "all" else (args.part,)
    input_data: dict[str, str] = {}

    for dataset in datasets:
        input_path = day_dir / f"{dataset}.txt"
        if not input_path.is_file():
            parser.error(f"{dataset.capitalize()} file not found: {input_path}")
        input_data[dataset] = read_file(input_path)

    for part in parts:
        solve = getattr(solution, f"part{part}")
        for dataset in datasets:
            print(f"Part {part} - {dataset}: {solve(input_data[dataset])}")

if __name__ == "__main__":
    main()