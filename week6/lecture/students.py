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

# Case 3 (sorted version)
students = []

with open("students.csv") as file:
    for line in file:
        name, house = line.rstrip().split(",")
        students.append(f"{name} is in {house}")

for student in sorted(students):
    print(student)