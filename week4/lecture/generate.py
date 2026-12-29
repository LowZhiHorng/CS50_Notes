# # Introducing libraries(modules)
# import random

# coin = random.choice(["Heads", "Tails"])
# print(coin)


# # Introducing "from" for importing specific module
# from random import choice

# coin = choice(["Heads", "Tails"])
# print(coin)


# # Introducing randint
# import random

# number = random.randint(1, 10)
# print(number)


# Introducing shuffle
import random

cards = ["jack", "queen", "king"]
random.shuffle(cards)
for card in cards:
    print(card)