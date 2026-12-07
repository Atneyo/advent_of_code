import argparse
from html.parser import HTMLParser
from pathlib import Path
import re
import shutil
import tempfile
from urllib.request import Request, urlopen


PROJECT_ROOT = Path(__file__).resolve().parents[1]
USER_AGENT = "Advent of Code day initializer"


class _HeadingParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.headings: list[str] = []
        self._in_h2 = False
        self._current_heading: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag == "h2":
            self._in_h2 = True
            self._current_heading = []

    def handle_endtag(self, tag: str) -> None:
        if tag == "h2" and self._in_h2:
            self.headings.append(" ".join(self._current_heading))
            self._in_h2 = False

    def handle_data(self, data: str) -> None:
        if self._in_h2:
            self._current_heading.append(data)


def fetch_day_title(year: int, day: int) -> str:
    """Fetch and return the puzzle title from its public Advent of Code page."""
    request = Request(
        f"https://adventofcode.com/{year}/day/{day}",
        headers={"User-Agent": USER_AGENT},
    )
    with urlopen(request, timeout=30) as response:
        page = response.read().decode("utf-8")

    parser = _HeadingParser()
    parser.feed(page)
    pattern = re.compile(rf"^\s*---\s*Day\s+{day}:\s*(.*?)\s*---\s*$")
    for heading in parser.headings:
        match = pattern.match(heading)
        if match:
            title = re.sub(r"\s+", " ", match.group(1)).strip()
            if title:
                return title
    raise ValueError(
        f"Could not find the title for day {day} on the Advent of Code page. "
        "The puzzle may not be available yet."
    )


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
    template = template_path.read_text(encoding="utf-8")
    marker = "# Day X:"
    if marker not in template:
        raise ValueError(f"Template does not contain the expected marker: {marker}")
    title = fetch_day_title(year, day)
    solution = template.replace(marker, f"# Day {day}: {title}", 1)

    year_dir.mkdir(parents=True, exist_ok=True)
    staging_dir = Path(tempfile.mkdtemp(prefix=f".day{day}-", dir=year_dir))
    try:
        (staging_dir / "input.txt").write_text("", encoding="utf-8")
        (staging_dir / "sample.txt").write_text("", encoding="utf-8")
        (staging_dir / "solution.py").write_text(solution, encoding="utf-8")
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
