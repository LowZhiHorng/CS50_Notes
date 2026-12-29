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

# Case 2
import artists
import artworks


def main():
    artist = input("Artist: ")
    artwork = input("Artwork: ")
    artists = artists.get_artists(query=artist, limit=3)
    artworks = artworks.get_artworks(query=artwork, limit=3)
    for artist in artists:
        print(f"* {artist}")
    for artwork in artworks:
        print(f"* {artwork}")


main()