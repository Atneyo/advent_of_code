import pytest

import scripts.init_day as init_day


class FakeResponse:
    def __init__(self, content: str) -> None:
        self._content = content.encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        return False

    def read(self) -> bytes:
        return self._content


def test_initialize_day_creates_files_from_template(tmp_path, monkeypatch):
    template_dir = tmp_path / "templates"
    template_dir.mkdir()
    template = template_dir / "solution.py"
    template.write_text("# Day X: \nsolution template", encoding="utf-8")
    monkeypatch.setattr(init_day, "PROJECT_ROOT", tmp_path)
    monkeypatch.setattr(
        init_day,
        "urlopen",
        lambda *args, **kwargs: FakeResponse(
            "<html><h2>--- Day 4: <em>Title</em> Here ---</h2></html>"
        ),
    )

    assert init_day.initialize_day(2026, 4) is True

    day_dir = tmp_path / "2026" / "day4"
    assert (day_dir / "input.txt").read_text(encoding="utf-8") == ""
    assert (day_dir / "sample.txt").read_text(encoding="utf-8") == ""
    assert (day_dir / "solution.py").read_text(encoding="utf-8") == (
        "# Day 4: Title Here \nsolution template"
    )


def test_existing_day_is_left_unchanged_without_fetching_title(tmp_path, monkeypatch):
    day_dir = tmp_path / "2026" / "day4"
    day_dir.mkdir(parents=True)
    existing_file = day_dir / "input.txt"
    existing_file.write_text("keep this", encoding="utf-8")
    monkeypatch.setattr(init_day, "PROJECT_ROOT", tmp_path)

    def fail_if_called(*args, **kwargs):
        pytest.fail("Existing day must not fetch its title")

    monkeypatch.setattr(init_day, "fetch_day_title", fail_if_called)

    assert init_day.initialize_day(2026, 4) is False
    assert existing_file.read_text(encoding="utf-8") == "keep this"
    assert sorted(path.name for path in day_dir.iterdir()) == ["input.txt"]


def test_day_without_public_title_does_not_create_directory(tmp_path, monkeypatch):
    template_dir = tmp_path / "templates"
    template_dir.mkdir()
    (template_dir / "solution.py").write_text("# Day X:", encoding="utf-8")
    monkeypatch.setattr(init_day, "PROJECT_ROOT", tmp_path)
    monkeypatch.setattr(
        init_day,
        "urlopen",
        lambda *args, **kwargs: FakeResponse("<html><h2>Not released</h2></html>"),
    )

    with pytest.raises(ValueError, match="Could not find the title"):
        init_day.initialize_day(2026, 4)

    assert not (tmp_path / "2026" / "day4").exists()
