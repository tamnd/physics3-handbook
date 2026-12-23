"""E3, Chapter 6, fig:frs-reflectance. The reflectances R_s = r_s^2 and R_p = r_p^2 (eq:frs-rt) and their mean, the
reflectance for unpolarized light, against the angle of incidence theta_1 from 0 to 90 degrees, for light from air
(reflectance in _e3_06, computed from the Fresnel equations).

(a) Glass, n = 1.5168: R = 0.042 at normal incidence (the dot), R_p = 0 at Brewster's angle 56.6 degrees (the dotted
mark), and R = 1 at grazing (asserted). (b) Water, n = 1.3334: R = 0.020 at normal incidence and R_p = 0 at 53.1
degrees; the dots at 0 and 60 degrees are the worked examples, R_s = 0.115 and R_p = 0.0043 at 60 degrees (asserted).

R_s is drawn in the accent colour, R_p in ink and the mean dashed in grey, each with its name beside it; the mean,
between the other two, carries its name on a leader.
"""

import numpy as np

from _e3_04 import leader
from _e3_06 import BREWSTER, BREWSTER_W, N_GLASS, N_WATER, W, reflectance
from phb.figlib import figure, style
from phb.figlib import physics as ph

_g0, _w0, _w60 = reflectance(0.0, 1.0, N_GLASS), reflectance(0.0, 1.0, N_WATER), reflectance(60.0, 1.0, N_WATER)
assert round(_g0[0], 3) == 0.042 and round(_w0[0], 3) == 0.020
assert round(_w60[0], 3) == 0.115 and round(_w60[1], 4) == 0.0043
assert round(BREWSTER, 1) == 56.6 and round(BREWSTER_W, 1) == 53.1
assert all(abs(v - 1) < 1e-12 for n in (N_GLASS, N_WATER) for v in reflectance(90.0, 1.0, n))
assert reflectance(BREWSTER, 1.0, N_GLASS)[1] < 1e-24 and reflectance(BREWSTER_W, 1.0, N_WATER)[1] < 1e-24

ALT = ("Two graphs of the reflectance, from 0 to 1, against the angle of incidence theta 1, from 0 to 90 degrees, for "
       "light from air. Each shows three curves: R s rises steadily to 1 at 90 degrees; R p falls to zero at Brewster's "
       "angle and then rises steeply to 1; their mean, dashed, lies between them. (a) Glass: all three start at 0.042, "
       "marked by a dot, and R p is zero at 56.6 degrees. (b) Water: all three start at 0.020, marked by a dot, and R p "
       "is zero at 53.1 degrees. Two more dots at 60 degrees mark R s = 0.115 and R p = 0.0043.")


def _plot(c, n, brewster):
    f = ph.Frame(c, (0, 90), (0, 1), box=(0, 0, 3.6, 2.5))
    f.axes(r"\theta_1", "R", r"^\circ", "", xticks=[0, 30, 60, 90], yticks=[0, 0.25, 0.5, 0.75, 1])
    ts = np.concatenate([np.linspace(0, 80, 161), np.linspace(80.25, 90, 40)])
    rs, rp = np.array([reflectance(t, 1.0, n) for t in ts]).T
    mean = (rs + rp) / 2

    def m(t):
        return sum(reflectance(t, 1.0, n)) / 2

    f.curve((ts, mean), color="muted", dash="dashed", width=style.CURVE)
    f.curve((ts, rp), color="ink", width=style.CURVE)
    f.curve((ts, rs), color="accent", width=style.CURVE)
    c.label(f(80.0, reflectance(80.0, 1.0, n)[0]), r"R_\mathrm{s}", pos="above left", color="accent", gap=4)
    c.label(f(84.0, reflectance(84.0, 1.0, n)[1]), r"R_\mathrm{p}", pos="below right", gap=4)
    leader(c, f(75.0, m(75.0)), f(62.0, 0.62), "mean", pos="left")
    # Brewster's angle: a short dotted mark up from the zero of R_p
    c.segment(f(brewster, 0.0), f(brewster, 0.3), color="muted", width=style.CTRL, dash="dotted")
    c.label(f(brewster, 0.3), f"{brewster:.1f}^\\circ", pos="above", gap=2.5)
    v0 = reflectance(0.0, 1.0, n)[0]
    f.point(0.0, v0, r=2.2)
    c.label(f(0.0, v0), f"{v0:.3f}", pos="above right", gap=4)
    return f


@figure("e3-06-reflectance", size=(W(1.0), 2.4), panels=2, share=False, alt=ALT)
def reflectances(a, b):
    _plot(a, N_GLASS, BREWSTER)
    a.caption = "glass"
    g = _plot(b, N_WATER, BREWSTER_W)
    rs, rp = reflectance(60.0, 1.0, N_WATER)
    g.point(60.0, rs, r=2.2)
    g.point(60.0, rp, r=2.2)
    leader(b, g(60.0, rs), g(42.0, 0.25), f"{rs:.3f}", pos="left", math_=True)
    # the value of R_p at 60 degrees goes below the axis, between the numbers 30 and 60
    b.segment(g(61.5, -0.006), g(67.0, -0.17), color="muted", width=style.CONSTR)
    b.label(g(67.0, -0.17), f"{rp:.4f}", pos="right", gap=2)
    b.caption = "water"
