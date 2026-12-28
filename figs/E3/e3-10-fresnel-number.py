"""E3, Chapter 10, fig:dif-fresnel-number. The irradiance behind a long slit of width a = 1.0 mm (half-width
b = 0.50 mm) lit straight on by red light, LAM = 650 nm, on a screen at L = 0.10, 1.0 and 10 m, against the
distance X from the axis. The field is the Fresnel form of eq:dif-huygens-fresnel for a slit,
    E(X) proportional to integral_{-b}^{b} exp(-i pi (X - x')^2 / (lambda L)) dx',
summed by Simpson's rule (slit_fresnel of _e3_10; a doubled number of points changes it by less than 1e-6,
asserted). The irradiance is in units of the irradiance with no screen; each panel has its own vertical scale (no
numbers on it), and a grey band from -0.5 to 0.5 mm marks the slit. The Fresnel numbers b^2/(lambda L) are 3.85,
0.385 and 0.0385 (asserted). Checked shapes (asserted):
(a) L = 0.10 m, X from -1.5 to 1.5 mm: a flat top as wide as the slit, with ripples. Inside |X| < 0.4 mm the mean
    is within 0.15 of 1, at the edges X = +-0.5 mm the irradiance is between 0.15 and 0.45 (near 1/4), and beyond
    |X| = 0.75 mm it stays below 0.05.
(b) L = 1.0 m, X from -2.5 to 2.5 mm: one hump, highest at X = 0 and falling without a dip to its foot, the
    first minima at X = +-0.65 mm (within 0.05 mm), so the hump is 1.3 mm wide at its foot, about as wide as the
    slit (its full width at half height is 0.60 mm); the bumps beside it stay below 0.1 of its top.
(c) L = 10 m, X from -15 to 15 mm: the far pattern; its first zeros lie within 0.3 mm of lambda L / a = 6.5 mm, so
    the central band is 13 mm wide.
"""

import numpy as np

from _e3_10 import LAM, W, slit_fresnel
from phb.figlib import figure, style
from phb.figlib import physics as ph

B = 0.50e-3
CASES = [(0.10, 1.5, [-1, 0, 1], "0.10"), (1.0, 2.5, [-2, -1, 0, 1, 2], "1.0"), (10.0, 15.0, [-10, 0, 10], "10")]
NF = [B ** 2 / (LAM * L) for L, *_ in CASES]
assert [round(NF[0], 2), round(NF[1], 3), round(NF[2], 4)] == [3.85, 0.385, 0.0385]
NX = 601


def curve(L, xr):
    xs = np.linspace(-xr, xr, NX)
    return xs, slit_fresnel(xs * 1e-3, B, LAM, L)


DATA = [curve(L, xr) for L, xr, *_ in CASES]
for (L, xr, *_), (xs, ys) in zip(CASES, DATA):
    assert np.max(np.abs(slit_fresnel(xs[::10] * 1e-3, B, LAM, L, n=8000) - ys[::10])) < 1e-6

# (a) a flat top with ripples
xs, ys = DATA[0]
assert abs(np.mean(ys[np.abs(xs) < 0.4]) - 1) < 0.15
assert all(0.15 < v < 0.45 for v in np.interp([-0.5, 0.5], xs, ys))
assert np.max(ys[np.abs(xs) > 0.75]) < 0.05
# (b) one hump
xs, ys = DATA[1]
mid = len(xs) // 2
near = (xs >= 0) & (xs < 0.8)
FOOT = xs[near][np.argmin(ys[near])]
inner = ys[(xs >= 0) & (xs <= FOOT)]
assert np.argmax(ys) == mid and np.all(np.diff(inner) < 0) and abs(FOOT - 0.65) < 0.05
x_half = np.interp(-ys[mid] / 2, -inner, xs[(xs >= 0) & (xs <= FOOT)])
assert round(2 * x_half, 1) == 0.6 and np.max(ys[np.abs(xs) > FOOT]) < 0.1 * ys[mid]
# (c) the far pattern: the first zeros near 6.5 mm
xs, ys = DATA[2]
right = (xs > 3) & (xs < 9)
X0 = xs[right][np.argmin(ys[right])]
assert abs(X0 - LAM * 10.0 / (2 * B) * 1e3) < 0.3 and round(LAM * 10.0 / (2 * B) * 1e3, 1) == 6.5

ALT = ("Three graphs of the irradiance behind a slit 1.0 mm wide, against the distance X from the axis, each on its "
       "own vertical scale, with a grey band that marks the width of the slit. (a) At 0.10 m, Fresnel number 3.85: "
       "a flat top as wide as the slit, with ripples on it, and steep sides at the edges of the band. (b) At 1.0 m, "
       "Fresnel number 0.385: one smooth hump, about as wide as the slit, with small bumps beside it. (c) At "
       "10 m, Fresnel number 0.0385, on a scale ten times wider: the far pattern, a central band 13 mm wide between "
       "two zeros, with weak bands beside it.")


# 0.08 in narrower than W(1.0): the axis name of (c) sets slightly wider than figlib reckons, and the svg
# must stay within 381.2 pt
@figure("e3-10-fresnel-number", size=(W(1.0) - 0.08, 1.75), panels=3, share=False, alt=ALT)
def fresnel_number(*cs):
    for c, (L, xr, ticks, ltxt), (xs, ys), nf in zip(cs, CASES, DATA, ("3.85", "0.385", "0.0385")):
        top = 1.55 * np.max(ys)
        f = ph.Frame(c, (-xr, xr), (0, top), box=(0.0, 0.0, 1.45, 1.15))
        c.path([f(-0.5, 0), f(0.5, 0), f(0.5, top), f(-0.5, top)], color=None, closed=True, fill="muted!25")
        f.axes("X", "I", "mm", xticks=ticks, yticks=[], grid=False, over=(0.15, 0.1), yat=-xr)
        f.curve((xs, ys), color="accent", width=style.CURVE)
        c.label(f(xr, top), rf"L = {ltxt}\ \mathrm{{m}}", pos="below left", gap=1)
        c.caption = rf"$N_\mathrm{{F}} = {nf}$"
