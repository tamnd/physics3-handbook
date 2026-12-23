"""Q1, Chapter 8, fig:bhr-levels. The energy levels of hydrogen E_n = -hcR_inf/n^2 (eq:bhr-energy, the nucleus at
rest), hcR_inf = 13.6057 eV from the CODATA 2022 constants, for n = 1 to 12, with the ionization limit at 0. Arrows
show the jumps of the Lyman (n = 2 to 6 down to 1), Balmer (3 to 7 down to 2) and Paschen (4 to 8 down to 3) series.
The program checks the three lowest levels that the alt text names.
"""

from _q1_01 import A_0, C, E, H

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A diagram of horizontal lines, the levels of hydrogen, on a vertical axis of the energy from minus 14 eV to 0."
       " The lowest line, n equals 1, is at minus 13.6 eV. Above it are n equals 2 at minus 3.4 eV, n equals 3 at "
       "minus 1.5 eV and more lines that crowd below a dashed line at 0 eV labelled ionization. Downward arrows from "
       "the higher levels end on n equals 1 in a group labelled Lyman, ultraviolet, on n equals 2 in a group labelled"
       " Balmer, visible, and on n equals 3 in a group labelled Paschen, infrared.")

ALPHA = 7.2973525643e-3                     # the fine-structure constant, CODATA 2022
RY = H * C * ALPHA / (4 * 3.141592653589793 * A_0) / E      # hcR_inf in eV
assert f"{RY:.4f}" == "13.6057"
LEVEL = {n: -RY / n ** 2 for n in range(1, 13)}
assert [f"{LEVEL[n]:.1f}" for n in (1, 2, 3)] == ["-13.6", "-3.4", "-1.5"]
GROUPS = [("Lyman", "ultraviolet", 1, range(2, 7), 1.2, "series1"),
          ("Balmer", "visible", 2, range(3, 8), 4.6, "series2"),
          ("Paschen", "infrared", 3, range(4, 9), 7.6, "series3")]


@figure("q1-08-levels", size=(FULL, 3.0), alt=ALT)
def levels(c):
    g = ph.Frame(c, (0, 10), (-14, 0), box=(0, 0, 10.0, 6.0))
    c.path([g(0, -14), g(0, 0) + (0, 0.45)], color="ink", width=style.AXIS, arrow="->")
    for y in range(-14, 1, 2):
        c.tick(g(0, y), (1, 0))
        c.label(g(0, y), str(y), pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label(g(0, 0) + (0, 0.45), r"E\ (\mathrm{eV})", pos="right", gap=4)
    for n, y in LEVEL.items():
        c.segment(g(0.3, y), g(9.4, y), color="ink", width=style.CURVE if n <= 3 else style.CONSTR)
    c.segment(g(0.3, 0), g(9.4, 0), color="muted", width=style.CTRL, dash="dashed")
    c.text(g(9.4, 0), "ionization", pos="right", size="footnotesize", gap=3)
    for n in (1, 2, 3, 4):
        c.label(g(9.4, LEVEL[n]), rf"n = {n}", pos="right", size="footnotesize", gap=3)
    for name, band, low, ups, x, col in GROUPS:
        for i, up in enumerate(ups):
            c.arrow(g(x + 0.28 * i, LEVEL[up]), g(x + 0.28 * i, LEVEL[low]), color=col, width=style.VECTOR)
        mid = x + 0.28 * (len(ups) - 1) / 2
        c.text(g(mid, LEVEL[low]), name, pos="below", size="footnotesize", gap=3, color=col)
        c.text(g(mid, LEVEL[low]) + (0, -0.27), band, pos="below", size="footnotesize", gap=3, color=col)
