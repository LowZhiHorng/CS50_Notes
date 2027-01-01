import re

locations = {"+1": "United States and Canada", "+62": "Indonesia", "+505": "Nicaragua"}

def main():
    # Case 1
    # Capturing value (country code)
    pattern = r"^(\+\d{1,3}) \d{3}-\d{3}-\d{4}$"
    number = input("Number: ")

    match = re.search(pattern, number)
    if match:
        country_code = match.group(1)
        print(locations[country_code])
    else:
        print("Invalid")

    # Case 2
    # M
    pattern = r"^(?P<country_code>\+\d{1,3}) \d{3}-\d{3}-\d{4}$"
    number = input("Number: ")

    match = re.search(pattern, number)
    if match:
        country_code = match.group("country_code")
        print(locations[country_code])
    else:
        print("Invalid")


if __name__ == "__main__":
    main()
