"""B1, Chapter 6, fig:cok-crust, Section 4 (frying, boiling and the crust). A slice through the surface of a potato
in oil at 180 °C, not to scale: the oil with bubbles of steam, the dry crust above 100 °C, the front where the water
boils at 100 °C and the moist inside below it. The line is a sketch of the temperature across the slice: flat in the
stirred oil, a drop at the surface (the step q/h), a fall through the dry crust to 100 °C at the front, and a fall
through the moist inside. The temperature scale is on the left; the numbers are marks, not a computed profile."""

import math

from phb.figlib import figure

X_OIL, X_SURF, X_FRONT, X_END = 0.0, 1.6, 2.4, 5.2
Y0, Y1 = 0.0, 2.2


def ty(t):
    """The height in the drawing of the temperature t in °C, from 20 °C at Y0 to 200 °C at Y1."""
    return Y0 + (t - 20) / 180 * (Y1 - Y0)


PROFILE = ([(X_OIL, 180), (X_SURF - 0.25, 180), (X_SURF, 150), (X_FRONT, 100)]
           + [(X_FRONT + 0.1 * k, 30 + 70 * math.exp(-0.1 * k / 0.9)) for k in range(1, 29)])
assert all(a[0] < b[0] for a, b in zip(PROFILE, PROFILE[1:]))

ALT = ("A slice through the surface of a potato, seen from the side, with four bands from left to right: oil with a "
       "few round bubbles of steam, a narrow dry crust, a line marked front, and a wide moist inside. A temperature "
       "line runs across: flat at 180 °C in the oil, a short drop at the surface of the potato, a fall through the "
       "crust to 100 °C at the front, and a slower fall through the inside. Marks on the left give 100 °C and "
       "180 °C.")


@figure("b1-06-crust", size=(4.5, 2.2), alt=ALT)
def crust(c):
    c.region([(X_OIL, Y0), (X_SURF, Y0), (X_SURF, Y1), (X_OIL, Y1)], color="light", k=0.55)
    c.region([(X_SURF, Y0), (X_FRONT, Y0), (X_FRONT, Y1), (X_SURF, Y1)], color="accent", k=0.45)
    c.region([(X_FRONT, Y0), (X_END, Y0), (X_END, Y1), (X_FRONT, Y1)], color="accent", k=0.85)
    c.segment((X_SURF, Y0), (X_SURF, Y1), color="ink", width=0.6)
    c.segment((X_FRONT, Y0), (X_FRONT, Y1), color="ink", width=0.6, dash="dashed")
    for p, r in (((0.5, 0.5), 0.09), ((1.1, 0.9), 0.12), ((0.7, 1.5), 0.08), ((1.3, 1.8), 0.1), ((0.3, 1.2), 0.07)):
        c.circle(p, r, color="ink", width=0.5)
    c.curve([(x, ty(t)) for x, t in PROFILE], color="accent", width=1.4)
    for t in (100, 180):
        c.segment((X_OIL - 0.08, ty(t)), (X_OIL, ty(t)), color="ink", width=0.5)
        c.label((X_OIL - 0.08, ty(t)), rf"{t}\ ^\circ\mathrm{{C}}", pos="left", size="footnotesize")
    c.text((0.8, Y0 - 0.05), "oil", pos="below")
    c.text(((X_SURF + X_FRONT) / 2, Y0 - 0.05), "crust", pos="below")
    c.text((X_FRONT, Y1 + 0.05), "front", pos="above")
    c.text(((X_FRONT + X_END) / 2 + 0.4, Y0 - 0.05), "moist inside", pos="below")
    c.text((0.62, 0.36), "steam", pos="right", size="footnotesize")
