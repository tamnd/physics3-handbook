"""E2, Chapter 7, fig:nse-ktc. (a) A resistor R and a capacitor C = 10 nF in parallel, with no other parts. (b) The
root of the spectral density of the voltage on C, sqrt(4 k_B T R) / sqrt(1 + (f/f_c)^2) with f_c = 1/(2 pi R C), at
293.15 K for R = 1, 10 and 100 kohm, on log scales from 10 Hz to 1 MHz. A larger R raises the flat part as sqrt R and
moves the corner down as 1/R; the mean square, 4 k_B T R / (4 R C) = k_B T / C, is the same, 0.64 uV rms
(der:nse-ktc).
"""

import math

from _e2_02 import log_ticks
from _e2_07 import KB, T_ROOM, johnson

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C = 10e-9
RS = (1e3, 1e4, 1e5)
VRMS = math.sqrt(KB * T_ROOM / C)
for r_ in RS:
    assert abs(math.sqrt(johnson(r_) / (4 * r_ * C)) - VRMS) < 1e-15
assert abs(VRMS - 0.636e-6) < 0.001e-6
NAMES = {1: r"10\ \mathrm{Hz}", 3: r"1\ \mathrm{kHz}", 5: r"100\ \mathrm{kHz}"}


def root(lg: float, r: float) -> float:
    f = 10 ** lg
    fc = 1 / (2 * math.pi * r * C)
    return math.log10(math.sqrt(johnson(r) / (1 + (f / fc) ** 2)) / 1e-9)


def end(r: float) -> float:
    """The log frequency where the curve of r meets the bottom of the axes, 0.1 nV/sqrt(Hz), or 6."""
    if root(6, r) >= -1:
        return 6.0
    lo, hi = 1.0, 6.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if root(mid, r) >= -1 else (lo, mid)
    return lo


assert all(abs(end(r) - e) < 0.01 for r, e in zip(RS, (5.806, 5.306, 4.806)))


ALT = ("Two drawings. The first is a circuit of a resistor R and a capacitor C of 10 nanofarads side by side, joined "
       "at the top and the bottom, with a terminal marked v at the top. The second is a graph of the noise density "
       "on the capacitor, in nanovolts per root hertz on a logarithmic scale from 0.1 to 100, against the frequency "
       "from 10 hertz to 1 megahertz, also logarithmic. Three curves, for 1, 10 and 100 kilohms, are flat at 4, 13 "
       "and 40 nanovolts per root hertz, and each bends down at its corner, 16 kilohertz, 1.6 kilohertz and 160 "
       "hertz. The larger resistor is higher but ends sooner. A note says each gives 0.64 microvolts rms.")


@figure("e2-07-ktc", size=(FULL, 2.0), panels=2, ratios=(0.6, 1.4), share=False, alt=ALT)
def ktc(a, b):
    xr, xc, yt, yb = 0.0, 0.7, 1.2, 0.2
    ph.resistor(a, (xr, yt), (xr, yb), "R", size=0.55, side=-1)
    ph.capacitor(a, (xc, yt), (xc, yb), r"10\ \mathrm{nF}", side=1)
    ph.wire(a, [(xr, yt), (xc, yt), (xc + 0.3, yt)])
    ph.wire(a, [(xr, yb), (xc, yb), (xc + 0.3, yb)])
    for p in ((xc, yt), (xc, yb)):
        ph.junction(a, p)
    a.point((xc + 0.3, yt), "v", pos="right", hollow=True, r=2.0)
    a.point((xc + 0.3, yb), None, hollow=True, r=2.0)
    a.caption = "R and C"
    f = ph.Frame(b, (1, 6), (-1, 2), box=(0, 0, 2.9, 1.55))
    f.axes("f", r"\sqrt{S_V}", "", r"nV/\sqrt{Hz}", xticks=[], yticks=[-1, 0, 1, 2],
           yticklabels=["0.1", "1", "10", "100"], grid=False)
    log_ticks(b, f, 1, 6, -1, NAMES)
    for r, name in zip(RS, (r"1\ \mathrm{k}\Omega", r"10\ \mathrm{k}\Omega", r"100\ \mathrm{k}\Omega")):
        f.curve(lambda lg, r=r: root(lg, r), 1, end(r), n=200, color="accent", width=style.CURVE)
        b.label(f(1.15, root(1, r)), name, pos="above right", size="scriptsize", gap=1)
    b.label(f(6, 1.75), r"\mathrm{each}\ 0.64\ \mu\mathrm{V\ rms}", pos="left", size="footnotesize")
    b.caption = "the noise on C"
