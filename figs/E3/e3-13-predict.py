"""E3, Chapter 13, fig:lim-predict. A hollow prism filled with a gas that has one strong yellow line; white light.

A sketch, not to scale, in the units of the drawing. A prism with its apex up (apex angle 60 degrees, side 1.8) whose
walls are thin glass plates: two outlines 0.05 apart, the gap tinted as glass, the inside tinted light yellow (the
gas). A white ray from the left, parallel to the base, goes on straight through the walls and the gas (an index
near 1); at the right wall it ends in a question mark, since the reader is asked where the colours go. Under the
prism, a strip shows the light
that the gas absorbs: the colours of 400 to 700 nm (wl_hex), crossed by one dark line at 589 nm, with the word
"absorption line" and an arrow to the line. The strip has the ticks 400, 500, 600 and 700 nm, the last with its unit.
"""

import math

import numpy as np

from _e3_02 import glass, unit
from _e3_13 import W, tint_hex, wl_hex, wl_rgb
from phb.figlib import FILL, figure, style

S = 1.8
APEX = np.array([0.0, S * math.sqrt(3) / 2])
LEFT = np.array([-S / 2, 0.0])
RIGHT = np.array([S / 2, 0.0])
T = 0.05                                     # the thickness of the walls


def inner(k):
    """The triangle shrunk by k towards its centre along each face (an inset of k from every side)."""
    cen = (APEX + LEFT + RIGHT) / 3
    r_in = S / (2 * math.sqrt(3))
    return [cen + (p - cen) * (r_in - k) / r_in for p in (APEX, LEFT, RIGHT)]


IN = inner(T)
H = 0.55
EIN = LEFT + (H / APEX[1]) * (APEX - LEFT)
EOUT = RIGHT + (H / APEX[1]) * (APEX - RIGHT)
D_IN = unit(0.0)                             # an index near 1: the ray goes on straight
START = EIN - 1.0 * D_IN
GAS = tint_hex(wl_rgb(589.0), 0.8)
# the strip of the spectrum
X0, X1, Y0, Y1 = -1.2, 1.2, -0.75, -0.5
NA = 589.0


def sx(nm):
    return X0 + (nm - 400.0) / 300.0 * (X1 - X0)


ALT = ("A sketch. A triangular hollow prism, apex up, with thin glass walls, is filled with a gas tinted light "
       "yellow. A white ray comes from the left, enters the prism and crosses the gas; where it reaches the right "
       "wall stands a question mark. Below the prism a strip shows the colours from violet at 400 nanometres to red "
       "at 700 nanometres, crossed by one dark line in the yellow, marked absorption line: the gas absorbs the "
       "light of that one colour.")


@figure("e3-13-predict", size=(W(0.8), 2.2), alt=ALT)
def predict(c):
    glass(c, [APEX, LEFT, RIGHT])
    c.polygon(IN, color=None, fill=GAS, layer=FILL)
    c.polygon([APEX, LEFT, RIGHT], color="ink", width=style.VECTOR)
    c.polygon(IN, color="ink", width=style.CTRL)
    c.segment(START, EIN, color="ink", width=style.CURVE)
    c.segment(EIN, EOUT, color="ink", width=style.VECTOR)
    c.text(START, "white light", pos="below", gap=3)
    c.text((0.0, 0.32), "gas", pos="center")
    c.label(EOUT + (0.12, 0.0), "?", pos="right", gap=2)
    # the strip: the colours, and the dark line of the gas
    for nm in np.arange(400.0, 700.0, 2.0):
        c.polygon([(sx(nm), Y0), (sx(nm + 2), Y0), (sx(nm + 2), Y1), (sx(nm), Y1)], color=None,
                  fill=wl_hex(nm + 1.0), layer=FILL)
    c.polygon([(sx(NA - 2.5), Y0), (sx(NA + 2.5), Y0), (sx(NA + 2.5), Y1), (sx(NA - 2.5), Y1)], color=None,
              fill="#111111")
    c.polygon([(X0, Y0), (X1, Y0), (X1, Y1), (X0, Y1)], color="ink", width=style.CTRL)
    for nm in (400, 500, 600, 700):
        c.tick((sx(nm), Y0), (0, 1))
        c.label((sx(nm), Y0), f"{nm}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.text((sx(716), Y0), "nm", pos="below right", gap=2.6)
    c.arrow((sx(NA) + 0.45, Y1 + 0.2), (sx(NA) + 0.03, Y1 + 0.01), color="ink", width=style.CTRL)
    c.text((sx(NA) + 0.45, Y1 + 0.2), "absorption line", pos="right", gap=2)
