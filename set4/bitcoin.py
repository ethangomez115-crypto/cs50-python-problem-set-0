import sys
import requests


def main():
    if len(sys.argv) != 2:
        sys.exit("Missing or invalid command-line argument")
    try:
        amount = float(sys.argv[1])
    except ValueError:
        sys.exit("Command-line argument is not a number")

    try:
        response = requests.get("https://api.coincap.io/v2/assets/bitcoin", timeout=10)
        response.raise_for_status()
        price = float(response.json()["data"]["priceUsd"])
    except (requests.RequestException, KeyError, TypeError, ValueError):
        sys.exit("Could not retrieve Bitcoin price")

    print(f"${amount * price:,.4f}")


if __name__ == "__main__":
    main()
