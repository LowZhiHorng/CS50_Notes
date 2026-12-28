# # Introducing MemoryError, with input "Voyager 1"
# distances = {
#     "Voyager 1": "163",
#     "Voyager 2": "136",
#     "Pioneer 10": "80 AU",
#     "New Horizons": "58",
#     "Pioneer 11": "44 AU"
# }


# def main():
#     spacecraft = input("Enter a spacecraft: ")
#     m = convert(distances[spacecraft])
#     print(f"{m} m away")


# def convert(au):
#     return au * 149597870700


# main()


# distances = {
#     "Voyager 1": "163",
#     "Voyager 2": "136",
#     "Pioneer 10": "80 AU",
#     "New Horizons": "58",
#     "Pioneer 11": "44 AU"
# }

# # Adding float conversion 
# def main():
#     spacecraft = input("Enter a spacecraft: ")
#     au = float(distances[spacecraft])
#     m = convert(au)
#     print(f"{m} m away")


# def convert(au):
#     return au * 149597870700


# main()

# Introducing try and except (handle multiple error)
distances = {
    "Voyager 1": "163",
    "Voyager 2": "136",
    "Pioneer 10": "80 AU",
    "New Horizons": "58",
    "Pioneer 11": "44 AU"
}


def main():
    spacecraft = input("Enter a spacecraft: ")
    
    try:
        au = float(distances[spacecraft])
    except KeyError:
        print(f"'{spacecraft}' is not in dictionary")
        return
    except ValueError:
        print(f"Can't convert '{distances[spacecraft]}' to a float")
        return
    
    m = convert(au)
    print(f"{m} m away")


def convert(au):
    return au * 149597870700


main()