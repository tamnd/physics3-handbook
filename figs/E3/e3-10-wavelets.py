"""E3, Chapter 10, fig:dif-wavelets. The Huygens-Fresnel principle (eq:dif-huygens-fresnel), a sketch.

(a) A plane wave comes from the left (four straight wavefronts and an arrow) onto an opaque screen with an opening.
    Three patches of the opening, at the heights PATCHES, each send out a wavelet, drawn as two half circles. Three
    lines run from the patches to a point P on the right, with the lengths r_1, r_2, r_3; for this drawing they are
    2.74, 3.02 and 3.37 units (they differ by parts of a wavelength in the text; the drawing is not to scale). At the
    lowest patch a dashed normal (horizontal) and an arc mark the angle chi between the normal and the line to P,
    43.1 degrees here. The label r_2 sits in the middle of the wedge between the lines to the upper two
    patches, at x = R2X, to the right of the wavelets, where the wedge is widest; r_1 and r_3 sit outside the fan.
(b) The obliquity factor K(chi) = (1 + cos chi)/2 against chi from 0 to 180 degrees: 1 at 0, 1/2 at 90 and 0 at
    180 (asserted).
"""

import math

import numpy as np

from _e3_10 import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

SCR = 0.0                      # the front face of the screen
ST = 0.14                      # its thickness
HOLE = 0.75                    # half the opening
SH = 1.45                      # half the height of the screen
PATCHES = [0.55, 0.0, -0.55]
P = np.array([2.6, 1.75])
WF = [-2.0, -1.55, -1.1, -0.65]


R2X = 0.66                     # the x of the label r_2


def line_y(k, x):
    """The height of the line from patch k to P at x."""
    y = PATCHES[k]
    return y + (P[1] - y) * (x - SCR - ST) / (P[0] - SCR - ST)


def r2_at(half=0.08):
    """The centre of the label r_2: as far from the line to the patch 1 above (at its left edge) as from the line to
    the patch 2 below (at its right edge)."""
    return (R2X, (line_y(0, R2X - half) + line_y(1, R2X + half)) / 2)


def K(chi_deg):
    return (1 + np.cos(np.radians(chi_deg))) / 2


assert K(0) == 1.0 and abs(K(90) - 0.5) < 1e-15 and K(180) == 0.0
R = [math.dist((SCR + ST, y), P) for y in PATCHES]
CHI = math.degrees(math.atan2(P[1] - PATCHES[2], P[0] - SCR - ST))
assert [round(r, 2) for r in R] == [2.74, 3.02, 3.37] and round(CHI, 1) == 43.1

ALT = ("Two panels. (a) A plane wave, drawn as straight vertical wavefronts with an arrow, comes from the left onto "
       "an opaque screen with an opening. From three patches of the opening small half circles spread out: the "
       "wavelets. Three straight lines run from the patches to a point P on the right, labelled r 1, r 2 and r 3. "
       "At the lowest patch a dashed horizontal line marks the normal, and an arc marks the angle chi between it "
       "and the line to P. (b) A graph of the obliquity factor K against chi from 0 to 180 degrees: a smooth curve "
       "that falls from 1 at 0 through one half at 90 degrees to 0 at 180 degrees.")


@figure("e3-10-wavelets", size=(W(1.0), 2.1), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def wavelets(a, b):
    # ------------------------------------------------------------------------------------- (a) the wavelets
    for x in WF:
        a.segment((x, -1.15), (x, 1.15), color="ink", width=style.CTRL)
    a.arrow((WF[0] - 0.25, -1.35), (WF[-1] + 0.25, -1.35), color="ink", width=style.VECTOR)
    a.text(((WF[0] + WF[-1]) / 2, -1.35), "plane wave", pos="below", gap=3)
    for y0, y1 in ((HOLE, SH), (-SH, -HOLE)):
        a.path([(SCR, y0), (SCR + ST, y0), (SCR + ST, y1), (SCR, y1)], color="ink", width=style.CTRL, closed=True,
               fill="muted!60")
    a.text((SCR + ST / 2, SH), "opaque screen", pos="above", gap=3)
    xe = SCR + ST
    for y in PATCHES:
        for r in (0.18, 0.33):
            a.arc((xe, y), r, -90, 90, color="accent", width=style.CTRL)
        a.point((xe, y), r=1.4)
    for k, y in enumerate(PATCHES):
        a.segment((xe, y), P, color="ink", width=style.VECTOR)
    for k in (0, 2):
        y = PATCHES[k]
        q = np.array([xe, y]) + 0.5 * (P - np.array([xe, y]))
        a.label(q, f"r_{k + 1}", pos="above left" if k == 0 else "below right", gap=1.5)
    a.label(r2_at(), "r_2", pos="center", gap=0)
    a.point(P, "P", pos="right")
    y = PATCHES[2]
    a.segment((xe, y), (xe + 1.0, y), color="ink", width=style.CTRL, dash="dashed")
    a.angle((xe, y), (xe + 1.0, y), P, r=26, label=r"\chi")
    # ------------------------------------------------------------------------------------- (b) K(chi)
    f = ph.Frame(b, (0, 180), (0, 1.0), box=(0.0, 0.0, 2.2, 1.6))
    f.axes(r"\chi", r"K", xticks=[0, 45, 90, 135, 180],
           xticklabels=[r"0^\circ", r"45^\circ", r"90^\circ", r"135^\circ", r"180^\circ"],
           yticks=[0, 0.5, 1], grid=False, over=(0.2, 0.15))
    xs = np.linspace(0, 180, 181)
    f.curve((xs, K(xs)), color="accent", width=style.CURVE)
    b.segment(f(90, 0), f(90, 0.5), color="muted", width=style.CONSTR, dash="dotted")
    b.segment(f(0, 0.5), f(90, 0.5), color="muted", width=style.CONSTR, dash="dotted")
