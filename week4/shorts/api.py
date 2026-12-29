import requests


def main():


    # url = "https://api.artic.edu/api/v1/artworks/search"
    # headers = {
    #     "AIC-User-Agent": "course-project (you@example.com)",
    #     "User-Agent": "Mozilla/5.0 (compatible; ArtworksClient/1.0)",
    # }
    # r = requests.get(url, params={"limit": 5}, headers=headers, timeout=15)
    # print(r.status_code)
    response = requests.get("https://api.artic.edu/api/v1/artworks/search")
    print(response.status_code)


main()
