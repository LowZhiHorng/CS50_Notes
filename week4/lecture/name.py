# Introducing sys (comand-like arguments related)
import sys

if sys.argv[1]:
    print("hello, my name is", sys.argv[1])
else:
    print("hello, my name is CS50")