"""E3, Chapter 10, fig:dif-zones. The Fresnel zones of a point P on the axis, L = 1.0 m behind a round hole, in red
light, LAM = 650 nm, computed (eq:dif-zone-radii). The moving figure dif-zones has the same numbers.

(a) The first eight zones face on, in mm: the cuts at rho_n = sqrt(n lambda L) = 0.806, 1.140, 1.396, 1.612, 1.803,
    1.975, 2.133, 2.280 mm (the first three asserted as 0.81, 1.14, 1.40, the numbers of the text). The odd zones
    are a light accent, the even ones white, each cut a thin ink circle; zones 1, 2 and 3 are numbered, and a scale
    bar shows 1 mm. The zones have equal areas pi lambda L (asserted), so they grow narrower outwards.
(b) The phasors of thin rings of the hole, tip to tail, in units of E_A. With no fall of the obliquity factor the
    field of a hole of N zones is 1 - exp(-i pi N): a circle of radius 1 about the point 1, starting at 0, half a
    turn per zone. The obliquity factor makes each zone add a little less than the one before, so the chain winds
    slowly inwards and ends at the centre 1. It is drawn as z(phi) = 1 - Q^(phi/pi) exp(-i phi), phi = pi N, the
    radius shrinking by the factor Q = 0.85 each half turn, until it is below 0.02 (25 half turns). In real light
    the shrink is far smaller (K falls by lambda/(4L), less than a part in a million, per zone here), so the true
    spiral would look like one circle; the drawing makes it larger to show where the chain ends. The ends of the
    first two half turns are marked 1 and 2 (zones): z = 1 + Q = 1.85 and 1 - Q^2 = 0.28. The chord across the
    first half turn, from 0 to 1 + Q (about 2), is the field of one open zone (accent arrow on the real axis,
    "one zone"). The chord from the start to the centre, length 1, is the field of the open wave. It lies on the
    same line, and its head would be lost in the dense middle of the spiral, so it is drawn as an ink arrow of the
    same length below the spiral, between dotted guides dropped from the start and from the centre, and
    labelled "open wave".
"""

import math

import numpy as np

from _e3_10 import LAM, W
from phb.figlib import figure, style

L_P = 1.0
RHO = [math.sqrt(n * LAM * L_P) * 1e3 for n in range(1, 9)]          # mm
assert [round(r, 2) for r in RHO[:3]] == [0.81, 1.14, 1.40]
assert [round(r, 3) for r in RHO] == [0.806, 1.140, 1.396, 1.612, 1.803, 1.975, 2.133, 2.280]
AREAS = [math.pi * (RHO[n] ** 2 - (RHO[n - 1] ** 2 if n else 0.0)) for n in range(8)]
assert max(AREAS) - min(AREAS) < 1e-9 and abs(AREAS[0] - math.pi * LAM * L_P * 1e6) < 1e-9

Q = 0.85                       # the shrink of the radius per half turn, drawn far larger than in real light
TURNS = math.ceil(math.log(0.02) / math.log(Q))                     # half turns until the radius is below 0.02
assert TURNS == 25


def spiral(phi):
    return 1 - Q ** (phi / math.pi) * np.exp(-1j * phi)


assert abs(spiral(0.0)) < 1e-15 and abs(spiral(math.pi) - (1 + Q)) < 1e-12
assert abs(spiral(2 * math.pi) - (1 - Q * Q)) < 1e-12

ALT = ("Two panels. (a) The first eight Fresnel zones seen face on: a central disc and seven rings round it, shaded "
       "in turn, light red and white, each ring narrower than the one inside it. The first three are numbered 1, "
       "2 and 3, and a scale bar shows 1 millimetre; the eighth ring ends at a radius of about 2.3 millimetres. "
       "(b) The phasors of the thin rings of the hole, tip to tail: a curve that starts at a point on the left, "
       "goes round in half circles of slowly shrinking radius and ends at the centre of the spiral. The ends of "
       "the first two half turns are marked 1 and 2. A red arrow along the diameter, from the start across the "
       "first half turn, is labelled one zone and is about twice the radius long. Below the spiral, between dotted "
       "lines dropped from the start and from the centre, a black arrow as long as the chord from the start to the "
       "centre, about half the red one, is labelled open wave.")


@figure("e3-10-zones", size=(W(1.0), 2.35), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def zones(a, b):
    # ------------------------------------------------------------------------------------- (a) the zones, in mm
    for n in range(8, 0, -1):
        a.circle((0.0, 0.0), RHO[n - 1], color="ink", width=style.CTRL,
                 fill="accent!22" if n % 2 else "white")
    a.label((0.0, 0.0), "1", pos="center", gap=0)
    for n, deg in ((2, 55), (3, 30)):
        r = (RHO[n - 2] + RHO[n - 1]) / 2
        t = math.radians(deg)
        a.label((r * math.cos(t), r * math.sin(t)), str(n), pos="center", gap=0)
    y = -RHO[-1] - 0.35
    x0 = RHO[-1] - 1.0
    a.segment((x0, y), (x0 + 1.0, y), color="ink", width=style.VECTOR)
    for x in (x0, x0 + 1.0):
        a.segment((x, y - 0.07), (x, y + 0.07), color="ink", width=style.VECTOR)
    a.label((x0 + 0.5, y), r"1\ \mathrm{mm}", pos="below", gap=2)
    # ------------------------------------------------------------------------------------- (b) the phasors
    per = 48
    phi = np.linspace(0.0, TURNS * math.pi, TURNS * per + 1)
    z = spiral(phi)
    for i0 in range(0, len(z) - 1, 6 * per):
        zz = z[i0:i0 + 6 * per + 1]
        b.path(np.stack([zz.real, zz.imag], axis=1), color="ink", width=style.CTRL)
    b.arrow((0.0, 0.0), (1 + Q, 0.0), color="accent", width=style.CURVE)
    b.point((0.0, 0.0), r=1.5)
    b.point((1 + Q, 0.0), "1", pos="above right", r=1.5)
    b.text((1 + Q, 0.0), "one zone", pos="below right", gap=3, color="accent")
    b.point((1 - Q * Q, 0.0), "2", pos="above left", r=1.5)
    yow = -(1 + Q) / 2 - 0.2
    for x in (0.0, 1.0):
        b.segment((x, 0.0), (x, yow - 0.06), color="muted", width=style.CONSTR, dash="dotted")
    b.arrow((0.0, yow), (1.0, yow), color="ink", width=style.VECTOR)
    b.text((0.5, yow), "open wave", pos="below", gap=2)
