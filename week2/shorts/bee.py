WORDS = {"PAIR": 4, "HAIR": 4, "CHAIR": 5, "GRAPHIC": 7}


def main():
    print("Welcome to Spelling Bee!")
    print("Your letters are: A I P C R H G")

    while len(WORDS) > 0:
        print(f"{len(WORDS)} words left!")
        guess = input("Guess a word: ")

        # TODO: Check if guess in dictionary
        if guess == "GRAPHIC":
            # Remove the entire dict (all key-value pairs)
            WORDS.clear()
            print("You've won!")
        if guess in WORDS.keys():
            # return value of the key and remove the key-value pairs from dict
            points = WORDS.pop(guess)
            print(f"Good job! You scored {points} points.")

    print("That's the game")


main()


def main():
    print("Welcome to Spelling Bee!")
    # Giving a set containing key and value
    for word, points in WORDS.items():
        print(f"{word} was worth {points} points.")


main()
