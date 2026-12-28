def main():
    expression = input("Expression: ").split()

    x = float(expression[0])
    operator = expression[1]
    z = float(expression[2])

    if operator == "+":
        result = x + z
    elif operator == "-":
        result = x - z
    elif operator == "*":
        result = x * z
    elif operator == "/":
        result = x / z

    print(f"{result:.1f}")


if __name__ == "__main__":
    main()
