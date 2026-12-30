results = [
    "Mario",
    "Luigi",
    "Princess",
    "Yoshi",
    "Koopa Troopa",
    "Toad",
    "Bowser",
    "Donkey Kong Jr.",
]

# Add on 1 new elements at the END of list
results.append("Princess")
results.append("Yoishi")
results.append("Koopa Troopa")
results.append("Toad")


results.append(["Bowser", "Donkey Kong Jr."])

# Remove unwanted elements from list (any position)
results.remove(["Bowser", "Donkey Kong Jr."])

# Add multiple elements at the END of list
results.extend(["Bowser", "Donkey Kong Jr."])

results.remove("Bowser")

# Add element to CERTAIN location of list, with the use of index
results.insert(0, "Bowser")

# Flip through the whole list --> 1st become last, last become 1st
results.reverse()

print(results)
