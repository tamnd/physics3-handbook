"""F2, Chapter 7, fig:cov-opening. Two lengths read with one tape (_f2_07).

(a) A sketch, not to scale between the parts: a cloth tape along a shelf of 1.200 m and along a box of 0.800 m, with
the two lengths as dimension lines. (b) The errors of the two lengths, in mm, for the 400 simulated tapes of
_f2_07.PAIRS (seed 20261401): the scale factor of each tape is drawn from a rectangle of +-0.2 percent and each reading
adds a normal error of 0.3 mm. The dashed line through the origin has the slope 0.800/1.200. The asserts check the
printed r = 0.93 and that every point lies inside the frame.
"""

import numpy as np

from _f2_07 import L1, L2, PAIRS, R_PAIRS

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

E1 = np.array([1000 * a for a, _ in PAIRS])
E2 = np.array([1000 * b for _, b in PAIRS])
SLOPE = L2 / L1
LAB_R = f"{R_PAIRS:.2f}"
assert LAB_R == "0.93" and len(PAIRS) == 400 and (L1, L2) == (1.2, 0.8)
assert np.abs(E1).max() < 3.5 and np.abs(E2).max() < 3.5

ALT = ("Two panels. (a) A sketch of a shelf, a long plank, with a tape laid along its top, and below it a box with a "
       "second stretch of tape along its top. Dimension lines give 1.200 m for the shelf and 0.800 m for the box. "
       "(b) A scatter plot of delta 2 against delta 1, both in mm from -3.5 to 3.5, with 400 dots. The dots form a "
       "narrow cloud along a dashed line through the origin labelled slope 0.800/1.200. A note reads r = 0.93.")

K = 2.0            # drawing units per metre in (a)


def tape(c, x0, x1, y):
    """A strip of cloth tape from x0 to x1 with a tick every 0.1 m."""
    c.polygon([(x0, y), (x1, y), (x1, y + 0.12), (x0, y + 0.12)], color="accent", width=style.CTRL,
              fill=tint("accent", 0.8))
    for k in range(int(round((x1 - x0) / (0.1 * K))) + 1):
        x = x0 + 0.1 * K * k
        c.segment((x, y), (x, y + 0.06), color="accent", width=style.CTRL)


@figure("f2-07-opening", size=(FULL, 2.5), panels=2, share=False, ratios=(1.2, 1), alt=ALT)
def opening(a, b):
    w1, w2 = K * L1, K * L2
    a.polygon([(0, 1.7), (w1, 1.7), (w1, 1.85), (0, 1.85)], color="ink", width=style.VECTOR,
              fill=tint("muted", 0.6))
    tape(a, 0, w1, 1.87)
    a.label((w1, 1.77), r"\text{shelf}", pos="right", gap=4)
    a.label((w1 / 2, 1.99), r"\text{tape}", pos="above", gap=2)
    ph.dimension(a, (0, 1.7), (w1, 1.7), r"1.200\ \mathrm{m}", offset=-0.3)
    a.polygon([(0, 0), (w2, 0), (w2, 0.7), (0, 0.7)], color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    tape(a, 0, w2, 0.72)
    a.label((w2 / 2, 0.35), r"\text{box}", pos="center", gap=0)
    a.label((w2, 0.78), r"\text{tape}", pos="right", gap=4)
    ph.dimension(a, (0, 0), (w2, 0), r"0.800\ \mathrm{m}", offset=-0.3)
    a.caption = "one tape, two lengths"

    f = ph.Frame(b, (-3.5, 3.5), (-3.5, 3.5), box=(0, 0, 2.2, 2.2))
    f.axes(r"\delta_1", r"\delta_2", "mm", "mm", xticks=(-3, 0, 3), yticks=(-3, 0, 3), grid=False, over=0.12)
    f.curve(lambda x: SLOPE * x, -3.5, 3.5, color="ink", width=style.CTRL, dash="dashed")
    for x, y in zip(E1, E2):
        b.point(f(x, y), color="accent", r=0.8)
    b.label(f(-3.2, 3.0), rf"r = {LAB_R}", pos="right", gap=0)
    b.label(f(0.3, -2.7), r"\text{slope } 0.800/1.200", pos="right", gap=0)
    b.caption = "the errors of 400 simulated tapes"
