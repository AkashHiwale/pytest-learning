import pytest
from prime import is_prime

@pytest.mark.parametrize("input, expected", [
    (2, True),
    (3, True),
    (4, False),
    (5, True),
    (16, False),
    (17, True),
    (18, False),
    (19, True),
    (20, False),
    (1, False),
    (0, False),
    (-5, False),
])
def test_is_prime(input, expected):
    assert is_prime(input) == expected