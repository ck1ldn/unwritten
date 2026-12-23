"""Text manipulation for Unwritten."""


def breeze(text):
    """Replace the first visible character with a space.

    Return an empty string when no visible characters remain.
    """

    for index, letter in enumerate(text):
        if not letter.isspace():
            before = text[:index]
            after = text[index + 1:]

            return before + " " + after

    return ""