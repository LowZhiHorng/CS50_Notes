from hello import hello


# Create __init__.py for 
def test_default():
    assert hello() == "hello, world"


def test_argument():
    assert hello("David") == "hello, David"