# # Getting username
# # Case 1
# url = input("URL: ").strip()

# username = url.replace("https://twitter.com/", "")

# print(f"Username: {username}")

# Case 2
url = input("URL: ").strip()

username = url.removeprefix("https://twitter.com/", "")

print(f"Username: {username}")
