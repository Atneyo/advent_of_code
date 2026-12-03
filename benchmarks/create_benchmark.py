import argparse
import importlib.util
from pathlib import Path
import sys
import timeit
from typing import Callable
from tabulate import tabulate

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from utils import read_file

BENCHS_DIR = Path(__file__).resolve().parent


def positive_int(value: str) -> int:
    """Parse a positive integer argument."""
    try:
        number = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("must be an integer") from error
    if number < 1:
        raise argparse.ArgumentTypeError("must be greater than zero")
    return number


def load_day_module(year: int, day: int):
    """Load solution.py and the contents of input.txt if both exist."""
    day_dir = PROJECT_ROOT / str(year) / f"day{day}"
    solution_path = day_dir / "solution.py"
    input_path = day_dir / "input.txt"

    if not solution_path.exists() or not input_path.exists():
        return None, None

    spec = importlib.util.spec_from_file_location(
        f"aoc_{year}_{day}", solution_path
    )
    if spec is None or spec.loader is None:
        return None, None

    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module, read_file(input_path)


def measure_function(
    func: Callable[[str], object], input_data: str, number: int = 20
) -> float:
    """Return the average execution time in seconds."""
    if number < 1:
        raise ValueError("number must be greater than zero")
    timer = timeit.Timer(lambda: func(input_data))
    return timer.timeit(number=number) / number


def format_duration(mean_time_sec: float) -> str:
    """Format an execution time using a readable unit."""
    if mean_time_sec < 1e-3:
        return f"{mean_time_sec * 1e6:.2f} µs"
    if mean_time_sec < 1:
        return f"{mean_time_sec * 1e3:.2f} ms"
    return f"{mean_time_sec:.2f} s"


def bench_function(
    func: Callable[[str], object], input_data: str, number: int = 20
) -> str:
    """Measure average function execution time and format it cleanly."""
    return format_duration(measure_function(func, input_data, number))


def benchmark_day(
    year: int, day: int, part: int | None = None, number: int = 20
) -> dict[int, float]:
    """Return selected part timings in seconds without writing a report."""
    if day < 1:
        raise ValueError("day must be greater than zero")
    if part not in (None, 1, 2):
        raise ValueError("part must be 1, 2, or None for both parts")
    if number < 1:
        raise ValueError("number must be greater than zero")

    module, input_data = load_day_module(year, day)
    if module is None:
        raise FileNotFoundError(
            f"No solution.py and input.txt found for {year}/day{day}"
        )

    parts = (part,) if part is not None else (1, 2)
    results = {}
    for selected_part in parts:
        func = getattr(module, f"part{selected_part}", None)
        if not callable(func):
            raise ValueError(
                f"Part {selected_part} is not implemented for {year}/day{day}"
            )
        results[selected_part] = measure_function(func, input_data, number)
    return results


def generate_year_benchmark_report(year: int, number: int = 20) -> Path:
    """Generate bench_{year}.txt file with benchmark for all days of the selected year."""
    if number < 1:
        raise ValueError("number must be greater than zero")
    table_data = []

    print(f"Generating benchmark report for year {year}...")

    # Go through the 25 days of AOC
    for day in range(1, 26):
        module, input_data = load_day_module(year, day)

        if module is None:
            continue  # Day not implemented

        p1_time = "N/A"
        p2_time = "N/A"

        if hasattr(module, "part1"):
            p1_time = bench_function(module.part1, input_data, number)

        if hasattr(module, "part2"):
            p2_time = bench_function(module.part2, input_data, number)

        table_data.append([f"Day {day:02d}", p1_time, p2_time])

    # Generating formatted table
    headers = ["Day", "Part 1", "Part 2"]
    report_table = tabulate(table_data, headers=headers, tablefmt="github")

    # Write table in bench file
    output_file = BENCHS_DIR / f"bench_{year}.txt"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(f"=== AoC {year} - Performance Report ===\n\n")
        f.write(report_table)
        f.write("\n")

    print(f"Report saved to: {output_file}")
    return output_file


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Benchmark an AoC day or generate a yearly report."
    )
    parser.add_argument(
        "year",
        type=int,
        nargs="?",
        default=2025,
        help="The year to benchmark (default: 2025)",
    )
    parser.add_argument(
        "-d",
        "--day",
        type=positive_int,
        help="Benchmark one day instead of generating a yearly report",
    )
    parser.add_argument(
        "-p",
        "--part",
        choices=("all", "1", "2"),
        default="all",
        help="Part to benchmark when --day is set (default: both parts)",
    )
    parser.add_argument(
        "-n",
        "--number",
        type=positive_int,
        default=20,
        help="Number of executions per part (default: 20)",
    )

    args = parser.parse_args()
    if args.day is not None:
        results = benchmark_day(
            args.year,
            args.day,
            part=None if args.part == "all" else int(args.part),
            number=args.number,
        )
        print(
            f"AoC {args.year} Day {args.day:02d} "
            f"(average of {args.number} runs per part)"
        )
        for part, duration in results.items():
            print(f"Part {part}: {format_duration(duration)}")
    else:
        if args.part != "all":
            parser.error("--part can only be used with --day")
        generate_year_benchmark_report(args.year, number=args.number)