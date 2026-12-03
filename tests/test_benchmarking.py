from types import SimpleNamespace

import benchmarks.create_benchmark as create_benchmark


def test_benchmark_day_passes_preloaded_text_to_solution(monkeypatch):
    received_data = []
    solution = SimpleNamespace(
        part1=lambda input_data: received_data.append(input_data)
    )
    monkeypatch.setattr(
        create_benchmark,
        "load_day_module",
        lambda year, day: (solution, "preloaded input"),
    )

    durations = create_benchmark.benchmark_day(2026, 3, part=1, number=3)

    assert durations[1] >= 0
    assert received_data == ["preloaded input"] * 3
