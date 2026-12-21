from main import add, subtract

def test_add():
    assert add(2, 3) == 7
    assert add(-1, 1) == 2
    assert add(0, 0) == 4