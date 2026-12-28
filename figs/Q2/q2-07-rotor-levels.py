"""Q2, Chapter 7, fig:agm-rotor-levels. The levels of carbon monoxide as a turning stick, and its measured lines.
"""

import os
import sys

from phb.figlib import FULL, figure, style

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _q2_07b import CO1, H  # noqa: E402

from _q2_07 import CO  # noqa: E402

EV = 1.602176634e-19
B = H * CO1 / 2 / EV * 1000  # meV
SHOWN = [(l, f / 1000) for l, f in CO if l <= 5]
assert abs(2 * B - 0.4767) < 5e-5 and [f"{f:.1f}" for _, f in SHOWN] == ["115.3", "230.5", "345.8", "461.0", "576.3"]
ALT = ("Picture a: six levels at 0, 0.48, 1.43, 2.86, 4.77 and 7.15 millielectronvolts, for l from 0 to 5. The numbers of states at the "
       "right are 1, 3, 5, 7, 9 and 11. A red arrow goes from each level down to the next one. Picture b: a line of the "
       "frequency from 0 to 600 gigahertz with five red lines of the same distance, at 115.3, 230.5, 345.8, 461.0 and 576.3.")


@figure("q2-07-rotor-levels", size=(FULL, 2.9), panels=2, share=False, alt=ALT)
def rotor(a, b):
    a.view(-1.1, 4.6, -0.85, 5.1)
    b.view(-0.3, 5.4, -0.85, 5.1)
    k = 4.3 / 7.5
    a.arrow((0, 0), (0, 4.6), color="ink", width=style.AXIS)
    a.label((0, 4.6), r"E\ (\mathrm{meV})", pos="above right", size="footnotesize", gap=2)
    for e in (0, 2, 4, 6):
        a.tick((0, k * e), (1, 0))
        a.label((0, k * e), str(e), pos="left", size="footnotesize", gap=3, tick=True)
    for l in range(6):
        y = k * B * l * (l + 1)
        a.segment((0.9, y), (3.1, y), color="ink", width=style.CURVE)
        a.label((0.9, y), (f"l = {l}" if l == 5 else str(l)), pos="left", size="footnotesize", gap=2)
        a.label((3.1, y), str(2 * l + 1), pos="right", size="footnotesize", gap=4)
        if l:
            x = 1.1 + 0.36 * l
            a.arrow((x, y), (x, k * B * l * (l - 1)), color="accent", width=style.VECTOR)
    x0, w = 0.1, 4.7 / 600
    b.arrow((x0, 0), (x0 + 5.1, 0), color="ink", width=style.AXIS)
    b.label((x0 + 2.35, -0.4), r"\nu\ (\mathrm{GHz})", pos="below", size="footnotesize", gap=2)
    for f in range(0, 601, 200):
        b.tick((x0 + w * f, 0), (0, 1))
        b.label((x0 + w * f, 0), str(f), pos="below", size="footnotesize", gap=3, tick=True)
    for i, (l, f) in enumerate(SHOWN):
        top = 2.6
        b.segment((x0 + w * f, 0), (x0 + w * f, top), color="accent", width=style.CURVE)
        b.label((x0 + w * f, top), f"{f:.1f}", pos="above", size="footnotesize", gap=3)
        b.label((x0 + w * f, top + 0.42), rf"{l} \to {l - 1}", pos="above", size="footnotesize", gap=3)
    a.caption, b.caption = "the levels", "the lines"
