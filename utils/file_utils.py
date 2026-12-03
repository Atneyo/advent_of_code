from pathlib import Path


def read_file(path: str | Path) -> str:
    """Read a text file and return its complete contents."""
    return Path(path).read_text(encoding="utf-8")
