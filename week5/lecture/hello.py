def main():
    name = input("What's your name? ")
    print(hello(name))


def hello(to="world"):
    # Avoid side effect by changing "print" to "return"
    return f"hello, {to}"


if __name__ == "__main__":
    main()
