from hello import hello


# Create __init__.py for creating test package
def test_default():
    assert hello() == "hello, world"


def test_argument():
    assert hello("David") == "hello, David"
