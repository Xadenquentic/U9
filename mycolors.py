"""Simple Windows console color helper.

This module uses the Windows `color` command to change console colors.
Color codes are two hexadecimal characters: background then foreground.

Example: set_color('1F') sets background=Blue (1) and foreground=Bright White (F).
"""
import os

DEFAULT = '07'  # default Windows console color (black bg, white text)


def set_color(code: str) -> None:
    """Set the console color using a two-character hex string like '1F'.

    Raises ValueError if the format is incorrect.
    """
    if not isinstance(code, str) or len(code) != 2:
        raise ValueError("code must be a 2-character string like '1F'")
    # Use the Windows color command. It's safe to call on Windows consoles.
    os.system(f'color {code}')


def reset() -> None:
    """Reset to the default console color."""
    os.system(f'color {DEFAULT}')


def available_codes() -> dict:
    """Return a mapping of hex digits to color names."""
    return {
        '0': 'Black',
        '1': 'Blue',
        '2': 'Green',
        '3': 'Aqua',
        '4': 'Red',
        '5': 'Purple',
        '6': 'Yellow',
        '7': 'White',
        '8': 'Gray',
        '9': 'Light Blue',
        'A': 'Light Green',
        'B': 'Light Aqua',
        'C': 'Light Red',
        'D': 'Light Purple',
        'E': 'Light Yellow',
        'F': 'Bright White',
    }
