"""E3, Chapter 12, fig:grt-exr-echelle (exercise exr:grt-echelle). An echelle in the Littrow arrangement, a sketch.

Not to scale, in units of the groove spacing d (79 lines per millimetre, d = 1/79 mm = 12.66 um, printed as
12.7 um, asserted). The surface of the grating runs along x. Each groove is a right-angled tooth: the steep facet
rises from the valley at (k, 0) at THETA_B = 63.4 degrees to the surface, d cos(THETA_B) = 0.447 d long, up to the
top at (k + 0.2, 0.4), and the other facet falls at 26.6 degrees to the next valley, so the two facets meet at a right
angle. Four teeth stand on a block of the blank. A dashed line through the tops is the plane of the grating; at the
last top the steep facet is continued (dotted) above it, and the arc between the two marks the tilt 63.4 degrees.

The incoming beam travels along the normal of the steep facets, down and to the right at 26.6 degrees below the
plane of the grating (63.4 degrees from its normal): three rays meet the middles of three steep facets, square on,
and the light of the blaze wavelength goes straight back along each one (two close parallel rays, arrows opposite; the returning ray is drawn
shorter).
The facets of 26.6 degrees run parallel to the beam, so no tooth shades the next. A dimension mark under the block
spans one groove, 12.7 um. No order and no wavelength is printed: the exercise asks for them.
"""

import math

import numpy as np

from _e3_12b import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

THETA_B = 63.4
D_UM = 1000.0 / 79
assert round(D_UM, 1) == 12.7
CB, SB = math.cos(math.radians(THETA_B)), math.sin(math.radians(THETA_B))
TOP = np.array([CB * CB, CB * SB])          # the top of a tooth from its valley (0.2, 0.4)
assert abs(TOP[0] - 0.2) < 0.001 and abs(TOP[1] - 0.4) < 0.001
U = np.array([SB, -CB])                     # the direction of the incoming light, square onto the steep facets
N_T = 4
YB = -0.32                                  # the bottom of the blank
OFF = 0.05                                  # the half gap between a ray and its return

ALT = ("A sketch, not to scale, of the profile of an echelle: a row of four teeth like a staircase on a grey block. "
       "Each tooth has a short steep facet facing up and to the left and a long gentle facet sloping down to the "
       "right, the two at a right angle. A dashed line runs along the tops of the teeth; at the last tooth the steep "
       "facet is continued by a dotted line, and an arc between it and the dashed line is labelled 63.4 degrees. "
       "Three parallel rays, labelled incoming, come down from the upper left and meet three steep facets square on; "
       "beside each, a ray labelled back returns the same way. A dimension mark under the block spans one groove "
       "and reads 12.7 micrometres.")


@figure("e3-12-exr-echelle", size=(W(0.8), 2.2), alt=ALT)
def exr_echelle(c):
    # the blank and its teeth
    prof = [(-0.35, 0.0)]
    for k in range(N_T):
        prof += [(k, 0.0), (k + TOP[0], TOP[1])]
    prof += [(N_T, 0.0), (N_T + 0.35, 0.0)]
    c.polygon(prof + [(N_T + 0.35, YB), (-0.35, YB)], fill="muted!25", color=None)
    c.path(prof, color="ink", width=style.CURVE)
    # the plane of the grating through the tops, and the tilt at the last tooth
    c.segment((TOP[0] - 0.6, TOP[1]), (N_T + 0.9, TOP[1]), color="ink", width=style.CTRL, dash="dashed")
    t = np.array([N_T - 1 + TOP[0], TOP[1]])
    c.segment(t, t + 0.55 * np.array([CB, SB]), color="ink", width=style.CTRL, dash="dotted")
    c.angle(t, t + (1.0, 0.0), t + np.array([CB, SB]), r=16)
    c.label(t + 0.42 * np.array([math.cos(math.radians(31.7)), math.sin(math.radians(31.7))]), r"63.4^\circ",
            pos="right", gap=2)
    # the rays: in along the facet normal, and straight back
    nrm = -U                                 # the outward normal of a steep facet
    fac = np.array([CB, SB])                 # along a steep facet, upwards
    for k in range(3):
        mid = np.array([k + TOP[0] / 2, TOP[1] / 2])
        a, b = mid - OFF * fac, mid + OFF * fac
        start = a + 2.3 * nrm
        c.path([start, a], color="accent", width=style.CURVE)
        c.arrow(start, start + 1.3 * U, color="accent", width=style.CURVE)
        c.path([b, b + 1.4 * nrm], color="accent", width=style.CURVE)
        c.arrow(b, b + 0.85 * nrm, color="accent", width=style.CURVE)
        if k == 0:
            c.text(start, "incoming", pos="left", gap=2)
        if k == 2:
            c.text(b + 1.4 * nrm, "back", pos=63, gap=2)
    # one groove
    yd = YB - 0.16
    for x in (1.0, 2.0):
        c.segment((x, 0.0), (x, yd - 0.06), color="muted", width=style.CONSTR)
    ph.dimension(c, (1.0, yd), (2.0, yd), None, color="ink", ext=False)
    c.text((1.5, yd), "12.7 µm", pos="below", gap=3)
