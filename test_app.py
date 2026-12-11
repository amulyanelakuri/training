import pytest
from app import get_operation


@pytest.mark.parametrize(
    "url, expected",
    [
        ("https://example.com/api/add", "add"),
        ("https://example.com/api/add/", "add"),
        ("https://example.com/api/add?x=1#top", "add"),
        ("/math/multiply", "multiply"),
        ("https://example.com", None),
        ("", None),
        ("   ", None),
        (None, None),
        (123, None),
    ],
)
def test_get_operation(url, expected):
    assert get_operation(url) == expected
