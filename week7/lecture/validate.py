# # Checking email validity
# # Case 1
# email = input("What's your email? ").strip()

# if "@" in email and "." in email:
#     print("Valid")
# else:
#     print("Invalid")

# # Case 2
# email = input("What's your email? ").strip()

# username, domain = email.split("@")

# if (username) and ("." in domain):
#     print("Valid")
# else:
#     print("Invalid")

# # Case 3
# email = input("What's your email? ").strip()

# username, domain = email.split("@")

# if (username) and domain.endswith(".edu"):
#     print("Valid")
# else:
#     print("Invalid")


# Introducing re (regular expression -- pattern)
# Case 1
import re


email = input("What's your email? ").strip()

if re.search("@", email):
    print("Valid")
else:
    print("Invalid")