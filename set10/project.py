"""CS50P Final Project starter: Personal Study Log.

This is a learning scaffold, not a completed or submitted final project.
Customize the idea, implementation, and documentation yourself.
Run: python project.py
"""

from pathlib import Path

DATA_FILE = Path("study_log.txt")


def add_session(subject: str, minutes: int) -> None:
    """Save one study session to the text file."""
    # TODO: Validate the subject and minutes before saving.
    with DATA_FILE.open("a", encoding="utf-8") as file:
        file.write(f"{subject.strip()}|{minutes}\n")


def show_sessions() -> None:
    """Display all saved study sessions."""
    if not DATA_FILE.exists():
        print("No study sessions saved yet.")
        return

    with DATA_FILE.open(encoding="utf-8") as file:
        for line in file:
            subject, minutes = line.rstrip("\n").split("|", maxsplit=1)
            print(f"{subject}: {minutes} minutes")


def main() -> None:
    """Run the study-log menu."""
    while True:
        print("\nPersonal Study Log")
        print("1. Add a study session")
        print("2. View study sessions")
        print("3. Exit")

        choice = input("Choose 1, 2, or 3: ").strip()

        if choice == "1":
            subject = input("Subject: ").strip()
            try:
                minutes = int(input("Minutes studied: "))
            except ValueError:
                print("Please enter minutes as a whole number.")
                continue
            add_session(subject, minutes)
            print("Session saved.")
        elif choice == "2":
            show_sessions()
        elif choice == "3":
            break
        else:
            print("Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
