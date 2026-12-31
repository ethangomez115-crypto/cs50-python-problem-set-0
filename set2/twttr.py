def main():
    text = input("Input: ")
    print(f"Output: {shorten(text)}")


def shorten(word):
    return "".join(char for char in word if char.lower() not in "aeiou")


if __name__ == "__main__":
    main()
