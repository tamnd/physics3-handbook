"""M2, Chapter 12, fig:itf-opposite. The two speakers of the first worked example (d = 1.00 m, 680 Hz, lambda =
0.5044 m), with one speaker wired the other way round: the sources are in opposite phase, and the phase difference at a
point is phi = k Delta + pi. (a) The mean intensity I/I1 = 2 + 2 cos(k Delta + pi), seen from above, with the same
bands as fig:itf-two-sources: the quiet lines (dashed) are now Delta = 0, +-lambda, and the loud lines (solid) are
Delta = +-lambda/2, +-3 lambda/2. (b) Far away, I/I1 against theta: the sources in phase (dashed grey) and in opposite
phase (accent). Each loud angle of one is a quiet angle of the other."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_12d import D_EX, INT_COLORS, INT_LEVELS, LAM_EX, clip, far_intensity, frame_box, hyperbola, shade, \
    two_intensity

ALT = ("Left: a square map seen from above of the mean intensity of two sources one metre apart, wired in opposite "
       "phase. The middle line between the sources is white and dashed: it is quiet. Dark red loud bands lie on "
       "each side of it, between further dashed quiet lines. Right: a graph of the intensity over I1 against the "
       "angle theta. The red curve for opposite phase is 0 at 0 degrees and 4 at 14.6 and 49.2 degrees. A dashed "
       "grey curve for sources in phase is 4 where the red curve is 0, and 0 where it is 4.")

B = 2.0
BOX = (-B, B, -B, B)


@figure("m2-12-opposite", size=(FULL, 2.55), panels=2, ratios=(1, 1.25), share=False, alt=ALT)
def opposite(a, b):
    shade(a, lambda xs, y: two_intensity(xs, y, D_EX, LAM_EX, math.pi), BOX, INT_LEVELS, INT_COLORS,
          rows=150, cols=300)
    frame_box(a, BOX)
    for n in (-1, 0, 1):
        for pts in clip(hyperbola(n * LAM_EX, D_EX, -B, B), BOX):
            a.path(pts, color="ink", width=style.VECTOR, dash="dashed")
    for m in (-2, -1, 0, 1):
        for pts in clip(hyperbola((m + 0.5) * LAM_EX, D_EX, -B, B), BOX):
            a.path(pts, color="ink", width=style.VECTOR)
    a.point((0, D_EX / 2), r=2.4)
    a.point((0, -D_EX / 2), r=2.4)
    a.label((0, D_EX / 2), "S_1", pos="left", halo=True, gap=3)
    a.label((0, -D_EX / 2), "S_2", pos="left", halo=True, gap=3)
    a.text((1.45, 0), "quiet", pos="below", halo=True, gap=0.8, size="footnotesize")
    a.caption = "the mean intensity"

    f = ph.Frame(b, (-90, 90), (0, 4.4), box=(0, 0, 4.0, 3.2))
    f.axes("\\theta", "I/I_1", xticks=[-90, -45, 0, 45, 90], yticks=[0, 1, 2, 3, 4], grid=False,
           xticklabels=["-90^\\circ", "-45^\\circ", "0", "45^\\circ", "90^\\circ"])
    ths = np.linspace(-90, 90, 1201)
    f.curve((ths, far_intensity(np.radians(ths), D_EX, LAM_EX)), color="muted", width=style.VECTOR, dash="dashed")
    f.curve((ths, far_intensity(np.radians(ths), D_EX, LAM_EX, math.pi)))
    assert far_intensity(0.0, D_EX, LAM_EX, math.pi) < 1e-12
    b.caption = "far away"
