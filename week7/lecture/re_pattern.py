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
