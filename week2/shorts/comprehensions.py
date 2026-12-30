from helpers import get_words, save_counts


# Case 1
def main():
    counts = {}
    words = get_words("address.txt")
    # List comprehension: for loop
    # For every word in words (only word with length > 4), change to lowercase
    lowercase_words = [word.lower() for word in words if len(word) > 4]

    for word in lowercase_words:
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1

    save_counts(counts)


main()


# Case 2
def main():
    words = get_words("address.txt")
    lowercase_words = [word.lower() for word in words if len(word) > 4]

    # Making word-> key, word count -> value, for every word in lowercase_words list
    # Count the number of element in a list using {listName}.count(itemToCount)
    counts = {word: lowercase_words.count(word) for word in lowercase_words}

    save_counts(counts)


main()
