import requests


def main():
    url = "https://api.artic.edu/api/v1/artworks/search"
    headers = {
        "AIC-User-Agent": "course-project (you@example.com)",
        "User-Agent": "Mozilla/5.0 (compatible; ArtworksClient/1.0)",
    }
    try:
        response = requests.get(url=url, headers=headers)
        # Raise HTTP Error when not success
        response.raise_for_status()
    except requests.HTTPError:
        print("Couldn't complete request!")
        return
    
    content = response.json()
    for artwork in content["data"]:
        print(f"* {artwork["title"]}")


main()
