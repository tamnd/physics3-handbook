"""E1, Chapter 10, fig:far-exr-line-loss. A substation sends 2.0 MW to a town through a line of resistance
0.50 ohm (Exercise far-line-loss).

The two wires of the line join the substation on the left to the town on the right; the resistance of the line is
drawn as one resistor in the upper wire. The current I is the same all along the loop, and the resistor turns I^2 R
into heat (the wavy marks above it). Two arrows I, out along the upper wire and back along the lower one.
"""

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

R = 0.50                       # ohm, the line
P = 2.0e6                      # W, to the town
BW, BH = 1.25, 0.9             # the boxes of the substation and the town
XL, XR = 0.0, 4.2              # their inner sides
YT, YB = 0.3, -0.3             # the two wires
assert f"{R:.2f}" == "0.50" and f"{P / 1e6:.1f}" == "2.0"

ALT = ("A box on the left marked substation and a box on the right marked town, joined by two long wires. The upper "
       "wire has a resistor R = 0.50 ohm, with wavy marks of heat above it. Arrows I point toward the town along the "
       "upper wire and back along the lower one. The town is marked 2.0 megawatts.")


def heat(c, x, y, h=0.3, amp=0.04):
    """One wavy mark of heat that rises from (x, y)."""
    s = np.linspace(0.0, 1.0, 40)
    c.path(np.stack([x + amp * np.sin(2 * np.pi * 1.5 * s), y + h * s], axis=1), color="muted", width=style.VECTOR)


@figure("e1-10-exr-line-loss", size=(WIDE, 1.7), alt=ALT)
def exr_line_loss(c):
    for x0, word in ((XL - BW, "substation"), (XR, "town")):
        c.path([(x0, -BH / 2), (x0 + BW, -BH / 2), (x0 + BW, BH / 2), (x0, BH / 2)], color="ink", width=style.CURVE,
               closed=True)
        c.text((x0 + BW / 2, 0), word, size="small")
    xm = 0.5 * (XL + XR)
    ph.wire(c, [(XL, YT), (xm - 0.5, YT)])
    ph.resistor(c, (xm - 0.5, YT), (xm + 0.5, YT), size=0.7)
    ph.wire(c, [(xm + 0.5, YT), (XR, YT)])
    ph.wire(c, [(XL, YB), (XR, YB)])
    c.label((xm, YT - 0.12), rf"R = {R:.2f}\ \Omega", pos="below")
    for dx in (-0.22, 0.0, 0.22):
        heat(c, xm + dx, YT + 0.17)
    c.text((xm + 0.3, YT + 0.38), "heat", pos="right", size="small")
    ph.current(c, (XL, YT), (xm - 0.5, YT), "I", color="ink", side=1)
    ph.current(c, (XR, YB), (XL, YB), "I", color="ink", side=1)
    c.label((XR + BW / 2, BH / 2), rf"{P / 1e6:.1f}\ \mathrm{{MW}}", pos="above")
