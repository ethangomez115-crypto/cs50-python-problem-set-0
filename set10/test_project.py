"""Starter tests for the Personal Study Log.

Run from the set10 folder with: python -m pytest
Add more tests as you develop your own project.
"""

from pathlib import Path

import project


def test_add_session_writes_record(tmp_path, monkeypatch):
    data_file = tmp_path / "study_log.txt"
    monkeypatch.setattr(project, "DATA_FILE", data_file)

    project.add_session("Python", 25)

    assert data_file.read_text(encoding="utf-8") == "Python|25\n"


def test_add_two_sessions_appends(tmp_path, monkeypatch):
    data_file = tmp_path / "study_log.txt"
    monkeypatch.setattr(project, "DATA_FILE", data_file)

    project.add_session("Python", 25)
    project.add_session("Math", 30)

    assert data_file.read_text(encoding="utf-8") == "Python|25\nMath|30\n"
