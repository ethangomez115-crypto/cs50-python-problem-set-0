def main():
    name = input("camelCase: ")
    result = []
    for char in name:
        if char.isupper():
            result.append("_")
            result.append(char.lower())
        else:
            result.append(char)
    print("".join(result))


if __name__ == "__main__":
    main()
