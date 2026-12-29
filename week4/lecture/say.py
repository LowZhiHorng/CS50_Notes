import cowsay
import sys

if len(sys.argv) == 2:
    cowsay.cow("hello, " + sys.argv[1])
    cowsay.trex("hello, " + sys.argv[1])


# Get module from other files
import sys
from sayings import goodbye

if len(sys.argv) == 2:
    goodbye(sys.argv[1])
