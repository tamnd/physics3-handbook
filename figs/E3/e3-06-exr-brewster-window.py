"""E3, Chapter 6, fig:frs-exr-brewster-window (exr:frs-brewster-window). A plate of thickness t in a horizontal laser
beam, tilted so that the beam meets it at Brewster's angle. The exercise has N-BK7, n = 1.51509 at 632.8 nm, so
theta_B = 56.57 degrees and theta_2 = 33.43 degrees (asserted); the drawing uses these angles and leaves the numbers to
the exercise. The beam (p light as double arrows in the page, s light as dots) is traced exactly through the plate and
leaves parallel to its first direction; its sideways shift s is the vertical distance between the dashed line of the
first direction and the beam that leaves (asserted: s = t sin(theta_B - theta_2)/cos theta_2). At each face a beam of
s light reflects; the second is traced back through the plate.
"""

import math

import numpy as np

from _e3_06 import W, ray, snell
from _e3_06b import N_HENE, p_arrows, s_dots
from phb.figlib import figure, style
from phb.figlib import physics as ph

TB = math.degrees(math.atan(N_HENE))
T2 = snell(TB, 1.0, N_HENE)
assert round(TB, 2) == 56.57 and round(T2, 2) == 33.43 and abs(TB + T2 - 90) < 1e-9
NRM = np.array([-math.cos(math.radians(TB)), math.sin(math.radians(TB))])     # toward the light
U = np.array([math.sin(math.radians(TB)), math.cos(math.radians(TB))])        # along the face, upward
D = np.array([1.0, 0.0])
INSIDE = math.cos(math.radians(T2)) * (-NRM) + math.sin(math.radians(T2)) * U
REF = D - 2 * (D @ NRM) * NRM
TH, LEN = 1.0, 3.4
H1 = np.array([0.0, 0.0])
H2 = H1 + INSIDE * TH / (INSIDE @ -NRM)
BACK = INSIDE - 2 * (INSIDE @ NRM) * NRM
H3 = H2 + BACK * TH / (BACK @ NRM)
SHIFT = H1[1] - H2[1]
assert abs(SHIFT - TH * math.sin(math.radians(TB - T2)) / math.cos(math.radians(T2))) < 1e-12
assert abs(H3 @ NRM) < 1e-12 and REF[1] > 0

ALT = ("A thick glass plate, tilted, in a horizontal laser beam that comes from the left. The beam meets the plate at "
       "Brewster's angle theta B from its normal, bends to theta 2 inside, and leaves on the right parallel to its "
       "first direction, lower by the shift s, measured from a dashed line that continues the incoming beam. The "
       "thickness of the plate is t. Double arrows in the page mark the p light and dots the s light. At each face a "
       "thin beam of s light, with dots only, reflects up and to the right.")


@figure("e3-06-exr-brewster-window", size=(W(0.8), 2.6), alt=ALT)
def brewster_window(c):
    b0 = H1 - TH * NRM
    c.path([H1 - LEN / 2 * U, H1 + LEN / 2 * U, b0 + LEN / 2 * U, b0 - LEN / 2 * U], color="ink", width=style.CTRL,
           closed=True, fill="muted!30")
    x_in, x_out = -2.6, 3.6
    pin = np.array([x_in, 0.0])
    ray(c, pin, H1, width=style.CURVE, at=0.45)
    p_arrows(c, pin, pin + 0.7 * (H1 - pin), k=2, size=0.14, ends=0.2)
    s_dots(c, pin, H1, k=2, ends=0.3)
    c.segment(H1, H2, color="accent", width=style.CURVE)
    pout = np.array([x_out, H2[1]])
    ray(c, H2, pout, width=style.CURVE, at=0.63)
    p_arrows(c, H2, pout, k=2, size=0.14, ends=0.25)
    s_dots(c, H2, pout, k=1, ends=0.5)
    c.segment(H1, (x_out, 0.0), color="muted", width=style.CONSTR, dash="dashed")
    # the s light reflected at the two faces
    r1 = H1 + 1.6 * REF
    ray(c, H1, r1, width=style.CTRL, at=0.7)
    s_dots(c, H1, r1, k=2, r=1.1, ends=0.4)
    r2 = H3 + 1.6 * REF
    c.segment(H2, H3, color="accent", width=style.CTRL)
    ray(c, H3, r2, width=style.CTRL, at=0.7)
    s_dots(c, H3, r2, k=2, r=1.1, ends=0.4)
    # the normal at the first face, and the two angles
    n_out, n_in = H1 + 0.75 * NRM, H1 - TH * NRM
    c.segment(n_out, n_in, color="muted", width=style.CONSTR, dash="dashed")
    c.angle(H1, n_out, H1 - 0.6 * D, r"\theta_\mathrm{B}", r=20)
    c.angle(H1, n_in, H2, r"\theta_2", r=26)
    # the thickness, beyond the lower end of the plate, and the shift, at the right
    lo_f, lo_b = H1 - LEN / 2 * U, b0 - LEN / 2 * U
    ph.dimension(c, lo_b, lo_f, "t", offset=0.3)
    xs = x_out - 0.3
    ph.dimension(c, (xs, 0.0), (xs, H2[1]), "s", offset=0.0)
