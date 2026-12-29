# Introducing sys (comand-like arguments related)
import sys

# # Case 1
# try:
#     print("Hello, my name is", sys.argv[1])
# except IndexError:
#     print("Too few arguments")

# # Case 2
# if len(sys.argv) < 2:
#     print("Too few arguments")
# elif len(sys.argv) > 2:
#     print("Too many arguments")
# else:
#     print("Hello, my name is", sys.argv[1])

# # Case 3
# if len(sys.argv) < 2:
#     sys.exit("Too few arguments")
# elif len(sys.argv) > 2:
#     sys.exit("Too many arguments")

# print("Hello, my name is", sys.argv[1])

# # Case 4 (multiple arguments)
# if len(sys.argv) < 2:
#     sys.exit("Too few arguments")

# for arg in sys.argv:
#     print("Hello, my name is", arg)

# Case 5 (multiple arguments)
if len(sys.argv) < 2:
    sys.exit("Too few arguments")

# # Slicing from item 1
# for arg in sys.argv[1:]:
#     print("Hello, my name is", arg)
# Slicing from the end of list
for arg in sys.argv[1:-1]:
    print("Hello, my name is", arg)