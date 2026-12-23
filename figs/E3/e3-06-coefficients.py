"""E3, Chapter 6, fig:frs-coefficients. The Fresnel coefficients r_s, t_s, r_p and t_p of eq:frs-s and eq:frs-p
against the angle of incidence theta_1, for glass with n = 1.5168 (fresnel in _e3_06), computed, not tabulated.

(a) From air into glass, 0 to 90 degrees, y from -1 to 1: r_s falls from -0.205 to -1, r_p rises through zero at
Brewster's angle 56.6 degrees (the dot) to +1, and t_s and t_p fall from 0.795 to 0 (asserted).
(b) From glass into air, up to the critical angle 41.245 degrees (the dashed line), y from -1 to 3.2: r_s rises from
0.205 to 1, r_p passes zero at 33.4 degrees (the dot) and falls to -1, t_s grows to 2 and t_p to 2n = 3.03
(asserted; the dots at the ends). The curves are sampled more densely near the critical angle, where they are steep.

The s-coefficients are drawn in the accent colour and the p-coefficients in ink; the r curves are solid and the t
curves dashed. Each curve carries its name beside it.
"""

import numpy as np

from _e3_06 import BREWSTER, CRITICAL, N_GLASS, ZERO_IN, W, fresnel
from phb.figlib import figure, style
from phb.figlib import physics as ph

NAMES = (r"r_\mathrm{s}", r"t_\mathrm{s}", r"r_\mathrm{p}", r"t_\mathrm{p}")
LOOK = ((("accent", "solid")), ("accent", "dashed"), ("ink", "solid"), ("ink", "dashed"))
# where each name sits: (angle, side) for (a) and (b)
AT_A = ((45.0, "below"), (50.0, "below"), (84.0, "below right"), (55.0, "above"))
AT_B = ((36.0, "above left"), (20.0, "below"), None, (20.0, "above"))

_a0, _a90 = fresnel(0.0), fresnel(90.0)
assert [round(v, 3) for v in _a0] == [-0.205, 0.795, -0.205, 0.795]
assert abs(_a90[0] + 1) < 1e-12 and abs(_a90[2] - 1) < 1e-12 and abs(_a90[1]) < 1e-12 and abs(_a90[3]) < 1e-12
assert round(BREWSTER, 1) == 56.6 and round(ZERO_IN, 1) == 33.4 and round(CRITICAL, 1) == 41.2
_bc = fresnel(CRITICAL, N_GLASS, 1.0)
assert round(_bc[1], 6) == 2 and round(_bc[3], 2) == 3.03 and round(_bc[0], 6) == 1 and round(_bc[2], 6) == -1
# the curves of (b) stay inside -1 to 3.2
assert all(-1 - 1e-9 <= v <= 3.2 for t in np.linspace(0, CRITICAL, 50) for v in fresnel(t, N_GLASS, 1.0))

ALT = ("Two graphs of the Fresnel coefficients r s, t s, r p and t p against the angle of incidence theta 1, for glass. "
       "(a) From air into glass, from 0 to 90 degrees: r s falls from minus 0.205 to minus 1; r p starts at minus "
       "0.205, rises through zero at 56.6 degrees and reaches plus 1 at 90 degrees; t s and t p both start near 0.8 "
       "and fall to zero. (b) From glass into air, from 0 to the critical angle of 41.2 degrees, marked by a dashed "
       "line: r s rises from 0.205 to 1; r p falls through zero at 33.4 degrees to minus 1; t s and t p start near 1.2 "
       "and climb steeply near the critical angle, to 2 and 3.03.")


def _angles(t1):
    """0 to t1 degrees, denser near the end."""
    u = np.linspace(0, 1, 301)
    return t1 * (1 - (1 - u) ** 3) if t1 < 89 else 90 * u


def _plot(c, n1, n2, t_end, xr, yr, xticks, yticks, at):
    f = ph.Frame(c, xr, yr, box=(0, 0, 3.6, 2.5))
    f.axes(r"\theta_1", "", r"^\circ", "", xticks=xticks, yticks=yticks)
    c.segment(f(xr[0], 0), f(xr[1], 0), color="muted", width=style.CONSTR)
    ts = _angles(t_end)
    vals = np.array([fresnel(t, n1, n2) for t in ts])
    for i in range(4):
        color, dash = LOOK[i]
        f.curve((ts, vals[:, i]), color=color, dash=dash, width=style.CURVE)
        if at[i] is None:
            continue
        x, side = at[i]
        c.label(f(x, fresnel(x, n1, n2)[i]), NAMES[i], pos=side, color=color, gap=4)
    return f


@figure("e3-06-coefficients", size=(W(1.0), 2.4), panels=2, share=False, alt=ALT)
def coefficients(a, b):
    f = _plot(a, 1.0, N_GLASS, 90.0, (0, 90), (-1, 1), [0, 30, 60, 90], [-1, -0.5, 0, 0.5, 1], AT_A)
    f.point(BREWSTER, 0.0, r=2.2)
    a.label(f(BREWSTER, 0.0), r"56.6^\circ", pos="below right", gap=4)
    a.caption = "from air into glass"

    g = _plot(b, N_GLASS, 1.0, CRITICAL, (0, 45), (-1, 3.2), [0, 10, 20, 30, 40], [-1, 0, 1, 2, 3], AT_B)
    b.segment(g(CRITICAL, -1), g(CRITICAL, 3.2), color="muted", width=style.CTRL, dash="dashed")
    b.label(g(CRITICAL, 3.2), r"\theta_\mathrm{c} = 41.2^\circ", pos="above", gap=3)
    g.point(ZERO_IN, 0.0, r=2.2)
    b.label(g(ZERO_IN, 0.0), r"33.4^\circ", pos="below left", gap=4)
    # r_p is close to the zero line until it falls: its name sits below, with a leader
    b.segment(g(16.0, fresnel(16.0, N_GLASS, 1.0)[2]), g(14.0, -0.4), color="muted", width=style.CONSTR)
    b.label(g(14.0, -0.4), NAMES[2], pos="below", gap=2)
    for v, s in ((2.0, "2"), (2 * N_GLASS, "3.03")):
        g.point(CRITICAL, v, r=2.2)
        b.label(g(CRITICAL, v), s, pos="right", gap=4)
    b.caption = "from glass into air"
