import csv
import sys


def main():
    if len(sys.argv) != 3:
        sys.exit("Too few or too many command-line arguments")

    try:
        with open(sys.argv[1], newline="", encoding="utf-8") as source:
            reader = csv.DictReader(source)
            with open(sys.argv[2], "w", newline="", encoding="utf-8") as destination:
                writer = csv.DictWriter(destination, fieldnames=["first", "last", "house"])
                writer.writeheader()
                for row in reader:
                    try:
                        last, first = row["name"].split(",", maxsplit=1)
                        writer.writerow(
                            {"first": first.strip(), "last": last.strip(), "house": row["house"]}
                        )
                    except (KeyError, ValueError):
                        continue
    except FileNotFoundError:
        sys.exit(f"Could not read {sys.argv[1]}")


if __name__ == "__main__":
    main()
