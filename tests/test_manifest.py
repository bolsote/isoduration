from pathlib import Path

import pytest


def test_manifest_includes_tests(monkeypatch):
    repo_root = Path(__file__).resolve().parents[1]
    monkeypatch.chdir(str(repo_root))

    try:
        from setuptools._distutils.filelist import FileList
    except ImportError:
        try:
            from distutils.filelist import FileList
        except ImportError:
            pytest.skip("setuptools or distutils is required")

    file_list = FileList()
    manifest = (repo_root / "MANIFEST.in").read_text(encoding="utf-8")
    for line in manifest.splitlines():
        stripped = line.strip()
        if stripped and not stripped.startswith("#"):
            file_list.process_template_line(stripped)

    matched = {Path(path).as_posix() for path in file_list.files}
    assert "tests/test_duration.py" in matched
    assert "tests/test_parser.py" in matched
