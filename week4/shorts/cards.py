import random

cards = ["jack", "queen", "king"]


def main():
    # Randomly choose a choice from a list/tuple
    print(random.choice(cards))

    # Randomly choose 2 cards (k=2) from cards
    # Choose and shuffle WITHOUT elimination
    # Means might result in ["queen", "queen"]
    print(random.choices(cards, k=2))

    # Introducing weights param, which let coders pre-set possibility (add up to 100%)
    print(random.choices(cards, weights=[75, 20, 5], k=2))

    # Randomly choose 2 cards (k=2) from cards
    # Choose and shuffle WITH elimination
    # Means only result in unique choices
    print(random.sample(cards, k=2))

    # Using random.seed() to fix outcome, for debugging
    random.seed(0)
    print(random.choices(cards, k=2))


main()
