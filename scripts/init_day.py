import argparse
from pathlib import Path
import shutil
import tempfile


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def initialize_day(year: int, day: int) -> bool:
    """Create a day's files. Return False without changes if the day exists."""
    if year < 2015:
        raise ValueError("year must be 2015 or later")
    if not 1 <= day <= 25:
        raise ValueError("day must be between 1 and 25")

    year_dir = PROJECT_ROOT / str(year)
    day_dir = year_dir / f"day{day}"
    if day_dir.exists():
        return False

    template_path = PROJECT_ROOT / "templates" / "solution.py"
    template = template_path.read_bytes()

    year_dir.mkdir(parents=True, exist_ok=True)
    staging_dir = Path(tempfile.mkdtemp(prefix=f".day{day}-", dir=year_dir))
    try:
        (staging_dir / "input.txt").write_text("", encoding="utf-8")
        (staging_dir / "sample.txt").write_text("", encoding="utf-8")
        (staging_dir / "solution.py").write_bytes(template)
        staging_dir.rename(day_dir)
    finally:
        if staging_dir.exists():
            shutil.rmtree(staging_dir)
    return True


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Initialize a new Advent of Code day."
    )
    parser.add_argument("year", type=int, help="Puzzle year (for example 2025)")
    parser.add_argument("day", type=int, help="Puzzle day (1-25)")
    args = parser.parse_args()

    try:
        created = initialize_day(args.year, args.day)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    day_dir = PROJECT_ROOT / str(args.year) / f"day{args.day}"
    if created:
        print(f"Initialized {args.year}/day{args.day} at {day_dir}")
    else:
        print(f"{args.year}/day{args.day} already exists; no files were changed.")


if __name__ == "__main__":
    main()
