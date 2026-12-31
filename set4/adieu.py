import inflect


def main():
    names = []
    while True:
        try:
            names.append(input("Name: ").strip())
        except EOFError:
            break
    print()
    if names:
        p = inflect.engine()
        print("Adieu, adieu, to " + p.join(names))


if __name__ == "__main__":
    main()
