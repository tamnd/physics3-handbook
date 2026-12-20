"""M2, Chapter 12, fig:itf-door. The worked example: sound passes from a hall through a door a = 0.90 m wide into a
room, seen from above. The model of the text: the door is a gap lit straight on by a plane wave, each point of the gap
is a source (Huygens), the wall and the room do not reflect, and the door is much taller than wide, so the pattern in
a horizontal plane is that of a gap in two dimensions (huygens() in _m2_12e: 8 sources per wavelength or more, each a
circular wavelet exp(-ikr)/sqrt(r)). The shade is the intensity divided by its largest value at the same distance from
the middle of the door, in the bands 0.1, 0.25, 0.5, 1. (a) 200 Hz, lambda = 1.715 m > a: no zero, the sound fills
the room. (b) 5.0 kHz, lambda = 0.0686 m: the sound stays in a strip about as wide as the door; the dashed rays at
4.4 deg from the middle of the door are the first zeros far away, sin(theta) = lambda/a = 0.0762, reached only well
beyond a^2/lambda = 12 m. The moving figure itf-gap sets a and lambda with sliders."""

import math

import numpy as np

from phb.figlib import FULL, figure, style

from _m2_12e import ACCENT_BANDS, V, bands, colour_bar, huygens, rel_to_ring

ALT = ("Two top views of a room behind a door 0.9 metres wide in the middle of the bottom wall, with arrows below "
       "the wall for the sound that arrives from the hall, and a key of shades on the right. Left, at 200 hertz: "
       "the shade fills the whole room, darkest straight ahead and still medium near the walls on each side. "
       "Right, at 5 kilohertz: the dark shade is a narrow strip about as wide as the door that runs straight across "
       "the room, with thin light fringes beside it; two dashed lines leave the door at 4.4 degrees on each side.")

A = 0.90
W, H = 3.0, 5.0                     # half width and depth of the room, m
EDGES = [0.1, 0.25, 0.5]
assert abs(math.degrees(math.asin(V / 5000 / A)) - 4.37) < 0.01


def room(c, f, cap, rays=None):
    lam = V / f
    n = max(40, int(8 * A / lam) + 1)
    top = rel_to_ring(A, lam, math.hypot(W, H) + 0.1, n=n)

    def val(xs, y):
        I = np.abs(huygens(xs, np.full_like(xs, y), A, lam, n)) ** 2
        return I / top(np.hypot(xs, y))
    bands(c, val, -W, W, 0.03, H, EDGES, ACCENT_BANDS, rows=130, cols=361)
    for x0, x1 in ((-W, -A / 2), (A / 2, W)):
        c.path([(x0, -0.12), (x1, -0.12), (x1, 0.0), (x0, 0.0)], color="ink", width=style.VECTOR, closed=True,
               fill="light")
    c.path([(-W, 0), (-W, H), (W, H), (W, 0)], color="ink", width=style.VECTOR)
    for x in (-1.2, 0.0, 1.2):
        c.arrow((x, -0.85), (x, -0.3), color="muted", width=style.CTRL)
    if rays:
        for s in (1, -1):
            t = math.radians(s * rays)
            c.path([(0, 0), (H * math.tan(t), H)], color="ink", width=style.CTRL, dash="dashed")
    c.caption = cap


@figure("m2-12-door", size=(FULL, 2.75), panels=2, ratios=(1.0, 1.3), alt=ALT)
def door(a, b):
    room(a, 200.0, "$200\\ \\mathrm{Hz}$")
    room(b, 5000.0, "$5.0\\ \\mathrm{kHz}$", rays=math.degrees(math.asin(V / 5000 / A)))
    colour_bar(b, W + 0.45, 0.6, 0.4, 3.6, [0, 0.1, 0.25, 0.5, 1.0], ACCENT_BANDS, ["0", "0.1", "0.25", "0.5", "1"])
