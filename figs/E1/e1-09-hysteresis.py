"""E1, Chapter 9, fig:mmt-hysteresis. A model of the hysteresis loop of a soft iron, B against H, drawn to show its
parts; it is not a measurement. The branch traced with H falling is B = B_s tanh((H + H_c)/h) and the branch with H
rising is B = B_s tanh((H - H_c)/h), with h = H_c/2, so B = 0 at H = -H_c and H = +H_c and the remanence is
B_r = B_s tanh(2) = 0.96 B_s. The first magnetization curve is a mix of the two branches,
B = B_lo + w (B_hi - B_lo) with w = exp(-(H/H_c)^2)/2: it starts at the origin, stays inside the loop and meets it
near saturation (asserts). The axes carry no numbers: only the shape and the marks B_r and H_c matter."""

import numpy as np

from phb.figlib import MAIN, figure, style

BS, HC = 1.0, 1.0
HW = HC / 2
HMAX = 4.0


def hi(h):
    """The branch traced with H falling, from positive saturation."""
    return BS * np.tanh((h + HC) / HW)


def lo(h):
    """The branch traced with H rising, from negative saturation."""
    return BS * np.tanh((h - HC) / HW)


def first(h):
    w = 0.5 * np.exp(-((h / HC) ** 2))
    return lo(h) + w * (hi(h) - lo(h))


H = np.linspace(-HMAX, HMAX, 401)
H0 = np.linspace(0, HMAX, 201)
BR = float(hi(0.0))
assert abs(first(0.0)) < 1e-12
assert np.all(first(H0) <= hi(H0) + 1e-12) and np.all(first(H0) >= lo(H0) - 1e-12)
assert hi(HMAX) - first(HMAX) < 1e-3
assert abs(hi(-HC)) < 1e-12 and abs(lo(HC)) < 1e-12

ALT = ("A closed loop of B against H, wide in the middle and pinched at both ends where the iron saturates. A "
       "dashed curve starts at the origin and rises to the upper right tip of the loop. The loop crosses the "
       "vertical axis at plus and minus B r, and the horizontal axis at plus and minus H c. Arrows show that the "
       "loop is traced against the clock.")

K = 0.62   # drawing units per unit of H
KB = 1.35  # drawing units per unit of B


def p(h, b):
    return (h * K, b * KB)


@figure("e1-09-hysteresis", size=(MAIN, 2.6), alt=ALT)
def hysteresis(c):
    c.view(-3.0, 3.3, -1.75, 2.05)
    c.path([p(-HMAX - 0.3, 0), p(HMAX + 0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([p(0, -1.2), p(0, 1.25)], color="ink", width=style.AXIS, arrow="->")
    c.label(p(HMAX + 0.3, 0), "H", pos="right", gap=2)
    c.label(p(0, 1.25), "B", pos="above", gap=2)
    c.curve([p(h, b) for h, b in zip(H, hi(H))], color="accent", width=style.CURVE)
    c.curve([p(h, b) for h, b in zip(H, lo(H))], color="accent", width=style.CURVE)
    c.curve([p(h, b) for h, b in zip(H0, first(H0))], color="ink", width=style.CTRL, dash="dashed")
    # the sense of the loop: down the upper branch, up the lower branch
    for h0, f, s in ((-0.4, hi, -1), (0.4, lo, 1)):
        a, b = p(h0 + 0.12 * s, f(h0 + 0.12 * s)), p(h0 - 0.12 * s, f(h0 - 0.12 * s))
        c.arrow(b, a, color="accent", width=style.VECTOR)
    for b, txt, pos in ((BR, r"B_\mathrm{r}", "above left"), (-BR, r"-B_\mathrm{r}", "below right")):
        c.point(p(0, b), color="ink", r=1.8)
        c.label(p(0, b), txt, pos=pos)
    for h, txt, pos in ((-HC, r"-H_\mathrm{c}", "above left"), (HC, r"H_\mathrm{c}", "below right")):
        c.point(p(h, 0), color="ink", r=1.8)
        c.label(p(h, 0), txt, pos=pos)
    c.text(p(2.1, 0.4), "first curve", pos="right", color="mutedtext")
    c.path([p(2.08, 0.4), p(1.25, float(first(1.25)) - 0.02)], color="muted", width=style.GRID)
    c.text(p(HMAX, BS), "saturation", pos="above left", color="mutedtext")
