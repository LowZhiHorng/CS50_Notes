# Importing function from other modules
from artwork import get_artworks
from artists import get_artists


def main():
    artist = input("Artist: ")
    artwork = input("Artwork: ")
    artworks = get_artworks(query=artwork, limit=3)
    for artwork in artworks:
        print(f"* {artwork}")


main()