"""E1, Chapter 10, fig:far-wedge-loops. The work of the induced field round two small loops, one inside the
solenoid of Example far-solenoid and one outside it.

The solenoid: radius R = 5.0 cm, dB/dt = mu0 n dI/dt = 0.0126 T/s, B out of the page, so the induced field goes
round clockwise with E = (r/2) dB/dt inside and (R^2/2r) dB/dt outside (h.solenoid_e). Each loop is a wedge of 45
degrees: two arcs of circles round the axis and two radial sides. E is at right angles to the radial sides, so they
add no work; on an arc of radius r the work per charge is E r theta. Inside, between r = 2 and 4 cm, the arcs give
7.9 and 2.0 microvolts, and the net 5.9 microvolts is the rate of change of the flux through the wedge,
(theta/2)(r2^2 - r1^2) dB/dt: here the curl of E is not zero. Outside, between r = 6 and 10 cm, both arcs give
(theta/2) R^2 dB/dt = 12 microvolts: the field on the inner arc is larger, but the arc is shorter in the same ratio,
and the net is zero, as the curl of E is zero where B does not change. The arrows of E beside the arcs are drawn
with lengths in proportion to E. Drawn to scale, in cm.
"""

import math

import numpy as np
from _e1_10 import MU0, out_of_page, solenoid_e

from phb.figlib import WIDE, figure, style

R = 5.0                          # cm, the radius of the solenoid
DBDT = MU0 * 1000 * 10           # T/s
TH = math.radians(45)            # the angle of each wedge
IN, OUT = (2.0, 4.0, 90.0), (6.0, 10.0, 0.0)      # r1, r2 (cm), the middle angle (degrees)


def e_field(r_cm):
    """The size of the induced field (V/m) at r in cm."""
    return float(solenoid_e(r_cm / 100, R / 100, DBDT))


def arc_work(r_cm):
    """The work per charge (microvolts) of E along an arc of the wedge at radius r."""
    return 1e6 * e_field(r_cm) * (r_cm / 100) * TH


W = {r: arc_work(r) for r in (2.0, 4.0, 6.0, 10.0)}
FLUX_RATE = 1e6 * TH / 2 * ((4.0 / 100) ** 2 - (2.0 / 100) ** 2) * DBDT        # microvolts
assert [f"{W[r]:.1f}" for r in (4.0, 2.0)] == ["7.9", "2.0"]
assert f"{W[4.0] - W[2.0]:.1f}" == "5.9" and abs(W[4.0] - W[2.0] - FLUX_RATE) < 1e-9
assert f"{W[6.0]:.0f}" == f"{W[10.0]:.0f}" == "12" and abs(W[6.0] - W[10.0]) < 1e-9
assert e_field(6.0) > e_field(10.0)              # the stronger field on the shorter arc
EMAX = e_field(R)
LMAX = 1.6                                       # cm, the length of an arrow of E at the winding

ALT = ("The end of a long solenoid of radius 5 centimetres seen along its axis, with dots inside for a field out of "
       "the page that grows. Two loops shaped as wedges of 45 degrees. The first is inside the solenoid, between 2 "
       "and 4 centimetres from the axis; arrows of the induced field point clockwise along its two arcs, and the "
       "work along them is 7.9 microvolts on the outer arc and 2.0 on the inner arc, 5.9 net. The second is outside, "
       "between 6 and 10 centimetres; the arrow on the inner arc is longer, but the work along each arc is 12 "
       "microvolts, so the net round the loop is 0.")


def polar(r, deg):
    t = math.radians(deg)
    return np.array([r * math.cos(t), r * math.sin(t)])


def wedge(c, r1, r2, mid):
    """The wedge loop, its two arrows of E (clockwise) and the work along each arc."""
    a0, a1 = mid - 22.5, mid + 22.5
    c.arc((0, 0), r2, a0, a1, color="ink", width=style.CURVE)
    c.arc((0, 0), r1, a0, a1, color="ink", width=style.CURVE)
    for a in (a0, a1):
        c.segment(polar(r1, a), polar(r2, a), color="ink", width=style.CURVE)
    for r, off in ((r1, 0.45), (r2, -0.45)):
        ln = LMAX * e_field(r) / EMAX
        p = polar(r + off, mid)
        u = np.array([math.sin(math.radians(mid)), -math.cos(math.radians(mid))])     # clockwise
        c.arrow(p - 0.5 * ln * u, p + 0.5 * ln * u, color="ink", width=style.VECTOR)


@figure("e1-10-wedge-loops", size=(WIDE, 3.2), alt=ALT)
def wedge_loops(c):
    # the field inside: dots, away from the inner wedge
    for p in [(0, 0)] + [polar(3.2, a) for a in (0, 45, 135, 180, 225, 270, 315)]:
        out_of_page(c, p, r=0.22)
    c.circle((0, 0), R, color="ink", width=style.CURVE)
    c.segment((0, 0), polar(R, 202.5), color="muted", width=style.CONSTR)
    c.label(polar(0.6 * R, 202.5), "R", pos="above", gap=2)
    wedge(c, *IN)
    wedge(c, *OUT)
    # the work along each arc
    c.label(polar(4.0, 90), rf"{W[4.0]:.1f}\ \mu\mathrm{{V}}", pos="above", gap=2)
    c.label(polar(2.0, 90), rf"{W[2.0]:.1f}\ \mu\mathrm{{V}}", pos="below", gap=2)
    c.label(polar(10.0, 0), rf"{W[10.0]:.0f}\ \mu\mathrm{{V}}", pos="right", gap=4)
    c.label(polar(6.0, -13), rf"{W[6.0]:.0f}\ \mu\mathrm{{V}}", pos="right", gap=4)
    # the net work round each loop
    c.label(polar(R, 90) + (0, 0.3),
            rf"\oint\mathbf{{E}}\cdot\mathrm{{d}}\boldsymbol{{\ell}} = {W[4.0]:.1f} - {W[2.0]:.1f} = "
            rf"{W[4.0] - W[2.0]:.1f}\ \mu\mathrm{{V}}", pos="above", gap=2)
    c.label(polar(8.0, -22.5) + (0, -1.6),
            rf"\oint\mathbf{{E}}\cdot\mathrm{{d}}\boldsymbol{{\ell}} = {W[10.0]:.0f} - {W[6.0]:.0f} = 0",
            pos="below", gap=2)
    # the key of the field
    out_of_page(c, (-6.4, 4.2), r=0.22)
    c.label((-6.4, 4.2), r"\mathbf{B}", pos="right", gap=6)
    c.label((-6.7, 3.2), r"\mathrm{d}B/\mathrm{d}t > 0", pos="right", gap=0)
