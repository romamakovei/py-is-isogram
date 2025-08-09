from app.main import is_isogram
import pytest


@pytest.mark.parametrize(
    "word,expected_bool",
    [
        pytest.param("playgrounds", True),
        pytest.param("look", False),
        pytest.param("Adam", False),
        pytest.param("", True),
    ],
    ids=[
        "A word without repeated letters is an isogram",
        "A consecutive repetition of a letter is definitely not an isogram.",
        "A line with different cases of the same letter is not an isogram.",
        "Empty string is an isogram.",
    ],
)
def test_is_isogram(word: str, expected_bool: bool) -> None:
    assert is_isogram(word) is expected_bool
