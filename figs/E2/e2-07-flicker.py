"""E2, Chapter 7, fig:nse-flicker. The root of the spectral density of eq:nse-flicker, E_W sqrt(1 + f_c/f) with the
white floor E_W = 8 nV/sqrt Hz and the corner f_c = 100 Hz (_e2_07.flicker), on log scales from 0.1 Hz to 100 kHz.
Dashed: the two asymptotes, the floor and E_W sqrt(f_c/f), which meet at the corner (marked, 11.3 nV/sqrt Hz on the
curve). The three decades below the corner are marked off: each holds the same mean square of 1/f noise, E_W^2 f_c
ln 10 = (121 nV)^2 (_e2_07.PER_DECADE).
"""

import math

from _e2_02 import log_ticks
from _e2_07 import E_W, F_CORNER, PER_DECADE, flicker

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert abs(math.sqrt(flicker(F_CORNER)) - 11.31e-9) < 0.01e-9
assert abs(math.sqrt(flicker(0.1)) - 253.1e-9) < 0.1e-9
assert abs(PER_DECADE - 121.4e-9) < 0.1e-9
NAMES = {-1: r"0.1\ \mathrm{Hz}", 0: r"1\ \mathrm{Hz}", 1: r"10\ \mathrm{Hz}", 2: r"100\ \mathrm{Hz}",
         3: r"1\ \mathrm{kHz}", 4: r"10\ \mathrm{kHz}", 5: r"100\ \mathrm{kHz}"}


def lg_nv(s: float) -> float:
    return math.log10(math.sqrt(s) / 1e-9)


ALT = ("A graph of the noise density of an amplifier, in nanovolts per root hertz on a logarithmic scale from 1 to "
       "1000, against the frequency from 0.1 hertz to 100 kilohertz, also logarithmic. At high frequencies the curve "
       "is flat at 8 nanovolts per root hertz. Below 100 hertz it rises towards the left along a dashed line of slope "
       "one half, and reaches about 250 at 0.1 hertz. The corner at 100 hertz is marked with a dot. Small marks "
       "split the frequencies from 0.1 to 100 hertz into three decades, each labelled with the same mean square, "
       "121 nanovolts squared.")


@figure("e2-07-flicker", size=(FULL, 2.2), alt=ALT)
def flicker_fig(c):
    f = ph.Frame(c, (-1, 5), (0, 3), box=(0, 0, 3.9, 1.7))
    f.axes("f", r"\sqrt{S_V}", "", r"nV/\sqrt{Hz}", xticks=[], yticks=[0, 1, 2, 3],
           yticklabels=["1", "10", "100", "1000"], grid=False)
    log_ticks(c, f, -1, 5, 0, NAMES)
    f.curve(lambda lg: lg_nv(E_W ** 2), -1, 5, n=2, color="ink", width=style.CTRL, dash="dashed")
    f.curve(lambda lg: lg_nv(E_W ** 2 * F_CORNER / 10 ** lg), -1, 2.9, n=2, color="ink", width=style.CTRL,
            dash="dashed")
    f.curve(lambda lg: lg_nv(flicker(10 ** lg)), -1, 5, n=300, color="accent", width=style.CURVE)
    c.point(f(2, lg_nv(flicker(F_CORNER))), r"f_\mathrm{c}", pos="above right")
    c.label(f(4.9, lg_nv(E_W ** 2)), r"8\ \mathrm{nV}/\sqrt{\mathrm{Hz}}", pos="above left", size="footnotesize")
    y = 2.75
    for k in (-1, 0, 1, 2):
        c.path([f(k, y - 0.08), f(k, y + 0.08)], color="ink", width=style.CTRL)
    c.path([f(-1, y), f(2, y)], color="ink", width=style.CTRL)
    for k in (-1, 0, 1):
        c.label(f(k + 0.5, y), r"(121\ \mathrm{nV})^2", pos="above", size="scriptsize", gap=1.5)
    c.label(f(3.0, 1.55), r"S_V = S_\mathrm{w}\,(1 + f_\mathrm{c}/f)", pos="right", size="footnotesize")
