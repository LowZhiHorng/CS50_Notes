def main():
    phone = "617-495-1000"
    # Get from index 0-2 (EXCLUDE 3)
    print(phone[0:3])
    print(phone[:3])  # Both the same

    # Get from index 8 up till 11 (EXCLUDE 12)
    print(phone[8:12])
    print(phone[8:])  # From index 8 till the end

    # Counting from back for the index (INCLUDE -4)
    print(phone[-4:])


main()
