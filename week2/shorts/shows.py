SHOWS = [
    " Avatar: the last airbender",
    "Ben 10",
    "Arthur",
    " Spongebob Squarepants",
    "Phineas and ferb",
    "Kim possible",
    "Jimmy Neutron ",
    "the Proud family",
]


def main():
    cleaned_shows = []
    for show in SHOWS:
        # Only uppercase the 1st character, whitespace also consider as 1 char
        print(show.capitalize())
        # Change every word to titlecase
        print(show.title())
        # Remove whitespaces
        print(show.strip())
        # Remove whitespace and titlecase every word
        print(show.strip().title())
        cleaned_shows.append(show.strip().title())

    # Join all list items using specific seperators
    print(", ".join(cleaned_shows))
    print(cleaned_shows)


main()
