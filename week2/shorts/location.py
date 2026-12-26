import sys


def main():
    # Case 1
    latitude = 42.376
    longitude = -71.115

    # Case 2
    coordinates = (42.376, -71.115)
    # Accessing item in turple
    print(f"Latitude: {coordinates[0]}")
    print(f"Latitude: {coordinates[1]}")

    # Unpacking coordinates into two variable
    latitude, longitude = coordinates
    print(f"Latitude: {coordinates[0]}")
    print(f"Latitude: {coordinates[1]}")

    # # Demonstration for tuple characteristic (unmodifiable)
    # coordinates[0] = -42.376

    # Comparing size of tuple and list
    # Tuple more space efficient
    coordinate_tuple = (42.376, -71.115)
    coordinate_list = [42.376, -71.115]
    print(f"{sys.getsizeof(coordinate_tuple)} bytes")
    print(f"{sys.getsizeof(coordinate_list)} bytes")


main()
