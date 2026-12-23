"""E3, Chapter 5, fig:pol-exr-oled (an exercise, exr:pol-oled). The layers of a phone screen with organic
light-emitting diodes, seen from the side and not to scale, x to the right in the page. From the top: a polarizer with
its axis along x (short lines along x in the layer), a quarter-wave plate with its fast axis at 45 degrees (in the
plane of the layer, so it is named and not drawn), the organic diodes (a row of cells) and a metal electrode that
reflects like a mirror (a heavy line with a hatch below). Room light comes in from above, slanting, and the electrode
reflects it at the same angle (asserted); the reflected light is drawn up to the gap under the polarizer, where the
exercise asks for its state, so that the figure does not give away whether it leaves. The diodes send their own light
straight up through the layers (dashed, in the accent).
"""

import numpy as np

from _e3_05 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

X0, X1 = 0.0, 2.6
# the layers: (bottom, top) of each band
DIODES = (0.3, 0.55)
PLATE = (0.95, 1.15)
POL = (1.55, 1.75)
TOP = 2.55                                  # where the arrows start or end above the screen
LINE = 0.115                                # half the spacing of a label of two lines
assert DIODES[1] < PLATE[0] and PLATE[1] < POL[0]
# the room light: in at IN, reflected at HIT, back up to the gap between the plate and the polarizer
IN, HIT = np.array([0.35, TOP]), np.array([0.85, 0.0])
GAP_Y = 0.5 * (PLATE[1] + POL[0])
_d = HIT - IN
OUT = HIT + np.array([_d[0], -_d[1]]) * (GAP_Y / -_d[1])
assert abs((OUT - HIT)[0] / (OUT - HIT)[1] + _d[0] / _d[1]) < 1e-12       # the angle of reflection is the same
X_DIODE = 2.1
TOP_D = TOP + 0.32                          # the top of the light of the diodes, above the labels of the room light

ALT = ("A side view of the layers of a phone screen, not to scale. From the top: a polarizer with its axis along x, "
       "drawn with short horizontal lines; a quarter-wave plate with its fast axis at 45 degrees; a row of organic "
       "light-emitting diodes; and a metal electrode, drawn as a heavy line with a hatch below, which reflects like a "
       "mirror. Room light comes down from above at a slant, through the layers, and the electrode reflects it back "
       "up; the reflected arrow ends between the plate and the polarizer. A dashed arrow goes straight up from the "
       "diodes through the layers: the light of the diodes.")


def _band(c, lo, hi, fill):
    c.polygon([(X0, lo), (X1, lo), (X1, hi), (X0, hi)], fill=fill, color="ink", width=style.CTRL)


def _name(c, y, first, second=None):
    if second is None:
        c.text((X1 + 0.12, y), first, pos="right", gap=0.0)
    else:
        c.text((X1 + 0.12, y + LINE), first, pos="right", gap=0.0)
        c.text((X1 + 0.12, y - LINE), second, pos="right", gap=0.0)


@figure("e3-05-exr-oled", size=(W(0.9), 2.4), alt=ALT)
def exr_oled(c):
    # the metal electrode, the mirror
    ph.ground(c, X0, X1, 0.0)
    c.segment((X0, 0.0), (X1, 0.0), color="ink", width=1.6)
    # the organic diodes, a row of cells
    _band(c, *DIODES, fill="white")
    n = 6
    w = (X1 - X0) / n
    for k in range(n):
        c.rounded_rect(X0 + k * w + 0.05, DIODES[0] + 0.05, X0 + (k + 1) * w - 0.05, DIODES[1] - 0.05, 0.04,
                       color="accent", width=style.CTRL, fill="accent!18")
    # the quarter-wave plate and the polarizer, with its axis along x
    _band(c, *PLATE, fill="muted!12")
    _band(c, *POL, fill="muted!12")
    ym = 0.5 * (POL[0] + POL[1])
    for k in range(8):
        x = X0 + 0.2 + k * 0.31
        c.segment((x, ym), (x + 0.14, ym), color="ink", width=style.CTRL)
    # the room light, in and reflected, and the light of the diodes
    c.arrow(IN, HIT, color="ink", width=style.VECTOR)
    c.arrow(HIT, OUT, color="ink", width=style.VECTOR)
    c.arrow((X_DIODE, DIODES[1]), (X_DIODE, TOP_D), color="accent", width=style.VECTOR, dash="dashed")
    c.text(IN, "room light", pos="above", gap=2.5)
    c.text((X_DIODE, TOP_D), "light of the diodes", pos="above", gap=2.5)
    # the names of the layers
    _name(c, ym, "polarizer,", r"axis along $x$")
    _name(c, 0.5 * sum(PLATE), "quarter-wave plate,", r"fast axis at $45^\circ$")
    _name(c, 0.5 * sum(DIODES), "organic diodes")
    _name(c, 0.0, "metal electrode")
    # x in the page
    c.arrow((X0, -0.42), (X0 + 0.45, -0.42), color="ink", width=style.AXIS)
    c.label((X0 + 0.45, -0.42), "x", pos="right", gap=1.5)
