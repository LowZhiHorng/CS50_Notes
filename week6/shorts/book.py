def main():
    # "r" for read, "w" for write, "a" for append
    with open("alice.txt", "r") as f:
        # read() read entire file at once, return a large str
        contents = f.read()
        # Do the same, but return in list
        contents = f.readlines()
        # ** read or readlines, choose 1 to run at a time **

    chapter1 = contents[52:267]
    with open("chapter1.txt", "w") as f:
        # For writing str into file, use .write()
        f.write("Chapter I.")
        # For writing list of lines, use .writelines()
        f.writelines(chapter1)


if __name__ == "__main__":
    main()
