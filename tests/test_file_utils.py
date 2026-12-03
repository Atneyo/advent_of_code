from utils import read_file


def test_read_file_returns_complete_text(tmp_path):
    input_file = tmp_path / "input.txt"
    input_file.write_text("first line\nsecond line\n", encoding="utf-8")

    assert read_file(input_file) == "first line\nsecond line\n"
