"""B1, Chapter 10, fig:col-mixing, Section 5 (paints take colours away). Three overlapping discs in each panel,
with the colour of each region named. (a) Additive: light discs on a dark wall, each pale and translucent, so the
overlaps of two and of three discs grow lighter (yellow, cyan, magenta; white in the middle). (b) Subtractive: ink
discs on white paper, each translucent, so the overlaps grow darker (red, green, blue; black in the middle). The
greys only suggest the colours; the words name them."""

import math

from phb.figlib import figure, tint

ALT = ("Two panels, each with three overlapping circles, one at the top and two below. Panel a has a dark "
       "background; the circles are lighter, and the overlaps lighter still. The circles are labelled red at the "
       "top left, blue at the top right and green at the bottom; their overlaps in pairs are labelled yellow, cyan "
       "and magenta, and the middle, the lightest region, is labelled white. Panel b has a white background; the "
       "circles are tinted, and the overlaps darker. The circles are labelled yellow, cyan and magenta; their "
       "overlaps in pairs are labelled red, green and blue, and the middle, the darkest region, is labelled black.")

R, D = 1.0, 0.60
# where a word fits inside each overlap of two circles: the lens at the top is upright, the two below lean
PAIRS = [(0.0, 0.56), (-0.62, -0.46), (0.60, -0.44)]
CEN = [(D * math.cos(math.radians(a)), D * math.sin(math.radians(a))) for a in (150, 30, 270)]


def disc(p, n=96):
    return [(p[0] + R * math.cos(2 * math.pi * k / n), p[1] + R * math.sin(2 * math.pi * k / n)) for k in range(n)]


def at(a_deg, r):
    return (r * math.cos(math.radians(a_deg)), r * math.sin(math.radians(a_deg)))


def panel(c, additive, singles, pairs, middle):
    bg = tint("ink", 0.25) if additive else "white"
    c.polygon([(-1.6, -1.68), (1.6, -1.68), (1.6, 1.38), (-1.6, 1.38)], color="muted", width=0.5, fill=bg)
    fill = "white" if additive else tint("accent", 0.55)
    for p in CEN:
        c.path(disc(p), color="ink", width=0.6, closed=True, fill=fill, opacity=0.4)
    for a, word in zip((150, 30, 270), singles):
        c.text(at(a, 1.05), word, pos="center", halo=True)
    for p, word in zip(PAIRS, pairs):
        c.text(p, word, pos="center", halo=True)
    c.text((0, 0), middle, pos="center", halo=True)
    c.view(-1.64, 1.64, -1.72, 1.42)


@figure("b1-10-mixing", size=(5.2, 2.85), panels=2, share=False, alt=ALT)
def mixing(a, b):
    panel(a, True, ("red", "blue", "green"), ("magenta", "yellow", "cyan"), "white")
    a.caption = "lights add"
    panel(b, False, ("yellow", "cyan", "magenta"), ("green", "red", "blue"), "black")
    b.caption = "inks take away"
