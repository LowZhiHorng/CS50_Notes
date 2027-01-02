# Checking email validity
# Case 1
email = input("What's your email? ").strip()

if "@" in email and "." in email:
    print("Valid")
else:
    print("Invalid")

# Case 2
email = input("What's your email? ").strip()

username, domain = email.split("@")

if (username) and ("." in domain):
    print("Valid")
else:
    print("Invalid")

# Case 3
email = input("What's your email? ").strip()

username, domain = email.split("@")

if (username) and domain.endswith(".edu"):
    print("Valid")
else:
    print("Invalid")


# Introducing re (regular expression -- pattern)
import re

email = input("What's your email? ").strip()

# Case 1
# re.search(pattern, string, flags=0)
if re.search("@", email):
    print("Valid")
else:
    print("Invalid")

# Introducing patterns --part1
# . == any char except newline
# * == 0 or more repetitions
# + == 1 or more repetitions
# ? == 0 or 1 repetition
# {m} == m repetitions
# {m,n} == m-n repetitions
# Case 2
if re.search(".*@.*", email):
    print("Valid")
else:
    print("Invalid")

# Case 3
if re.search("..*@..*", email):
    print("Valid")
else:
    print("Invalid")

# Case 4
if re.search(".+@.+", email):
    print("Valid")
else:
    print("Invalid")

# Case 5 (Using "\" to escape . from any char, can also be done to others)
# Introducing raw string "r" -- pass in exactly what it is, instead of "f" --format string
if re.search(r".+@.+\.edu", email):
    print("Valid")
else:
    print("Invalid")

# Case 6 (Set start and end for search)
# Introducing pattern --part2
# ^ == matches start of string
# $ == mathes end of string // newline at the end of string
if re.search(r"^.+@.+\.edu$", email):
    print("Valid")
else:
    print("Invalid")

# Case 7 (excluding unwanted char)
# Introducing pattern --part3
# [] == set of characters
# [^] == complementing the set (char that we don't want)
if re.search(r"^[^@]+@[^@]+\.edu$", email):
    print("Valid")
else:
    print("Invalid")

# Case 8 (Only include what we want)
# Introducing "-" for a continuous stuff
# Like a-z, A-Z, 0-9
if re.search(r"^[a-zA-Z0-9_]+@[a-zA-Z0-9_]+\.edu$", email):
    print("Valid")
else:
    print("Invalid")

# Case 9
# Introducing pattern --part4
# \d == decimal digit
# \D == NOT a decimal digit
# \s == whitespace char
# \S == NOT a whitespace char
# \w == word char (including num and _)
# \W == NOT a word char
# A|B == either A or B
# (...) == a group
# (?:...) == non capturing version
# For putting space in pattern, use [a-zA-Z0-9_ ]+ or (\w|\s)+
if re.search(r"^\w+@\w+\.edu$", email):
    print("Valid")
else:
    print("Invalid")

# Case 10
if re.search(r"^\w+@\w+\.edu$", email.lower()):
    print("Valid")
else:
    print("Invalid")

# Case 11 (recall back re.search flags parm)
# re.search(pattern, string, flags=0)
# flags can be:
# 1. re.IGNORECASE
# 2. re.MULTILINE
# 3. re.DOTALL
if re.search(r"^\w+@\w+\.edu$", email, re.IGNORECASE):
    print("Valid")
else:
    print("Invalid")

# Case 12 (using () and ? )
# ? add at the back or certain arg
if re.search(r"^\w+@(\w+\.)?\w+\.edu$", email, re.IGNORECASE):
    print("Valid")
else:
    print("Invalid")

# Case 13 (adding . at username part)
if re.search(r"^[a-zA-Z0-9_\.]+@(\w+\.)?\w+\.edu$", email, re.IGNORECASE):
    print("Valid")
else:
    print("Invalid")

# Case 14 (adding . at username part)
if re.search(r"^(\w|\.)+@(\w+\.)?\w+\.edu$", email, re.IGNORECASE):
    print("Valid")
else:
    print("Invalid")

# Case 15 (Simplified modern pattern for email validation)
pattern = r"^[a-zA-Z0-9.!#$%&'^_`{|}~-]+@[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?(?:\.[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?)*$"

# MORE RE FUNCTION
# 1. re.match(pattern, string, flags=0)
# Match from start of string
# 2. re.fullmatch(pattern, string, flags=0)
# Match from the start until the end of string
