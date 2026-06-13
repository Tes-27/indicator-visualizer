"""3Blue1Brown Bitcoin-video-style theme (v2).

Inspired by "But how does bitcoin actually work?" (https://youtu.be/bBC-nXj3Ng4).

Distinguishing features vs theme.py (v1):
- Pure BLACK background (#000000), not warm dark grey
- Cool-to-warm gradient palette for chain/sequence elements (CHAIN list)
- Coral red as the accent for connectors and flow arrows (instead of yellow)
- Same stroke-only convention; same WHITE primary text

Drop-in compatible with theme.py — exposes the same names. Just import this
instead and the script will work without other changes.

    from theme_v2 import *
    config.background_color = BG_COLOR
"""

from manim import (
    BLUE_A, BLUE_B, BLUE_C, BLUE_D, BLUE_E,
    TEAL_C,
    GREEN_C, GREEN_B,
    YELLOW_D, YELLOW_E,
    GOLD,
    RED_C,
    PURPLE_C,
    GREY_A, GREY_B, GREY_C, GREY_D, GREY_E,
    WHITE,
)

BG_COLOR = "#000000"

FONT_TH = "Sarabun"

CHAIN = [BLUE_C, TEAL_C, GREEN_C, GREEN_B]

PRIMARY = BLUE_C
SECONDARY = TEAL_C
ACCENT = RED_C
WARN = YELLOW_D
SAFE = GREEN_C
BITCOIN = GOLD
SECRET = PURPLE_C
MUTED = GREY_B
TEXT = WHITE
DEEP = BLUE_E
