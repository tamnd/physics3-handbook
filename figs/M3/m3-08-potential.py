"""M3, Chapter 8, fig:gyr-potential. The top of the opening (_m3_08: 20 turns a second, let go at rest at 30 degrees,
so p_phi = p_psi cos 30 degrees and E' = m g l cos 30 degrees). (a) The effective potential V(theta) of eq:gyr-veff in
mJ, with the level E' = 12.74 mJ: the tilt stays between the turning points 30 and 38.06 degrees, where the line meets
the curve, and the least V is at 34.0 degrees. (b) The cubic f(u) of eq:gyr-cubic near its two roots u2 = cos 38.06
degrees and u1 = cos 30 degrees, in s^-2; u-dot^2 = f(u) is positive only between them. f(-1) and f(1) are negative
and the third root, 4.04, lies off the drawing."""

import math

import numpy as np

import _m3_08 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

W, U0 = k.W20, math.cos(k.TH0)
PPHI = k.I3 * W * U0
E1 = k.MGL * U0
U2 = math.cos(k.TH2)
TT = np.radians(np.linspace(24, 46, 441))
VV = 1e3 * k.veff(TT, W, PPHI)
JM = int(np.argmin(VV))
assert round(1e3 * E1, 2) == 12.74 and round(math.degrees(TT[JM])) == 34
assert abs(1e3 * k.veff(k.TH2, W, PPHI) - 1e3 * E1) < 1e-9
assert k.cubic(-1.0, W, PPHI, E1) < 0 and k.cubic(1.0, W, PPHI, E1) < 0 and k.cubic(4.0434, W, PPHI, E1) * \
    k.cubic(4.0436, W, PPHI, E1) < 0
UU = np.linspace(0.765, 0.885, 241)
FF = k.cubic(UU, W, PPHI, E1)
assert round(float(np.max(FF)), 1) == 2.6
ALT = ("(a) A graph of the effective potential V in millijoules against the tilt theta in degrees, from 24 to 46. "
       "The curve is a valley with its lowest point near 34 degrees, at about 12.5 millijoules. A level line at E "
       "prime, 12.74 millijoules, cuts the valley at 30 and at 38.1 degrees, marked by dots; the top tilts back and "
       "forth between them. (b) A graph of f of u against u from 0.765 to 0.885. The curve is negative at both ends "
       "and rises in a low hump above zero, near 2.6 per second squared, between its roots at 0.787 and 0.866, "
       "marked by dots.")


@figure("m3-08-potential", size=(FULL, 2.3), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def potential(a, b):
    f = ph.Frame(a, (24, 46), (12.3, 13.3), box=(0, 0, 3.2, 2.0))
    f.axes(r"\theta", "V", r"^\circ", "mJ", xticks=[25, 30, 35, 40, 45], yticks=[12.4, 12.8, 13.2])
    keep = VV <= 13.3
    f.curve((np.degrees(TT[keep]), VV[keep]), color="accent")
    a.path([f(24, 1e3 * E1), f(46, 1e3 * E1)], color="ink", width=style.CTRL)
    a.label(f(46, 1e3 * E1), "E'", pos="right", gap=3)
    for th in (k.TH0, k.TH2):
        x = math.degrees(th)
        a.point(f(x, 1e3 * E1), r=1.8)
        a.path([f(x, 12.3), f(x, 1e3 * E1)], color="muted", width=style.CONSTR, dash="dashed")
    a.caption = "the effective potential"

    g = ph.Frame(b, (0.765, 0.885), (-6, 4), box=(0, 0, 3.2, 2.0))
    g.axes("u", "f", "", r"\mathrm{s}^{-2}", xticks=[0.78, 0.82, 0.86], yticks=[-4, 0, 4], xat=-6)
    b.path([g(0.765, 0), g(0.885, 0)], color="muted", width=style.CONSTR)
    g.curve((UU, FF), color="accent")
    for u, name, pos in ((U2, "u_2", "above left"), (U0, "u_1", "above right")):
        b.point(g(u, 0), r=1.8)
        b.label(g(u, 0), name, pos=pos, gap=3)
    b.caption = "the cubic near its roots"
