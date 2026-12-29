import random


cards = ["jack", "queen", "king"]


def main():
    # Randomly choose a choice from a list/tuple
    print(random.choice(cards))

    # Randomly choose 2 cards (k=2) from cards
    print(random.choices(cards, k=2))


main()