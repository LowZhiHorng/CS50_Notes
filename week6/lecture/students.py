# Reading csv file
# Case 1
with open("students.csv") as file:
    for line in file:
        # Getting a list, separated by ","
        row = line.rstrip().split(",")
        print(f"{row[0]} is in {row[1]}")