"""F2, Chapter 3: the readings and the small drawing helpers that the figures of the chapter share.

The timings are simulated readings, as the text says: a pendulum whose period, as the phone records it, is 1.7952 s,
timed by hand with an independent normal error of 0.05 s at each click and the timing rounded to 0.01 s (seed
20261222). The twenty timings of one swing and of ten swings are written out here, as the text prints them, and their
statistics are asserted to the digits of the text.
"""

import math

import numpy as np

from phb.figlib import style, tint

T_PHONE = 1.7952                 # s, the period from the phone
SIG_CLICK = 0.05                 # s, the scatter of one click
SIG = math.sqrt(2) * SIG_CLICK   # s, the scatter of one timing, 0.0707 s

ONE = [1.76, 1.74, 1.75, 1.81, 1.59, 1.88, 1.78, 1.86, 1.77, 1.80,
       1.77, 1.91, 1.84, 1.91, 1.83, 1.80, 1.80, 1.73, 1.85, 1.75]
TEN = [18.0, 17.99, 17.98, 17.96, 18.05, 17.99, 18.0, 17.83, 18.02, 17.97,
       17.99, 18.07, 17.95, 17.85, 17.99, 17.91, 17.97, 17.91, 17.96, 18.08]


def stats(x):
    """The mean, the experimental standard deviation and the standard deviation of the mean."""
    x = np.asarray(x, float)
    s = float(x.std(ddof=1))
    return float(x.mean()), s, s / math.sqrt(x.size)


assert round(SIG, 4) == 0.0707
_m, _s, _u = stats(ONE)
assert (round(_m, 4), round(_s, 6), round(_u, 6)) == (1.7965, 0.072712, 0.016259)
_m, _s, _u = stats(ONE[:10])
assert (round(_m, 3), round(_s, 6), round(_u, 6)) == (1.774, 0.07919, 0.025042)
_m, _s, _u = stats(TEN)
assert (round(_m, 4), round(_s, 6), round(_u, 6)) == (17.9735, 0.063268, 0.014147)


def timings(rng, n, swings=1):
    """n simulated hand timings of `swings` swings, rounded to 0.01 s."""
    e = rng.normal(0, SIG_CLICK, (2, n))
    return np.round(swings * T_PHONE + e[0] - e[1], 2)


def stack(xs, d):
    """The level of each dot of a dot plot: a dot goes to the lowest level with no dot closer than d."""
    levels, out = [], []
    for x in xs:
        k = 0
        while any(abs(x - y) < d - 1e-9 for y in (levels[k] if k < len(levels) else [])):
            k += 1
        if k == len(levels):
            levels.append([])
        levels[k].append(x)
        out.append(k)
    return out


def dotplot(c, f, xs, y0, dy, d, **kw):
    """A dot plot in the frame f: one dot for each value, stacked upwards from y0 by dy (data units) when two values
    lie closer than d."""
    for x, k in zip(xs, stack(list(xs), d), strict=True):
        f.point(x, y0 + k * dy, **kw)
    return max(stack(list(xs), d)) + 1 if len(xs) else 0


def hbar(c, f, x0, x1, n, color="series1", k=0.7):
    """A bar of a histogram from x0 to x1 with the height n, in the frame f."""
    c.polygon([f(x0, 0), f(x1, 0), f(x1, n), f(x0, n)], color=color, width=style.CTRL, fill=tint(color, k))


def logticks(c, f, ticks, axis, fmt=None, **kw):
    """Ticks with their numbers on a logarithmic axis of a frame whose data are log10 values."""
    for t in ticks:
        lab = fmt(t) if fmt else (f"{t:g}")
        if axis == "x":
            p = f(math.log10(t), f.yr[0])
            c.tick(p, (0, 1))
            c.label(p, lab, pos="below", size="footnotesize", gap=2.6, tick=True)
        else:
            p = f(f.xr[0], math.log10(t))
            c.tick(p, (1, 0))
            c.label(p, lab, pos="left", size="footnotesize", gap=2.6, tick=True)
