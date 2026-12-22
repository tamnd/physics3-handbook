"""A1, Chapter 5, fig:spc-lab-setup. The DVD spectroscope of lab:spc-dvd-spectroscope seen from above, a sketch, not
to scale: the light of the slit comes down a tube and meets the piece of DVD at alpha = 45 degrees to its normal.
The first order leaves at the angle theta from the normal, on the side the light comes from, with lambda = d (sin
alpha + sin theta) (eq:spc-lab-oblique), and goes into the camera of the phone, which looks along the normal. The
zero order goes on at 45 degrees and misses the camera.

The rays of the fan are drawn at the true angles of the model of _a1_05 (d = 740 nm). The program checks the angles
that the caption and the text name: -9.2 degrees at 404.7 nm, 1.8 degrees at 546.1 nm and 13.8 degrees at 700 nm.
"""

import math

import _a1_05 as k
from phb.figlib import WIDE, figure, style

SA = math.sin(math.radians(k.LAB_ALPHA))
FAN = (404.66, 450.0, 500.0, 546.07, 600.0, 650.0, 700.0)
TH = [math.degrees(math.asin(w / k.LAB_D - SA)) for w in FAN]
assert [round(t, 1) for t in (TH[0], TH[3], TH[-1])] == [-9.2, 1.8, 13.8]
assert round(math.degrees(math.atan(k.LAB_W / 2 / k.LAB_F)), 1) == 33.7

ALT = ("A sketch from above, not to scale. A tube comes down from the upper left at 45 degrees to a piece of DVD "
       "that stands upright in the middle; a narrow slit closes the far end of the tube, and the light of a lamp "
       "or of the sky enters there. A dashed line is the normal of the DVD. Beyond the DVD the light spreads into "
       "a fan of coloured rays, violet a little below the normal and red above it, into the camera of a phone "
       "that faces the DVD along the normal. The angle alpha lies between the tube and the normal, and the angle "
       "theta between the normal and the red ray. A dashed ray, the zero order, goes on down to the right and "
       "misses the phone.")

TUBE = 3.0          # the length of the tube in the drawing
HALF = 0.32         # the half width of the tube


@figure("a1-05-lab-setup", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def setup(c):
    u = (-math.cos(math.radians(45)), math.sin(math.radians(45)))       # from the DVD towards the slit
    n = (u[1], -u[0])                                                   # across the tube
    end = (TUBE * u[0], TUBE * u[1])
    for s in (HALF, -HALF):
        # each wall meets the plane of the DVD at t = s along the tube
        c.segment((s * n[0] + s * u[0], s * n[1] + s * u[1]), (end[0] + s * n[0], end[1] + s * n[1]),
                  color="ink", width=style.VECTOR)
    # the slit: the card across the end of the tube, with a gap in the middle
    for a, b in ((0.06, HALF + 0.08), (-0.06, -HALF - 0.08)):
        c.segment((end[0] + a * n[0], end[1] + a * n[1]), (end[0] + b * n[0], end[1] + b * n[1]), color="ink",
                  width=1.6)
    c.text((end[0] + (HALF + 0.1) * n[0], end[1] + (HALF + 0.1) * n[1]), "slit", pos="right", gap=4)
    c.text((end[0] + 0.6 * u[0], end[1] + 0.6 * u[1]), "lamp or sky", pos="left", gap=2)
    c.text((0.55 * end[0] - HALF * n[0], 0.55 * end[1] - HALF * n[1]), "tube", pos="below left", gap=4)
    # the light along the tube
    c.arrow((0.9 * end[0], 0.9 * end[1]), (0.25 * end[0], 0.25 * end[1]), color="ink", width=style.CTRL)
    c.segment((0.25 * end[0], 0.25 * end[1]), (0, 0), color="ink", width=style.CTRL)
    # the normal
    c.segment((-2.6, 0), (1.69, 0), color="muted", width=0.6, dash="dashed")
    c.text((-2.6, 0), "normal", pos="below right", color="muted", gap=3)
    # the DVD
    c.segment((0, -1.0), (0, 1.0), color="ink", width=2.2)
    c.text((0, -1.0), "DVD", pos="below", gap=3)
    # the zero order
    c.segment((0, 0), (1.2, -1.2), color="muted", width=0.6, dash="dashed")
    c.text((1.2, -1.2), "zero order", pos="right", color="muted", gap=3)
    # the fan of the first order, at the true angles
    xp = 1.75
    for w, t in zip(FAN, TH):
        tr = math.radians(t)
        c.segment((0, 0), (xp, xp * math.tan(tr)), color=k.lab_colour(w), width=1.0)
    c.label((1.25, 1.25 * math.tan(math.radians(TH[-1]))), r"700\ \mathrm{nm}", pos="above", size="footnotesize",
            gap=3)
    c.label((1.25, 1.25 * math.tan(math.radians(TH[0]))), r"405\ \mathrm{nm}", pos="below", size="footnotesize",
            gap=3)
    # the phone, facing the DVD
    c.polygon([(xp, -1.0), (xp + 0.32, -1.0), (xp + 0.32, 1.0), (xp, 1.0)], color="ink", fill="light",
              width=style.VECTOR)
    c.segment((xp - 0.06, -0.5), (xp - 0.06, 0.5), color="ink", width=1.4)
    c.text((xp + 0.32, 0.55), "phone", pos="right", gap=3)
    c.text((xp + 0.32, 0.0), "camera", pos="right", gap=3)
    # the angles
    c.angle((0, 0), (-1, 1), (-1, 0), label=r"\alpha", r=22)
    c.angle((0, 0), (1, 0), (1, math.tan(math.radians(TH[-1]))), label=r"\theta", r=34)
