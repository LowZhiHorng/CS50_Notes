from hello import hello


# Case 1
def test_arguments():
    assert hello("David") == "hello, David"


def test_default():
    assert hello() == "hello, world"


# Case 2
def test_arguments():
    for name in ["Hermione", "Harry", "Ron"]:
        assert hello(name) == f"hello, {name}"


def test_default():
    assert hello() == "hello, world"
