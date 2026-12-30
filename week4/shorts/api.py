import requests


def main():
    print("Search the Art Institute of Chicago!")
    artist = input("Artist: ")

    # Code from Gemini to help me avoid error 403
    headers = {
        "AIC-User-Agent": "course-project (you@example.com)",
        "User-Agent": "Mozilla/5.0 (compatible; ArtworksClient/1.0)",
    }
    try:
        # Specifying query by adding {"q": artist}
        response = requests.get(
            "https://api.artic.edu/api/v1/artworks/search",
            {"q": artist},
            headers=headers,
        )
        # Raise HTTP Error when not success
        response.raise_for_status()
    except requests.HTTPError:
        print("Couldn't complete request!")
        return

    content = response.json()
    for artwork in content["data"]:
        print(f"* {artwork["title"]}")


main()
