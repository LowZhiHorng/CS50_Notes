students = ["Hermione", "Harry", "Ron"]

# Case 1
print(students[0])
print(students[1])
print(students[2])

# Introducing loop for list
# Case 2
for student in students:
    print(student)

# Case 3
for i in range(len(students)):
    print(i + 1, students[i])

# Case 1
students = ["Hermione", "Harry", "Ron", "Draco"]
houses = ["Gryffindor", "Gryffindor", "Gryffindor", "Slytherin"]

# Case 2
# Introducing dictionary
students = {
    "Hermione": "Gryffindor",
    "Harry": "Gryffindor",
    "Ron": "Gryffindor",
    "Draco": "Slytherin",
}

# Case 1
print(students["Hermione"])
print(students["Harry"])
print(students["Ron"])
print(students["Draco"])

# Using loop in dict
# Case 2
for student in students:
    print(student, students[student], sep=", ")


# Using dict in list, to create a database like dict
students = [
    {"name": "Hermione", "house": "Gryffindor", "patronus": "Otter"},
    {"name": "Harry", "house": "Gryffindor", "patronus": "Stag"},
    {"name": "Ron", "house": "Gryffindor", "patronus": "Jack Russell terrier"},
    {
        "name": "Draco",
        "house": "Slytherin",
        "patronus": None,
    },  # Using None instead of ""
]

for student in students:
    print(student["name"], student["house"], student["patronus"], sep=", ")
