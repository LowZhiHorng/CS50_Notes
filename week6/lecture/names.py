# Case 1 -- One Time Program (Data not saved)
# names = []

# for _ in range(3):
#     names.append(input("What's your name? "))

# # Introducing sorted() to sort item
# for name in sorted(names):
#     print(f"Hello, {name}")

# # Case 2 -- Save data on computer
# name = input("What's your name? ")
# # Open a new file, with specific name, setting mode=w(write)
# # open(file, mode='r', buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)
# file = open("names.txt", "w")
# # Write the file with name
# file.write(name)
# # Save the file
# file.close()

# # Case 3
# name = input("What's your name? ")
# # Open a new file, with specific name, setting mode=a(append)
# file = open("names.txt", "a")
# # Write the file with name
# file.write(name)
# # Save the file
# file.close()

# # Case 4
# name = input("What's your name? ")
# # Open a new file, with specific name, setting mode=a(append)
# file = open("names.txt", "a")
# # Write the file with name
# file.write(f"{name}\n")
# # Save the file
# file.close()

# # Case 5
# name = input("What's your name? ")
# # Open a new file, with specific name, setting mode=a(append)
# # Using "with" for not using file.close(), automate close process
# with open("names.txt", "a") as file:
#     file.write(f"{name}\n")


# Reading text from files
# # Case 1
# with open("names.txt", "r") as file:
#     # Return lines as list
#     lines = file.readlines()

# for line in lines:
#     # Way 1 (Either way)
#     print("Hello,", line.rstrip())
#     # Way 2
#     print("Hello,", line, end="")

# # Case 2
# with open("names.txt", "r") as file:
#     # Better and compact way
#     for line in file:
#         print("Hello,", line.rstrip())

# # Case 3 (sorted version)
# names = []

# # Default mode is "r" (read)
# with open("names.txt") as file:
#     for line in file:
#         names.append(line.rstrip())

# for name in sorted(names):
#     print(f"Hello, {name}")

# # Case 4 (simpler sorted)
# with open("names.txt") as file:
#     for line in sorted(file):
#         print("hello,", line.rstrip())

# Case 5
names = []

with open("names.txt") as file:
    for line in file:
        names.append(line.rstrip())

# sorted(iterable, /, *, key=None, reverse=False)
# In descending order
for name in sorted(names, reverse=True):
    print(f"Hello, {name}")