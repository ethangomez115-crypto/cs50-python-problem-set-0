import re


def main():
    ip = input("IPv4 Address: ")
    print(validate(ip))


def validate(ip):
    match = re.fullmatch(r"(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})", ip)
    if not match:
        return False
    parts = match.groups()
    for part in parts:
        if len(part) > 1 and part.startswith("0"):
            return False
        if not 0 <= int(part) <= 255:
            return False
    return True


if __name__ == "__main__":
    main()
