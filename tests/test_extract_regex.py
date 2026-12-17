import pytest

from asset_risk.extract.regex import find_postcodes


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("10 Downing Street, London SW1A 2AA", ["SW1A 2AA"]),
        ("m11ae", ["M1 1AE"]),
        ("From B33 8TH to CR2 6XH", ["B33 8TH", "CR2 6XH"]),
        ("Call 020 7946 0000", []),
        ("", []),
    ],
)
def test_find_postcodes(text, expected):
    assert find_postcodes(text) == expected
