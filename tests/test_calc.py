from src.calc import add


def test_add():
    assert add(2, 3) == 5
    assert add(10, 1) == 11
    assert add(-4, 4) == 0
