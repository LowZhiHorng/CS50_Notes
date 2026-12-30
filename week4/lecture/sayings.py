# Creating own library
def main():
    hello("world")
    goodbye("world")


def hello(name):
    print(f"Hello, {name}")


def goodbye(name):
    print(f"Goodbye, {name}")


# Creating conditionals which only run main() when in this files, not when functions being called by other files
if __name__ == "__main__":
    main()
