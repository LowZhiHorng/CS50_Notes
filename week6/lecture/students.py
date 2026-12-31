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

# # Case 9 (Using lambda)
# students = []

# with open("students.csv") as file:
#     for line in file:
#         name, house = line.rstrip().split(",")
#         student = {"name": name, "house": house}
#         students.append(student)

# # Using lambda (anonymous function)
# # lambda (param): (thing to return without "return")
# for student in sorted(students, key=lambda student: student["name"]):
#     # Using '' instead of "" for accesing value
#     print(f"{student['name']} is in {student['house']}")


# # Introducing csv library to read csv
# import csv


# students = []

# # Case 1 (using csv.reader)
# with open("students.csv") as file:
#     # Read csv file (without bordering ","), return list
#     reader = csv.reader(file)
#     for row in reader:
#         students.append({"name": row[0], "home": row[1]})

# # Case 2 (using csv.reader)
# with open("students.csv") as file:
#     # Read csv file (without bordering ","), return list
#     reader = csv.reader(file)
#     for name, home in reader:
#         students.append({"name": name, "home": home})

# # Case 3 (using csv.DictReader)
# # Relies on header of csv file
# # Not gonna break even not using other data
# with open("students.csv") as file:
#     # Read csv file (without bordering ","), return dict
#     reader = csv.DictReader(file)
#     for row in reader:
#         students.append({"name": row["name"], "home": row["home"]})

# # Case 4 (using csv.DictReader)
# # Relies on header of csv file
# # Not gonna break even not using other data
# with open("students.csv") as file:
#     # Read csv file (without bordering ","), return dict
#     reader = csv.DictReader(file)
#     for row in reader:
#         # Simpler, as row alr in dict
#         students.append(row)

# for student in sorted(students, key=lambda student: student["name"]):
#     # Using '' instead of "" for accesing value
#     print(f"{student['name']} is in {student['home']}")


# # Write data to csv file
# import csv


# name = input("What's your name? ")
# home = input("Where's your home? ")

# # Case 1 (using csv.writer)
# with open("students.csv", "a") as file:
#     writer = csv.writer(file)
#     writer.writerow([name, home])

# # Case 2 (using csv.DictWriter)
# with open("students.csv", "a") as file:
#     # Must specify "fieldnames" param
#     writer = csv.DictWriter(file, fieldnames=["name", "home"])
#     # Ordering doesn't matter, can be in {"home": home, "name": name}
#     writer.writerow({"name": name, "home": home})


# Introducing Pillow library for images
