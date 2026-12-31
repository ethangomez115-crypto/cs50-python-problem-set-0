"""Personal Study Log — CS50P final project.

Record study sessions, review them, and calculate total study time.
Run with: python project.py
"""

import csv
from datetime import date
from pathlib import Path

DATA_FILE = Path("study_log.csv")
FIELDS = ["date", "subject", "minutes", "notes"]


def add_session(subject: str, minutes: int, notes: str = "", session_date: str | None = None) -> None:
    """Validate and save one study session."""
    subject = subject.strip()
    if not subject:
        raise ValueError("Subject cannot be empty.")
    if isinstance(minutes, bool) or not isinstance(minutes, int) or minutes <= 0:
        raise ValueError("Minutes must be a positive whole number.")

    if session_date is None:
        session_date = date.today().isoformat()
    try:
        date.fromisoformat(session_date)
    except (TypeError, ValueError) as exc:
        raise ValueError("Date must use YYYY-MM-DD format.") from exc

    needs_header = not DATA_FILE.exists() or DATA_FILE.stat().st_size == 0
    with DATA_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if needs_header:
            writer.writeheader()
        writer.writerow(
            {
                "date": session_date,
                "subject": subject,
                "minutes": minutes,
                "notes": notes.strip(),
            }
        )


def read_sessions() -> list[dict[str, str]]:
    """Return all saved study sessions."""
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def total_minutes(sessions: list[dict[str, str]] | None = None) -> int:
    """Return the total number of minutes across saved sessions."""
    if sessions is None:
        sessions = read_sessions()
    return sum(int(session["minutes"]) for session in sessions)


def show_sessions() -> None:
    """Print saved sessions and the total study time."""
    sessions = read_sessions()
    if not sessions:
        print("No study sessions saved yet.")
        return

    for session in sessions:
        print(
            f'{session["date"]} | {session["subject"]} | '
            f'{session["minutes"]} minutes'
            + (f' | {session["notes"]}' if session["notes"] else "")
        )
    print(f"Total: {total_minutes(sessions)} minutes")


def main() -> None:
    """Run the interactive study-log menu."""
    while True:
        print("\nPersonal Study Log")
        print("1. Add a study session")
        print("2. View study sessions")
        print("3. Show total study time")
        print("4. Exit")
        choice = input("Choose 1, 2, 3, or 4: ").strip()

        if choice == "1":
            subject = input("Subject: ")
            try:
                minutes = int(input("Minutes studied: "))
                notes = input("Notes (optional): ")
                add_session(subject, minutes, notes)
            except ValueError as error:
                print(f"Could not save session: {error}")
            else:
                print("Session saved.")
        elif choice == "2":
            show_sessions()
        elif choice == "3":
            print(f"Total study time: {total_minutes()} minutes")
        elif choice == "4":
            print("Good luck with your studies!")
            break
        else:
            print("Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
