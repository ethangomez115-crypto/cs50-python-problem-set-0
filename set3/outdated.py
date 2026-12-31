MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]


def main():
    while True:
        date = input("Date: ").strip()
        try:
            month, day, year = parse_date(date)
            print(f"{year:04}-{month:02}-{day:02}")
            break
        except ValueError:
            continue


def parse_date(date):
    if "/" in date:
        parts = date.split("/")
        if len(parts) != 3:
            raise ValueError
        month, day, year = map(int, parts)
    else:
        if "," not in date:
            raise ValueError
        month_text, year_text = date.split(",", maxsplit=1)
        parts = month_text.split()
        if len(parts) != 2 or parts[0] not in MONTHS:
            raise ValueError
        month = MONTHS.index(parts[0]) + 1
        day = int(parts[1])
        year = int(year_text.strip())

    if not 1 <= month <= 12 or not 1 <= day <= 31 or year < 1:
        raise ValueError
    return month, day, year


if __name__ == "__main__":
    main()
