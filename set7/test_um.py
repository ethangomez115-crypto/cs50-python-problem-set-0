import pytest
from um import count


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("um", 1),
        ("Hello, um, world", 1),
        ("This is, um... CS50.", 1),
        ("Um... what are regular expressions?", 1),
        ("Um, thanks, um, regular expressions make sense now.", 2),
        ("Um? Mum? Is this that album where, um, umm, the umpire with an umbrella and the clumsy alums play drums?", 2),
        ("umbrella minimum album", 0),
        ("UM, um!", 2),
    ],
)
def test_count(text, expected):
    assert count(text) == expected
