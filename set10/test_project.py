"""Tests for the Personal Study Log final project."""

import pytest
import project


def test_add_session_writes_header_and_record(tmp_path, monkeypatch):
    data_file = tmp_path / "study_log.csv"
    monkeypatch.setattr(project, "DATA_FILE", data_file)

    project.add_session("Python", 25, "Functions", "2026-12-31")

    assert data_file.read_text(encoding="utf-8") == (
        "date,subject,minutes,notes\n"
        "2026-12-31,Python,25,Functions\n"
    )


def test_add_two_sessions_appends(tmp_path, monkeypatch):
    data_file = tmp_path / "study_log.csv"
    monkeypatch.setattr(project, "DATA_FILE", data_file)

    project.add_session("Python", 25, session_date="2026-12-30")
    project.add_session("Math", 30, session_date="2026-12-31")

    sessions = project.read_sessions()
    assert len(sessions) == 2
    assert project.total_minutes(sessions) == 55


@pytest.mark.parametrize(
    ("subject", "minutes", "session_date"),
    [
        ("", 20, "2026-12-31"),
        ("Math", 0, "2026-12-31"),
        ("Math", -5, "2026-12-31"),
        ("Math", 20, "31-12-2026"),
    ],
)
def test_add_session_rejects_invalid_data(tmp_path, monkeypatch, subject, minutes, session_date):
    monkeypatch.setattr(project, "DATA_FILE", tmp_path / "study_log.csv")
    with pytest.raises(ValueError):
        project.add_session(subject, minutes, session_date=session_date)


def test_show_sessions_prints_summary(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(project, "DATA_FILE", tmp_path / "study_log.csv")
    project.add_session("Science", 40, session_date="2026-12-31")

    project.show_sessions()

    output = capsys.readouterr().out
    assert "Science" in output
    assert "Total: 40 minutes" in output


def test_read_sessions_returns_empty_when_file_missing(tmp_path, monkeypatch):
    monkeypatch.setattr(project, "DATA_FILE", tmp_path / "missing.csv")
    assert project.read_sessions() == []


def test_total_minutes_empty():
    assert project.total_minutes([]) == 0
