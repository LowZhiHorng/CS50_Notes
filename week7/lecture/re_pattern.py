# 1. re.search(pattern, string, flags=0)
# 2. re.match(pattern, string, flags=0)
# Match from start of string
# 3. re.fullmatch(pattern, string, flags=0)
# Match from the start until the end of string
# 4. re.sub(pattern, repl, string, count=0, flags=0)
# Act like .replace() and .removeprefix(), but using re patterns
# 5. re.split(pattern, string, maxsplit=0, flags=0)
# Split using multiple char
# 6. re.findall(pattern, string, flags=0)
# Find all string which have the same pattern across all text


# . == any char except newline
# * == 0 or more repetitions
# + == 1 or more repetitions
# ? == 0 or 1 repetition
# {m} == m repetitions
# {m,n} == m-n repetitions
# ^ == matches start of string
# $ == mathes end of string // newline at the end of string
# [] == set of characters
# [^] == complementing the set (char that we don't want)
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


# flags can be:
# 1. re.IGNORECASE == Makes matching case-insensitive.
# 2. re.MULTILINE == Makes ^ and $ match at the start/end of each line, not just the whole string.
# 3. re.DOTALL == Makes . match any character, including newlines.
# 4. re.VERBOSE == Lets you write more readable patterns with whitespace and comments.
# 5. re.ASCII == Makes \w, \s, etc. match only ASCII characters.
