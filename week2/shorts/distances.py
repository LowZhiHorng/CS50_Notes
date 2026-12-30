distances = {
    "Voyager 1": 163,
    "Voyager 2": 136,
    "Pioneer 10": 80,
    "New Horizons": 58,
    "Pioneer 11": 44,
}


# Using function for dict 1
def main():
    # distances.keys() return list of key only (without value)
    for name in distances.keys():
        print(f"{name} is {distances[name]} AU from Earth")


main()


# Using function for dict 1
def main():
    # distances.values() return list of value only (without key)
    for distance in distances.values():
        print(f"{distance} AU is {convert(distance)} m")


def convert(au):
    return au * 149597870700


main()
