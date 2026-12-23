"""Small, independent text manipulation functions."""
import random
from nicegui import ui


def scatter(text):
    """Replace some visible characters with spaces, preserving layout."""
    letters = list(text)
    positions = [i for i, letter in enumerate(letters) if not letter.isspace()]
    count = min(len(positions), max(1, len(positions) // 5))
    for i in random.sample(positions, count):
        letters[i] = ' '
    return ''.join(letters)


def breeze(text):
    """Remove the first visible character."""

    for index, letter in enumerate(text):
        if not letter.isspace():
            return text[:index] + " " + text[index + 1:]

    return ""

def drift(text):
    """Make individual characters drift away."""

    for index, letter in enumerate(text):
        if letter == "\n":
            ui.element('br')
        else:
            delay = (index / len(text)) * 2

            ui.label(letter).classes('drift-letter').style(
                f'animation-delay: {delay}s'
            )