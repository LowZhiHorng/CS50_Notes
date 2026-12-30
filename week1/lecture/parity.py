x = int(input("What's x? "))

# Case 1
if x % 2 == 1:
    print("Odd")
else:
    print("Even")

# Case 2
if x % 2 == 0:
    print("Even")
else:
    print("Odd")


# Using function
def main():
    x = int(input("What's x? "))
    if is_even(x):
        print("Even")
    else:
        print("Odd")


# Case 1
def is_even(n):
    if n % 2 == 0:
        return True
    return False


# Case 2
def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False


# Case 3
def is_even(n):
    if n % 2 == 1:
        return False
    else:
        return True


# Case 4
def is_even(n):
    if n % 2 == 1:
        return False
    return True


# Case 5
def is_even(n):
    return True if n % 2 == 0 else False


# Case 6
def is_even(n):
    return n % 2 == 0


main()
