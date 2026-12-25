emoticon = "v.v"


def main():
    # Adding access to global variable (Avoid using it)
    global emoticon
    say("Is anyone there?")
    emoticon = ":D"
    say("Oh, hi!")


def say(phrase):
    print(phrase + " " + emoticon)


main()
