"""Week 9 practice: reading command-line arguments with argparse.

Run:
    python argparse_demo.py Ethan
    python argparse_demo.py Ethan --greeting Hello
"""

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="Print a greeting.")
    parser.add_argument("name", help="the person to greet")
    parser.add_argument(
        "--greeting",
        default="Hi",
        help="greeting word (default: Hi)",
    )
    args = parser.parse_args()

    print(f"{args.greeting}, {args.name}!")


if __name__ == "__main__":
    main()
