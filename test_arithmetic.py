from arithmetic import add, divide
import pytest

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0

def test_divide():
    assert divide(6, 3) == 2
    assert divide(5, 2) == 2.5
    try:
        divide(1, 0)
    except ValueError as e:
        assert str(e) == "Cannot divide by zero"

def test_divide2():
    with pytest.raises(ValueError, match="Cannot divide by zero"):
        divide(1, 0)