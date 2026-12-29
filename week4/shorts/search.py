# Importing function from other modules
from artwork import get_artworks
from artists import get_artists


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