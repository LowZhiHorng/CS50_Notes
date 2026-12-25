x = int(input("What's x? "))
y = int(input("What's y? "))

# Boolean expression
# Case 1 -- Poor design
if x < y:
    print("x is less than y")
if x > y:
    print("x is greater than y")
if x == y:
    print("x is equal to y")

# Case 2 -- Not the best design
if x < y:
    print("x is less than y")
elif x > y:
    print("x is greater than y")
elif x == y:
    print("x is equal to y")

# Case 3
if x < y:
    print("x is less than y")
elif x > y:
    print("x is greater than y")
else:
    print("x is equal to y")


# Comparing equality
# Introducing "or"
if x < y or x > y:
    print("x is not equal to y")
else:
    print("x is equal to y")

# Using ==
if x == y:
    print("x is equal to y")
else:
    print("x is not equal to y")

# Using !=
if x != y:
    print("x is not equal to y")
else:
    print("x is equal to y")
