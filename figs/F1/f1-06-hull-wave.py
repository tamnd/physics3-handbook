"""F1, Chapter 6, fig:smy-hull-wave. A ship at its hull speed, seen from the side: the wave that it makes moves with
it, and its wavelength 2 pi v^2/g equals the length L of the hull, so the bow and the stern are on two crests with a
trough between them. Not to scale in height.
"""

import math

from phb.figlib import FULL, figure

X0, LEN, Y = 0.6, 3.6, 0.7                     # the stern, the length of the hull and the still water on the page
HULL = [(0.0, -0.08), (0.9, -0.08), (1.0, 0.06), (0.985, 0.2), (0.0, 0.2)]

ALT = ("A ship seen from the side moves to the right, marked v. The surface of the water is one wave whose length "
       "equals the length of the hull: a crest at the bow, a trough in the middle of the hull and a crest at the "
       "stern, with the next trough behind the stern. A double arrow under the hull from stern to bow is marked L, "
       "and a second double arrow over the water from crest to crest is marked wavelength.")


def surface(x):
    return Y + 0.11 * math.cos(2 * math.pi * (x - X0 - LEN) / LEN) if x < X0 + LEN + LEN / 4 else Y


@figure("f1-06-hull-wave", size=(FULL, 1.75), alt=ALT)
def hull_wave(c):
    xs = [0.0 + 0.02 * k for k in range(int(5.2 / 0.02) + 1)]
    water = [(x, surface(x)) for x in xs]
    c.region(water + [(5.2, 0.15), (0.0, 0.15)], color="accent", k=0.85)
    c.path(water, color="accent", width=0.9)
    c.path([(X0 + LEN * a, Y + LEN * 0.25 * b) for a, b in HULL], color="ink", width=0.8, closed=True, fill="white")
    c.path([(X0 + 0.1, Y + 0.18), (X0 + 0.1, Y + 0.42), (X0 + 0.55, Y + 0.42), (X0 + 0.55, Y + 0.18)],
           color="ink", width=0.6)
    c.arrow((X0 + LEN + 0.15, Y + 0.3), (X0 + LEN + 0.5, Y + 0.3), width=0.8)
    c.label((X0 + LEN + 0.5, Y + 0.3), "v", pos="right", gap=2)
    c.arrow((X0, 0.32), (X0 + LEN, 0.32), both=True, width=0.5)
    c.label((X0 + LEN / 2, 0.32), "L", pos="below", gap=2)
    c.arrow((X0, Y + 0.62), (X0 + LEN, Y + 0.62), both=True, width=0.5, color="accent")
    c.text((X0 + LEN / 2, Y + 0.62), "wavelength", pos="above", gap=2)
    for x in (X0, X0 + LEN):
        c.path([(x, Y + 0.22), (x, Y + 0.58)], color="muted", width=0.4, dash="dashed")
