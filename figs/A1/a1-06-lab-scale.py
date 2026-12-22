"""A1, Chapter 6, fig:dst-lab-scale. The angular scale of the phone of lab:dst-phone-parallax from a known object: (a)
seen from above, two marks 2.000 m apart on a wall, 15.00 m from the phone and square on to it; (b) a strip of the
photo, with the marks at pixels 1801 and 2200 and the 399 pixels between them.

The positions are simulated, not measured: the model phone of _a1_06 puts a direction at the angle a from its axis at
the pixel 2000 + 3000 tan(a), with an error of 1 pixel in each position (fixed seed). For marks centred on the axis,
tan(a) = l/(2 d_c), so the pixels between them are 3000 l/d_c = 400 without the errors. The program checks the scale
of the text, l/(d_c n_c) = 3.342e-4 rad = 0.01915 degree a pixel.
"""

import math

import _a1_06 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

(XL, XR, NC), _, A = k.sample()
assert (XL, XR, NC) == (1801, 2200, 399)
assert round(A["th"] * 1e4, 3) == 3.342 and round(math.degrees(A["th"]), 5) == 0.01915

ALT = ("A drawing and a simulated photo, not a real one. On the left, seen from above, a phone faces a wall 15.00 "
       "metres away; two marks on the wall are 2.000 metres apart, and lines from the phone to the marks make a small "
       "angle. On the right, a strip of the photo of the wall on a scale of pixels: the left mark is at pixel 1801 "
       "and the right mark at pixel 2200, 399 pixels apart.")


@figure("a1-06-lab-scale", size=(WIDE, 2.2), panels=2, share=False, aspect="auto", ratios=(0.8, 1.3), alt=ALT)
def lab_scale(a, b):
    # (a) from above: the phone, the wall and the marks
    w = 15.0
    a.path([(-2.2, w), (2.2, w)], color="ink", width=1.2)
    for x in (-1.0, 1.0):
        a.path([(0, 0), (x, w)], color="muted", width=0.5)
        a.point((x, w), r=1.9, color="accent")
    a.path([(-0.25, -0.5), (0.25, -0.5), (0.25, 0), (-0.25, 0)], color="ink", width=0.6, fill="ink", closed=True)
    a.text((0, -0.5), "phone", pos="below", gap=3)
    a.text((-2.2, w), "wall", pos="above right", gap=3)
    ph.dimension(a, (1.0, w), (-1.0, w), r"\ell", offset=-1.4)
    ph.dimension(a, (-1.6, 0), (-1.6, w), r"d_\mathrm{c}", offset=0.0)
    # (b) the photo of the wall
    x0, x1 = 1700, 2300
    b.path([(x0, 0), (x1, 0), (x1, 1), (x0, 1)], color="ink", width=0.6, closed=True)
    b.path([(x0, 0.75), (x1, 0.75)], color="light", width=0.5)
    for x in (XL, XR):
        b.path([(x, 0.25), (x, 0.65)], color="accent", width=1.6)
        b.path([(x, 0.25), (x, 0)], color="accent", width=0.5, dash="dashed")
        b.label((x, 0.65), str(x), pos="above", size="footnotesize", gap=2)
    b.path([(XL, 0.15), (XR, 0.15)], color="accent", width=0.6, arrow="<->")
    b.label(((XL + XR) / 2, 0.15), rf"n_\mathrm{{c}} = {NC}", pos="above", gap=2)
    for t in range(1800, 2201, 200):
        b.tick((t, 0), (0, 1))
        b.label((t, 0), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    b.text(((x0 + x1) / 2, 0), "pixel", pos="below", gap=12)
    b.text((x0, 1), "photo of the wall", pos="above right", gap=2)
