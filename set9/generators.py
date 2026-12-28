"""Week 9 practice: iterators and generators.

Run: python generators.py
"""


def count_up_to(limit: int):
    """Yield integers from 1 through limit."""
    number = 1
    while number <= limit:
        yield number
        number += 1


def main() -> None:
    for value in count_up_to(5):
        print(value)


if __name__ == "__main__":
    main()
