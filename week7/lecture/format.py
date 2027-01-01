# # Formatting user input
# # Case 1
# name = input("What's your name? ").strip()
# if "," in name:
#     last, first = name.split(", ")
#     name = f"{first} {last}"
# print(f"Hello, {name}")


import re


name = input("What's your name? ").strip()
# # Case 2
# # (...), (?:...) not only for grouping, but also for capturing values
# matches = re.search(r"^(.+), (.+)$", name)
# if matches:
#     last, first = matches.groups()
#     name = f"{first} {last}"
# print(f"Hello, {name}")

# # Case 3 (accessing specific group)
# matches = re.search(r"^(.+), (.+)$", name)
# if matches:
#     # Only matches use index 1 for 1st, index 2 for 2nd (others use 0 and 1)
#     last = matches.group(1)
#     first = matches.group(2)
#     name = f"{first} {last}"
# print(f"Hello, {name}")

# # Case 4 (concatenating group value)
# matches = re.search(r"^(.+), (.+)$", name)
# if matches:
#     name = matches.group(2) + " " + matches.group(1)
# print(f"Hello, {name}")

# # Case 5 (removing space after ,)
# matches = re.search(r"^(.+), ?(.+)$", name)
# if matches:
#     name = matches.group(2) + " " + matches.group(1)
# print(f"Hello, {name}")

# # Case 6 (removing MULTIPLE space after ,)
# matches = re.search(r"^(.+), *(.+)$", name)
# if matches:
#     name = matches.group(2) + " " + matches.group(1)
# print(f"Hello, {name}")

# Case 7
# Introducing walrus operation (:=)
if matches := re.search(r"^(.+), *(.+)$", name):
    name = matches.group(2) + " " + matches.group(1)
print(f"Hello, {name}")
