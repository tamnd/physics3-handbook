"""Q1, Chapter 4, fig:pho-h-values. Values of Planck's constant: Planck's fit of 1901, Millikan's value of 1916 with
his e, and the least-squares slope of his Table I times the exact e and times his e, with one standard error of the
slope; the dashed line is the exact value of the SI."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_04b import E_MILLIKAN, FIT, H, E  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402
from phb.figlib import physics as ph  # noqa: E402

ALT = ("A horizontal axis of h from 6.5 to 6.8 times 10 to the minus 34 joule seconds, with four rows of dots. "
       "From top to bottom: Planck 1901 at 6.55; Millikan 1916 with his e at 6.569; this fit of his data with the "
       "exact e at 6.683 with an error bar from 6.592 to 6.774; and the fit with Millikan's e at 6.642 with an "
       "error bar of the same length. A vertical dashed line at 6.626 is labelled exact.")

SLOPE, SLOPE_ERR = FIT[1] * 1e-14, FIT[3] * 1e-14
ROWS = (("Planck 1901", 6.55, 0.0), ("Millikan 1916", 6.569, 0.0),
        ("fit, exact $e$", E * SLOPE / 1e-34, E * SLOPE_ERR / 1e-34),
        ("fit, Millikan's $e$", E_MILLIKAN * SLOPE / 1e-34, E_MILLIKAN * SLOPE_ERR / 1e-34))

assert [f"{v:.3f}" for _, v, _ in ROWS[2:]] == ["6.683", "6.642"]
assert f"{ROWS[2][1] - ROWS[2][2]:.3f}" == "6.592" and f"{ROWS[2][1] + ROWS[2][2]:.3f}" == "6.774"


@figure("q1-04-h-values", size=(FULL, 1.9), alt=ALT)
def h_values(c):
    g = ph.Frame(c, (6.5, 6.8), (0, 4.4), box=(0, 0, 4.0, 1.7))
    c.path([g(6.5, 0), g(6.8, 0) + (0.15, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in (6.5, 6.55, 6.6, 6.65, 6.7, 6.75, 6.8):
        c.tick(g(t, 0), (0, 1))
        c.label(g(t, 0), f"{t:.2f}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label(g(6.8, 0) + (0.15, 0), r"h\;(10^{-34}\ \mathrm{J\,s})", pos="right", gap=3)
    hx = H / 1e-34
    c.segment(g(hx, 0), g(hx, 4.2), color="muted", width=style.CTRL, dash="dashed")
    c.text(g(hx, 4.2), "exact", pos="above")
    for k, (name, v, err) in enumerate(ROWS):
        y = 3.6 - 1.0 * k
        if err:
            g.errorbars([v], [y], xerr=[err], color="accent", r=2.2)
        else:
            g.point(v, y, color="accent", r=2.2)
        c.text(g(6.5, y), name, pos="left")
