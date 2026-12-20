"""M2, Chapter 12, fig:itf-two-sources. The two speakers of the first worked example, d = 1.00 m apart, in phase at
680 Hz (lambda = 343/680 = 0.5044 m), seen from above in a square 4 m on a side. Each wave is drawn with the same
amplitude everywhere (the fall with distance is left out), as in the text far from the sources.
(a) The sum of the two waves at one instant, psi = cos(k r1) + cos(k r2): crests in the accent, troughs in grey,
cut into bands at +-0.4 and +-1.2. (b) The mean intensity I/I1 = 2 + 2 cos(k Delta), cut into bands at 0.5, 1.5,
2.5 and 3.5, with the exact loud lines Delta = 0, +-lambda (solid) and quiet lines Delta = +-lambda/2, +-3 lambda/2
(dashed): hyperbolas with the foci S1 and S2. The moving figure itf-two-sources lets the reader drag the sources
and set lambda."""

import math

import numpy as np

from phb.figlib import FULL, figure, style

from _m2_12d import (D_EX, INT_COLORS, INT_LEVELS, LAM_EX, WAVE_COLORS, WAVE_LEVELS, clip, frame_box, hyperbola,
                     shade, two_intensity, r12)

ALT = ("Two square maps seen from above, each with two sources S1 and S2 one metre apart on a vertical line in the "
       "middle. Left: the waves at one instant, red crests and grey troughs in rings round each source; along some "
       "curves that fan out from the middle the water is flat. Right: the mean intensity, dark red where the sound "
       "is loud and white where it is quiet. Solid curves mark the loud lines, the middle line and one on each "
       "side, and dashed curves mark four quiet lines, two on each side. All the lines are hyperbolas that open "
       "out from between the sources.")

B = 2.0
BOX = (-B, B, -B, B)
K = 2 * math.pi / LAM_EX


@figure("m2-12-two-sources", size=(FULL, 2.65), panels=2, alt=ALT)
def two_sources(a, b):
    def wave(xs, y):
        r1, r2 = r12(xs, y, D_EX)
        return np.cos(K * r1) + np.cos(K * r2)

    shade(a, wave, BOX, WAVE_LEVELS, WAVE_COLORS, rows=150, cols=300)
    frame_box(a, BOX)
    for c in (a, b):
        c.point((0, D_EX / 2), r=2.4)
        c.point((0, -D_EX / 2), r=2.4)
        c.label((0, D_EX / 2), "S_1", pos="left", halo=True, gap=3)
        c.label((0, -D_EX / 2), "S_2", pos="left", halo=True, gap=3)
    a.caption = "the waves at one instant"

    shade(b, lambda xs, y: two_intensity(xs, y, D_EX, LAM_EX), BOX, INT_LEVELS, INT_COLORS, rows=150, cols=300)
    frame_box(b, BOX)
    for n in (-1, 0, 1):
        for pts in clip(hyperbola(n * LAM_EX, D_EX, -B, B), BOX):
            b.path(pts, color="ink", width=style.VECTOR)
    for m in (-2, -1, 0, 1):
        for pts in clip(hyperbola((m + 0.5) * LAM_EX, D_EX, -B, B), BOX):
            b.path(pts, color="ink", width=style.VECTOR, dash="dashed")
    b.text((1.45, 0), "loud", pos="center", halo=True)
    b.text((1.45, -0.385), "quiet", pos="center", halo=True)
    b.caption = "the mean intensity"
