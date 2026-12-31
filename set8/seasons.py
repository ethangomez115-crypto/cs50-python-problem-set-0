from datetime import date
import inflect
import sys


def main():
    birth = input("Date of Birth: ").strip()
    try:
        birthday = date.fromisoformat(birth)
        days = (date.today() - birthday).days
        if days < 0:
            raise ValueError
    except ValueError:
        sys.exit("Invalid date")

    minutes = days * 24 * 60
    words = inflect.engine().number_to_words(minutes, andword="")
    print(words.capitalize() + " minutes")


if __name__ == "__main__":
    main()
