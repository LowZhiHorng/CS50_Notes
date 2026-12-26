def main():
    history = []

    while True:
        action = input("Action: ")

        if action == "Undo":
            # Remove the LAST item in list
            undone = history.pop()
            print(f"Undone: {undone}")
        elif action == "Restart":
            # Remove the ENTIRE list
            history.clear()
        else:
            history.append(action)
        print(history)


main()
