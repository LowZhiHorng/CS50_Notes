# Case 1
print("#")
print("#")
print("#")

# Case 2
for _ in range(3):
    print("#")

# Using function 1
def main():
    print_column(3)

# Case 1
def print_column(height):
    for _ in range(height):
        print("#")

# Case 2
def print_column(height):
    print("#\n" * height, end="")


main()

# Using function 2
def main():
    print_row(4)

# Case 1
def print_row(width):
    print("?" * width)

# Case 2
def print_row(height):
    for _ in range(height):
        print("?", end="")

main()


# Using function 3
def main():
    print_square(3)

# Case 1
def print_square(size):
    # For each row in square (horizontal)
    for i in range(size):
        # For each brick in row (vertical)
        for j in range(size):
            # Print brick, without moving to next line
            print("#", end="")
        # Move to new line after done printing bricks,
        # if not, will turn like ##########
        # instead of ###
                     ###
                     ###
        print()

# Case 2
def print_square(size):
    for i in range(size):
        print("#" * size)

# Case 3
def print_square(size):
    for i in range(size):
        print_row(size)


def print_row(width):
    print("#" * width)


main()
