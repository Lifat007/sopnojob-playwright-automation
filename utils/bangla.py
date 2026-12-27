"""Helpers for Bangla text."""

_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")


def digits(value: object) -> str:
    """Show a number the way the site does, for example 12 -> ১২."""
    return str(value).translate(_DIGITS)
