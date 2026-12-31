def main():
    plate = input("Plate: ")
    print("Valid" if is_valid(plate) else "Invalid")


def is_valid(s):
    if not 2 <= len(s) <= 6:
        return False
    if not s[:2].isalpha():
        return False
    if not s.isalnum():
        return False

    digit_started = False
    for char in s:
        if char.isdigit():
            if not digit_started and char == "0":
                return False
            digit_started = True
        elif digit_started:
            return False
    return True


if __name__ == "__main__":
    main()
