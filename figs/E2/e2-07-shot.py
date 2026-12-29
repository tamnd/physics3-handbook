"""E2, Chapter 7, fig:nse-shot. The root of the noise current spectral density against the current, on log scales from
1 pA to 10 uA: the shot noise sqrt(2 e I), a line of slope one half; the Johnson noise sqrt(4 k_B T / R) of R = 1 Mohm
at 293.15 K, a flat floor at 0.127 pA/sqrt Hz; and the root of their sum, thin. They cross at I = 2 k_B T/(e R) =
50.5 nA (marked); the point of ex:nse-shot-microamp, 1 uA and 0.566 pA/sqrt Hz, is marked too.
"""

import math

from _e2_02 import log_ticks
from _e2_07 import KB, QE, T_ROOM, shot

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R = 1e6
FLOOR = 4 * KB * T_ROOM / R                  # A^2/Hz
I_X = FLOOR / (2 * QE)
assert abs(math.sqrt(FLOOR) - 0.1272e-12) < 0.0005e-12 and abs(I_X - 50.5e-9) < 0.1e-9
NAMES = {-12: r"1\ \mathrm{pA}", -10: r"100\ \mathrm{pA}", -8: r"10\ \mathrm{nA}", -6: r"1\ \mu\mathrm{A}"}


def lg_pa(s: float) -> float:
    """log10 of the root of a density s (A^2/Hz) in pA/sqrt Hz."""
    return math.log10(math.sqrt(s) / 1e-12)


ALT = ("A graph of the noise current density, in picoamperes per root hertz on a logarithmic scale from 0.0001 to 10, "
       "against the current from 1 picoampere to 10 microamperes, also logarithmic. A straight line for the shot "
       "noise rises across the graph, one decade up for each two decades of current. A flat line at 0.127 for the "
       "Johnson noise of 1 megohm crosses it at 50.5 nanoamperes, where a dot is marked. A thin curve for the total "
       "follows the flat line at the left and the rising line at the right. A second dot marks 1 microampere and "
       "0.566 picoamperes per root hertz.")


@figure("e2-07-shot", size=(FULL, 2.2), alt=ALT)
def shot_fig(c):
    f = ph.Frame(c, (-12, -5), (-4, 1), box=(0, 0, 3.9, 1.75))
    f.axes("I", r"\sqrt{S_I}", "", r"pA/\sqrt{Hz}", xticks=[], yticks=[-4, -3, -2, -1, 0, 1],
           yticklabels=["0.0001", "0.001", "0.01", "0.1", "1", "10"], grid=False)
    log_ticks(c, f, -12, -5, -4, NAMES)
    f.curve(lambda lg: lg_pa(shot(10 ** lg)), -12, -5, n=50, color="accent", width=style.CURVE)
    f.curve(lambda lg: lg_pa(FLOOR), -12, -5, n=2, color="ink", width=style.CURVE)
    f.curve(lambda lg: lg_pa(shot(10 ** lg) + FLOOR), -12, -5, n=200, color="ink", width=style.CTRL, dash="dashed")
    lx = math.log10(I_X)
    c.path([f(lx, -4), f(lx, lg_pa(FLOOR))], color="muted", dash="dashed", width=style.CTRL)
    c.point(f(lx, lg_pa(FLOOR)), r"50.5\ \mathrm{nA}", pos="below right")
    c.point(f(-6, lg_pa(shot(1e-6))), r"0.566\ \mathrm{pA}/\sqrt{\mathrm{Hz}}", pos="above left")
    c.label(f(-11.9, lg_pa(FLOOR)), r"\mathrm{Johnson},\ 1\ \mathrm{M}\Omega", pos="above right",
            size="footnotesize")
    c.label(f(-10.5, lg_pa(shot(10 ** -10.5))), r"\mathrm{shot},\ \sqrt{2eI}", pos="below right",
            size="footnotesize")
