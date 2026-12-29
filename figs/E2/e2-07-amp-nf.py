"""E2, Chapter 7, fig:nse-amp-nf. The noise figure 10 log10 F of eq:nse-noise-figure against the source resistance,
on a log scale from 10 ohm to 1 Gohm, for the OPA2134 and the NE5534A at 1 kHz (_e2_07.noise_factor). Each curve has
its least value at R_opt = e_n / i_n (eq:nse-ropt): 0.70 dB at 8.75 kohm for the NE5534A and 0.013 dB at 2.67 Mohm
for the OPA2134, both marked. The dot at 10 kohm, 1.46 dB, is the OPA2134 of ex:nse-noise-figure.
"""

import math

from _e2_02 import log_ticks
from _e2_07lab import NE, OPA, db, noise_factor, r_opt

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Y1 = 20.0
NAMES = {1: r"10\ \Omega", 3: r"1\ \mathrm{k}\Omega", 5: r"100\ \mathrm{k}\Omega", 7: r"10\ \mathrm{M}\Omega",
         9: r"1\ \mathrm{G}\Omega"}
assert abs(db(noise_factor(OPA, 1e4)) - 1.46) < 0.005 and abs(db(noise_factor(NE, 8.75e3)) - 0.70) < 0.005


def span(chip) -> tuple[float, float]:
    """The range of log10 R_s within 1..9 where the noise figure of the chip stays below Y1."""
    g = lambda lg: db(noise_factor(chip, 10 ** lg)) - Y1   # noqa: E731
    m = math.log10(r_opt(chip))

    def root(a, b):
        for _ in range(60):
            c = (a + b) / 2
            a, b = (c, b) if (g(a) > 0) == (g(c) > 0) else (a, c)
        return (a + b) / 2
    lo = 1.0 if g(1.0) <= 0 else root(1.0, m)
    hi = 9.0 if g(9.0) <= 0 else root(m, 9.0)
    return lo, hi


ALT = ("A graph of the noise figure in decibels, from 0 to 20, against the source resistance from 10 ohms to 1 "
       "gigohm on a logarithmic scale. Two U-shaped curves. The curve of the NE5534A has its bottom at 0.7 decibels "
       "near 9 kilohms and rises steeply on both sides, to 19 decibels at 10 ohms and 20 decibels at 10 "
       "megohms. The curve of the OPA2134 lies to the right: it falls from 20 decibels near 30 ohms to almost zero "
       "near 3 megohms, and rises again to 2 decibels at 1 gigohm. A dot on it marks 1.46 decibels at 10 kilohms.")


@figure("e2-07-amp-nf", size=(FULL, 2.2), alt=ALT)
def amp_nf(c):
    f = ph.Frame(c, (1, 9), (0, Y1), box=(0, 0, 3.9, 1.75))
    f.axes(r"R_\mathrm{s}", r"\mathrm{NF}", "", "dB", xticks=[], yticks=[0, 5, 10, 15, 20], grid=False)
    log_ticks(c, f, 1, 9, 0, NAMES)
    for chip, col in ((OPA, "accent"), (NE, "ink")):
        lo, hi = span(chip)
        f.curve(lambda lg, chip=chip: db(noise_factor(chip, 10 ** lg)), lo, hi, n=300, color=col, width=style.CURVE)
    xn, yn = math.log10(r_opt(NE)), db(noise_factor(NE, r_opt(NE)))
    c.point(f(xn, yn), hollow=True)
    xo = math.log10(r_opt(OPA))
    c.point(f(xo, db(noise_factor(OPA, r_opt(OPA)))), hollow=True)
    y4 = db(noise_factor(OPA, 1e4))
    c.point(f(4, y4))
    c.path([f(4.1, 6.6), f(4.01, y4 + 0.45)], color="muted", width=style.CTRL)
    c.label(f(3.95, 7.3), r"1.46\ \mathrm{dB}", pos="right", size="footnotesize")
    c.text(f(6.75, 14.0), "NE5534A", pos="right", size="footnotesize")
    c.text(f(6.75, 12.2), "least 0.70 dB", pos="right", size="footnotesize")
    c.text(f(6.9, 4.6), "OPA2134", pos="right", size="footnotesize", color="accent")
    c.text(f(6.9, 2.8), "least 0.013 dB", pos="right", size="footnotesize", color="accent")
