import re


def main():
    print(convert(input("Hours: ")))


def convert(s):
    pattern = r"^([1-9]|1[0-2])(?::([0-5]\d))? (AM|PM) to ([1-9]|1[0-2])(?::([0-5]\d))? (AM|PM)$"
    match = re.fullmatch(pattern, s)
    if not match:
        raise ValueError

    h1, m1, ap1, h2, m2, ap2 = match.groups()
    start = _to_24_hour(int(h1), int(m1 or 0), ap1)
    end = _to_24_hour(int(h2), int(m2 or 0), ap2)
    return f"{start[0]:02}:{start[1]:02} to {end[0]:02}:{end[1]:02}"


def _to_24_hour(hour, minute, period):
    hour %= 12
    if period == "PM":
        hour += 12
    return hour, minute


if __name__ == "__main__":
    main()
