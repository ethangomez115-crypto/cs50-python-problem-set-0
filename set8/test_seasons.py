from datetime import date
import pytest
import seasons


def run_for_date(monkeypatch, birth_date, today):
    class MockDate(date):
        @classmethod
        def today(cls):
            return date.fromisoformat(today)

    monkeypatch.setattr(seasons, "date", MockDate)
    monkeypatch.setattr("builtins.input", lambda prompt="": birth_date)
    seasons.main()


def test_one_year(monkeypatch, capsys):
    run_for_date(monkeypatch, "1999-01-01", "2000-01-01")
    assert capsys.readouterr().out.strip() == "Five hundred twenty-five thousand, six hundred minutes"


def test_two_years(monkeypatch, capsys):
    run_for_date(monkeypatch, "2001-01-01", "2003-01-01")
    assert capsys.readouterr().out.strip() == "One million, fifty-one thousand, two hundred minutes"


def test_leap_year(monkeypatch, capsys):
    run_for_date(monkeypatch, "1995-01-01", "2000-01-01")
    assert capsys.readouterr().out.strip() == "Two million, six hundred twenty-nine thousand, four hundred forty minutes"


def test_invalid_date(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt="": "February 6th, 1998")
    with pytest.raises(SystemExit):
        seasons.main()
