"""F2, Chapter 1, fig:msr-kilogram-drift. A sketch, not data: the drift of the copies of the kilogram.

The sketch follows the summary of Davis et al. (2016): most copies gained mass relative to the prototype, by about
50 micrograms in a century on average, with a spread between the copies of a similar size. The line is the mean of the
copies minus the prototype, growing at 0.5 ug per year from 0 at 1889, so 28.5 ug at 1946 and 51 ug at 1991
(asserted: about 50 ug in a century). The band is the spread of the copies, a half width of 25 ug at 1991. The
dashed line at zero is the prototype, which was 1 kg exactly by definition. No point of the sketch is a measured value.
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

YEARS = (1889, 1946, 1991)
RATE = 0.5                               # ug per year


def mean(t):
    return RATE * (t - 1889)


def half(t):
    return 25.0 * (t - 1889) / (1991 - 1889)


assert mean(1946) == 28.5 and mean(1991) == 51.0 and abs(mean(1989) - 50) < 1e-9
assert abs(half(1991) - 25.0) < 1e-9

ALT = ("A sketch, not data. A plot of the mass of the copies of the kilogram minus the mass of the prototype, in "
       "micrograms, against the year, from 1880 to 2000, with ticks at the comparisons of 1889, 1946 and 1991. A "
       "dashed line at zero is the prototype. A line rises from zero in 1889 to about 50 micrograms in 1991, inside a "
       "grey band that widens from nothing in 1889 to about 25 micrograms on each side in 1991.")


@figure("f2-01-kilogram-drift", size=(4.7, 2.3), alt=ALT)
def kilogram_drift(c):
    f = ph.Frame(c, (1880, 2000), (-10, 80), box=(0, 0, 3.4, 1.8))
    f.axes(r"\text{year}", r"\Delta m\;(\mu\mathrm{g})", "", xticks=YEARS, yticks=(0, 20, 40, 60, 80), grid=False)
    ts = list(range(1889, 1992, 3)) + [1991]
    up = [f(t, mean(t) + half(t)) for t in ts]
    lo = [f(t, mean(t) - half(t)) for t in reversed(ts)]
    c.region(up + lo, color="muted", k=0.85)
    c.segment(f(1880, 0), f(2000, 0), color="ink", width=style.CTRL, dash="dashed")
    c.text(f(2000, 0) + (0.05, 0), "prototype", pos="right")
    f.curve(mean, 1889, 1991, color="accent")
    c.text(f(1991, mean(1991)) + (0.08, 0.02), "mean of the copies", pos="right", color="accent")
    c.text(f(1991, mean(1991) - half(1991)) + (0.08, 0.1), "spread", pos="right", color="mutedtext")
    for t in YEARS[1:]:
        c.helper(f(t, 0), f(t, mean(t) + half(t)))
    c.text(f(1882, 76), "A sketch, not data", pos="right", color="mutedtext")
