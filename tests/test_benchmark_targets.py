import importlib.util
import sys
from pathlib import Path
from types import SimpleNamespace

from isoduration import parse_duration as isoduration_parse_duration


def test_benchmarks_use_matching_parsers(monkeypatch):
    def fake_isodate_parse_duration(value):
        return value

    monkeypatch.setitem(
        sys.modules,
        "isodate",
        SimpleNamespace(parse_duration=fake_isodate_parse_duration),
    )

    benchmark_path = str(Path(__file__).with_name("test_benchmark.py"))
    spec = importlib.util.spec_from_file_location("_test_benchmark", benchmark_path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    called = []

    def fake_benchmark(func, *args, **kwargs):
        called.append((func, args, kwargs))

    module.test_isoduration(fake_benchmark)
    module.test_isodate(fake_benchmark)

    assert called[0][0] is isoduration_parse_duration
    assert called[1][0] is fake_isodate_parse_duration
