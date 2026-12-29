# # Importing function from other modules
# # Case 1
# from artworks import get_artworks
# from artists import get_artists


# def main():
#     artist = input("Artist: ")
#     artwork = input("Artwork: ")
#     artists = get_artists(query=artist, limit=3)
#     artworks = get_artworks(query=artwork, limit=3)
#     for artist in artists:
#         print(f"* {artist}")
#     for artwork in artworks:
#         print(f"* {artwork}")


# main()

# # Case 2
# import artists
# import artworks


# def main():
#     artist = input("Artist: ")
#     artwork = input("Artwork: ")
#     Artists = artists.get_artists(query=artist, limit=3)
#     Artworks = artworks.get_artworks(query=artwork, limit=3)
#     for artist in Artists:
#         print(f"* {artist}")
#     for artwork in Artworks:
#         print(f"* {artwork}")


# main()

# Importing function from other package
# Case 3 (Using creating package)
# Move all called file to a folder, create an empty file named "__init__.py"
from museum.artists import get_artists
from museum.artworks import get_artworks


def main():
    artist = input("Artist: ")
    artwork = input("Artwork: ")
    artists = get_artists(query=artist, limit=3)
    artworks = get_artworks(query=artwork, limit=3)
    for artist in artists:
        print(f"* {artist}")
    for artwork in artworks:
        print(f"* {artwork}")


main()