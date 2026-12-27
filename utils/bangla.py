"""Helpers for Bangla text."""

_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")


def digits(value: object) -> str:
    """Show a number the way the site does, for example 12 -> ১২."""
    return str(value).translate(_DIGITS)


def site_text(text: str) -> str:
    """Use the site's single-character form of the three letters that carry a dot below."""
    for base, composed in (("\u09af", "\u09df"), ("\u09a1", "\u09dc"), ("\u09a2", "\u09dd")):
        text = text.replace(base + "\u09bc", composed)
    return text
