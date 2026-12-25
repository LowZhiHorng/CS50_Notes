# Simple calculation
# Way 1
x = 1
y = 2
z = x + y
print(z)

# Way 2
x = int(input("What's x? "))
y = int(input("What's y? "))
z = x + y
print(z)

# Way 3
x = input("What's x? ")
y = input("What's y? ")
z = int(x) + int(y)
print(z)

# Way 4
x = input("What's x? ")
y = input("What's y? ")
print(int(x) + int(y))

# Way 5
x = int(input("What's x? "))
y = int(input("What's y? "))
print(x + y)

# Way 6 (avoid using, unreadable)
print(int(input("What's x? ")) + int(input("What's y? ")))




# For floating point values
x = float(input("What's x? "))
y = float(input("What's y? "))

# round(number[, ndigits]) -- [] means optional
# Round to nearest integer
# Way 1
z = round(x + y)
print(z)

# Way 2
print(round(x + y))


# Add, to num
# Exp: 1,000,000 instead of original 1000000
print(f"{z:,}")


# Rounding answers
x = float(input("What's x? "))
y = float(input("What's y? "))
# Round to nearest 2 d.p.
# Way 1
z = round(x / y, 2)
print(z)

# Way 2
z = x / y
print(f"{z:.2f}")




# Function
def main():
    x = int(input("What's x? "))
    print(f"x squared is {square(x)}")

# Way 1
def square(n):
    return n * n

# Way 2
def square(n):
    return n ** 2 # Raise to power of 2

# Way 3
def square(n):
    return pow(n , 2)


main()
