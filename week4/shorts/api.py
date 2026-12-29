import requests


def main():
    url = "https://api.artic.edu/api/v1/artworks/search"
    headers = {
        "AIC-User-Agent": "course-project (you@example.com)",
        "User-Agent": "Mozilla/5.0 (compatible; ArtworksClient/1.0)",
    }
    response = requests.get("https://api.artic.edu/api/v1/artworks/search", headers=headers)
    content = response.json()
    print(content)


main()
