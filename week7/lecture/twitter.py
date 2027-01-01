# # Getting username
# # Case 1
# url = input("URL: ").strip()

# username = url.replace("https://twitter.com/", "")

# print(f"Username: {username}")

# # Case 2
# url = input("URL: ").strip()

# username = url.removeprefix("https://twitter.com/")

# print(f"Username: {username}")


import re


url = input("URL: ").strip()

# # Case 3 (using re.sub)
# # re.sub(pattern, repl, string, count=0, flags=0)
# username = re.sub(r"https://twitter.com/", "", url)
# print(f"Username: {username}")

# # Case 4
# username = re.sub(r"^(https?://)?(www\.)?twitter\.com/", "", url)
# print(f"Username: {username}")

# # Case 5 (using re.search)
# matches = re.search(r"^(https)?://(www\.)?twitter\.com/(.+)$", url, re.IGNORECASE)
# if matches:
#     print(f"Username: {matches.group(3)}")

# # Case 6
# if matches := re.search(r"^(https)?://(www\.)?twitter\.com/(.+)$", url, re.IGNORECASE):
#     print(f"Username: {matches.group(3)}")

# # Case 7 (Using (?:...) to ignore capture)
# if matches := re.search(r"^(?:https)?://(?:www\.)?twitter\.com/(.+)$", url, re.IGNORECASE):
#     print(f"Username: {matches.group(1)}")

# # Case 8 (for multiple domain, ignore catch)
# if matches := re.search(
#     r"^(?:https)?://(?:www\.)?twitter\.(?:com|org)/(.+)$", url, re.IGNORECASE
# ):
#     print(f"Username: {matches.group(1)}")

# # Case 9 (multiple domain, catch to compare)
# if matches := re.search(
#     r"^(?:https)?://(?:www\.)?twitter\.(.+)/(.+)$", url, re.IGNORECASE
# ):
#     if matches.group(1) == "com":
#         print(f"Username: {matches.group(1)}")

# Case 10 (multiple domain, catch to compare)
if matches := re.search(
    r"^(?:https)?://(?:www\.)?twitter\.com/([a-z0-9_]+)$", url, re.IGNORECASE
):
    print(f"Username: {matches.group(1)}")
