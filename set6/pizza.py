import csv
import sys
from tabulate import tabulate


def main():
    if len(sys.argv) != 2:
        sys.exit("Too few or too many command-line arguments")
    if not sys.argv[1].lower().endswith(".csv"):
        sys.exit("Not a CSV file")

    try:
        with open(sys.argv[1], newline="", encoding="utf-8") as file:
            rows = list(csv.DictReader(file))
    except FileNotFoundError:
        sys.exit("File does not exist")

    print(tabulate(rows, headers="keys", tablefmt="grid"))


if __name__ == "__main__":
    main()
