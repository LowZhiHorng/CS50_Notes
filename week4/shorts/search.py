import requests


def main():
    artwork = input("Artwork: ")
    artworks = get_artworks(query=artwork, limit=3)
    for artwork in artworks:
        print(f"* {artwork}")


def get_artworks(query, limit):
    # Code from Gemini to help me avoid error 403
    headers = {
        "AIC-User-Agent": "course-project (you@example.com)",
        "User-Agent": "Mozilla/5.0 (compatible; ArtworksClient/1.0)",
    }
    try:
        # Specifying query by adding {"q": artist, "limit"=limit}
        response = requests.get(
            "https://api.artic.edu/api/v1/artworks/search", {"q": query, "limit": limit}, headers=headers
            )
        response.raise_for_status()
    except requests.HTTPError:
        return []

    content = response.json()
    return [artwork["title"] for artwork in content["data"]]


main()