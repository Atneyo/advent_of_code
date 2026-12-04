import scripts.init_day as init_day


def test_initialize_day_creates_files_from_template(tmp_path, monkeypatch):
    template_dir = tmp_path / "templates"
    template_dir.mkdir()
    template = template_dir / "solution.py"
    template.write_text("solution template", encoding="utf-8")
    monkeypatch.setattr(init_day, "PROJECT_ROOT", tmp_path)

    assert init_day.initialize_day(2026, 4) is True

    day_dir = tmp_path / "2026" / "day4"
    assert (day_dir / "input.txt").read_text(encoding="utf-8") == ""
    assert (day_dir / "sample.txt").read_text(encoding="utf-8") == ""
    assert (day_dir / "solution.py").read_text(encoding="utf-8") == "solution template"


def test_existing_day_is_left_unchanged_without_downloading(tmp_path, monkeypatch):
    day_dir = tmp_path / "2026" / "day4"
    day_dir.mkdir(parents=True)
    existing_file = day_dir / "input.txt"
    existing_file.write_text("keep this", encoding="utf-8")
    monkeypatch.setattr(init_day, "PROJECT_ROOT", tmp_path)

    assert init_day.initialize_day(2026, 4) is False
    assert existing_file.read_text(encoding="utf-8") == "keep this"
    assert sorted(path.name for path in day_dir.iterdir()) == ["input.txt"]
