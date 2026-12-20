"""M2, Chapter 12, fig:itf-exr-ripple (problem exr:itf-ripple-speed). Two dippers 4.0 cm apart tap the water of a
ripple tank in phase at 10.0 Hz. The waves at one instant, seen from above, computed with the wavelength that the
problem asks for: lambda = 2 d sin(17 degrees) = 2.339 cm (the far-away rule for the first still lines, Delta =
lambda/2). The amplitude falls as 1/sqrt(r) along the water surface (waves on a surface spread on circles). The two
dashed lines from the centre at +-17 degrees mark the first still lines far from the dippers."""

import math

import numpy as np

from phb.figlib import TEXT_WIDTH, figure, style
from phb.figlib import physics as ph

from _m2_12d import WAVE_COLORS, WAVE_LEVELS, clip, frame_box, hyperbola, r12, shade

ALT = ("A view from above of ripples on water, in a rectangle 13 centimetres long. Two dippers 4.0 centimetres "
       "apart on the left edge send out rings of red crests and grey troughs. The rings cross. Along two curves "
       "that fan out to the right, one above and one below the middle, the water stays flat. Two dashed straight "
       "lines from the point between the dippers follow these curves, each at 17 degrees from the middle line.")

D = 4.0                                   # cm
THETA = 17.0
LAM = 2 * D * math.sin(math.radians(THETA))
assert abs(LAM - 2.339) < 5e-4
K = 2 * math.pi / LAM
BOX = (-0.5, 13.0, -6.0, 6.0)


@figure("m2-12-exr-ripple", size=(0.78 * TEXT_WIDTH, 2.55), alt=ALT)
def ripple(c):
    def wave(xs, y):
        r1, r2 = r12(xs, y, D)
        r1, r2 = np.maximum(r1, 0.4), np.maximum(r2, 0.4)
        return 2.2 * (np.cos(K * r1) / np.sqrt(r1 / 1.5) + np.cos(K * r2) / np.sqrt(r2 / 1.5)) / 2

    shade(c, wave, BOX, WAVE_LEVELS, WAVE_COLORS, rows=170, cols=340)
    frame_box(c, BOX)
    for s in (-1, 1):
        th = math.radians(s * THETA)
        R = 12.6 / math.cos(th)
        c.path([(0, 0), (R * math.cos(th), R * math.sin(th))], color="ink", width=style.VECTOR, dash="dashed")
    c.path([(0, 0), (12.6, 0)], color="ink", width=style.CTRL, dash="dotted")
    c.angle((0, 0), (1, 0), (math.cos(math.radians(THETA)), math.sin(math.radians(THETA))), r=42)
    c.label((0, 0), "17^\\circ", pos=THETA / 2, gap=46, halo=True)
    c.point((0, D / 2), r=2.4)
    c.point((0, -D / 2), r=2.4)
    ph.dimension(c, (0, -D / 2), (0, D / 2), "4.0\\ \\mathrm{cm}", offset=0.9)
