# Case 1
print("Meow")
print("Meow")
print("Meow")

# While Loop
# Case 2
i = 3
while i != 0:
    print("meow")
    i = i - 1

# Case 3
i = 3
while i > 0:
    print("meow")
    i = i - 1  # or use i -= 1

# Case 4
i = 1
while i <= 3:
    print("meow")
    i = i + 1

# Case 5
i = 0
while i < 3:
    print("meow")
    i += 1

# For Loop
# Case 6
for i in [0, 1, 2]:
    print("meow")

# Case 7
for i in range(3):
    print("meow")

# Case 8
for _ in range(3):
    print("meow")

# Case 9
print("meow\n" * 3, end="")

# Using loop for input
# Case 1
n = int(input("What's n? "))
if n < 0:
    n = int(input("What's n? "))
    if n < 0:
        n = int(input("What's n? "))
        if ...:
            ...

# Case 2
while True:
    n = int(input("What's n? "))
    if n < 0:
        continue
    else:
        break

# Case 3
while True:
    n = int(input("What's n? "))
    if n > 0:
        break

for _ in range(n):
    print("meow")


# Using function
def main():
    number = get_number()
    meow(number)


# Case 1
def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            return n


# Case 2
def get_number():
    while True:
        n = int(input("What's n? "))
        if n > 0:
            break
    return n


def meow(n):
    for _ in range(n):
        print("meow")


main()
