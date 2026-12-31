import sys


def main():
    if len(sys.argv) != 2:
        sys.exit("Too few or too many command-line arguments")
    if not sys.argv[1].endswith(".py"):
        sys.exit("Not a Python file")

    try:
        with open(sys.argv[1], encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        sys.exit("File does not exist")

    count = sum(1 for line in lines if line.strip() and not line.lstrip().startswith("#"))
    print(count)


if __name__ == "__main__":
    main()
