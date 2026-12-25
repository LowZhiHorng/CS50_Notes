# Printing "" in ""
print("Hello, \"friend\"")

# Ask user for their name -- comment
name = input("What's your name? ")

# Say hello to user
# Way 1
print("Hello,", name)

# print(*objects, sep=' ', end='\n', file=None, flush=False)
# Way 2
print("Hello, ", end="")
print(name)

# Way 3
print("Hello,", name, sep="")

# Way 4
print(f"Hello, {name}")

# Way 5
# Remove whitespace from string
name = name.strip()
print(f"hello, {name}")

# Capitalize user's name (only 1st argument)
name = name.capitalize()
print(f"hello, {name}")

# Change to titlecase
name = name.title()
print(f"hello, {name}")

# Remove whitespace and change to titlecase
name = name.strip().title()
print(f"Hello, {name}")

# Way 6
name = input("What's your name? ").strip().title()
print(f"Hello, {name}")

# Split user's name into first and last name
first, last = name.split(" ")
print(f"Hello, {first}")





# Function
def hello(to):
    print(f"Hello, {to}")

name = input("What's your name? ")
hello(name)


# Default value in function
def hello(to="world"):
    print(f"Hello, {to}")


hello()
name = input("What's your name? ")
hello(name)


# Error will occur when function is called before define
hello()
name = input("What's your name? ")
hello(name)


def hello(to="world"):
    print(f"Hello, {to}")


# Introducing main function
def main():
    name = input("What's your name? ")
    hello(name)


def hello(to="world"):
    print(f"Hello, {to}")


main()


# Introducing main function
def main():
    name = input("What's your name? ")
    hello(name)


def hello(to="world"):
    print(f"Hello, {to}")


main()
