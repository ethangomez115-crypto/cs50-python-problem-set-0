import re


def main():
    text = input("Text: ")
    print(len(re.findall(r"\bum\b", text, flags=re.IGNORECASE)))


if __name__ == "__main__":
    main()
