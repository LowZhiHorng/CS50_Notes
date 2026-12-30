from calculator import square


def main():
    test_square()

# Introducing test
# # Case 1
# def test_square():
#     if square(2) != 4:
#         print("2 squared was not 4")
#     if square(3) != 9:
#         print("3 squared was not 9")

# Case 2
def test_square():
    assert square(2) == 4
    assert square(3) == 9

if __name__ == "__main__":
    main()