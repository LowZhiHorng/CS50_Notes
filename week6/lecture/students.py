# # Reading csv file
# # Case 1
# with open("students.csv") as file:
#     for line in file:
#         # Getting a list, separated by ","
#         row = line.rstrip().split(",")
#         print(f"{row[0]} is in {row[1]}")

# # Case 2
# with open("students.csv") as file:
#     for line in file:
#         # Getting a list, separated by ","
#         name, house = line.rstrip().split(",")
#         print(f"{name} is in {house}")

# # Case 3 (sorted version 1, using list)
# students = []

# with open("students.csv") as file:
#     for line in file:
#         name, house = line.rstrip().split(",")
#         students.append(f"{name} is in {house}")

# for student in sorted(students):
#     print(student)

# # Case 4
# students = []

# with open("students.csv") as file:
#     for line in file:
#         name, house = line.rstrip().split(",")
#         student = {}
#         student["name"] = name
#         student["house"] = house
#         students.append(student)

# for student in students:
#     # Using '' instead of "" for accesing value
#     print(f"{student['name']} is in {student['house']}")

# # Case 5 (sorted version 2, by name)
# students = []

# with open("students.csv") as file:
#     for line in file:
#         name, house = line.rstrip().split(",")
#         student = {"name": name, "house": house}
#         students.append(student)


# def get_name(student):
#     return student["name"]


# # Sorted by keys
# for student in sorted(students, key=get_name):
#     # Using '' instead of "" for accesing value
#     print(f"{student['name']} is in {student['house']}")

# # Case 6 (sorted version 3 -- reversed, by name)
# students = []

# with open("students.csv") as file:
#     for line in file:
#         name, house = line.rstrip().split(",")
#         student = {"name": name, "house": house}
#         students.append(student)


# def get_name(student):
#     return student["name"]


# # Sorted by keys
# for student in sorted(students, key=get_name, reverse=True):
#     # Using '' instead of "" for accesing value
#     print(f"{student['name']} is in {student['house']}")

# # Case 7 (sorted version 4 -- reversed, by house)
# students = []

# with open("students.csv") as file:
#     for line in file:
#         name, house = line.rstrip().split(",")
#         student = {"name": name, "house": house}
#         students.append(student)


# def get_house(student):
#     return student["house"]


# # Sorted by keys
# for student in sorted(students, key=get_house, reverse=True):
#     # Using '' instead of "" for accesing value
#     print(f"{student['name']} is in {student['house']}")

# # Case 8 (sorted version 5, by house)
# students = []

# with open("students.csv") as file:
#     for line in file:
#         name, house = line.rstrip().split(",")
#         student = {"name": name, "house": house}
#         students.append(student)


# def get_house(student):
#     return student["house"]


# # Sorted by keys
# # not key=get_house(), but get_house, the student param wil be filled by the loop-produced(student) and get the key to compare
# for student in sorted(students, key=get_house):
#     # Using '' instead of "" for accesing value
#     print(f"{student['name']} is in {student['house']}")

# Case 9
students = []

with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        student = {"name": name, "house": house}
        students.append(student)


def get_name(student):
    return student["name"]


# Sorted by keys
# not key=get_house(), but get_house, the student param wil be filled by the loop-produced(student) and get the key to compare
for student in sorted(students, key=get_name):
    # Using '' instead of "" for accesing value
    print(f"{student['name']} is in {student['house']}")