"""Small, independent text manipulation functions."""
import random


def scatter(text):
    """Replace some visible characters with spaces, preserving layout."""
    letters = list(text)
    positions = [i for i, letter in enumerate(letters) if not letter.isspace()]
    count = min(len(positions), max(1, len(positions) // 5))
    for i in random.sample(positions, count):
        letters[i] = ' '
    return ''.join(letters)
