"""Q1, Chapter 4, fig:pho-pmt. A photomultiplier tube, a scheme not to scale: a photon frees an electron from the
photocathode; ten dynodes, each about 100 V above the one before, multiply the electrons, and the anode collects
the pulse."""

import sys

sys.path.insert(0, "figs/Q1")

from _q1_04b import wavy  # noqa: E402

from phb.figlib import FULL, figure, style  # noqa: E402

ALT = ("A scheme of a long glass tube. On the left a window with a thin layer labelled photocathode; a wavy arrow "
       "labelled photon enters through it. Inside, ten small curved plates labelled dynodes sit in two staggered "
       "rows, upper and lower, from left to right. A zigzag path of arrows, labelled electrons, runs from the "
       "cathode to the first dynode and on from dynode to dynode, the number of arrows growing along the tube. On "
       "the right a plate labelled anode collects them. Below the tube a row of labels gives the voltages 0, 100, "
       "200 and so on up to 1100 volts.")

UP, DOWN = 0.55, -0.45
DYN = [(1.3 + 0.7 * k, DOWN if k % 2 == 0 else UP) for k in range(10)]
CATH, ANODE = (0.3, 0.05), (8.6, 0.05)
R = 0.3   # the radius of a dynode cup


def surf(k, x):
    """The height of the face of dynode k at x: a lower cup opens upwards, an upper cup downwards."""
    x0, y0 = DYN[k]
    h = R - (R * R - (x - x0) ** 2) ** 0.5 + 0.02
    return y0 + h if y0 < 0 else y0 - h


@figure("q1-04-pmt", size=(FULL, 2.1), alt=ALT)
def pmt(c):
    c.rounded_rect(0.0, -1.0, 9.0, 1.1, 0.4, color="ink", width=style.VECTOR)
    c.segment((CATH[0], -0.7), (CATH[0], 0.8), color="accent", width=2.0)
    c.text((CATH[0], 1.1), "photocathode", pos="above right")
    wavy(c, (-1.3, 0.05), (CATH[0] - 0.05, 0.05), color="accent", width=style.VECTOR)
    c.text((-1.3, 0.05), "photon", pos="above right", color="accent")
    for x, y in DYN:
        if y < 0:
            c.arc((x, y + R), R, 230, 310, color="ink", width=1.4)
        else:
            c.arc((x, y - R), R, 50, 130, color="ink", width=1.4)
    c.text((DYN[5][0], UP + 0.06), "dynodes", pos="above", gap=2)
    c.segment((ANODE[0], -0.6), (ANODE[0], 0.7), color="ink", width=2.0)
    c.text((ANODE[0], 1.1), "anode", pos="above")
    for k in range(11):   # bundle k runs from the cathode (k = 0) or dynode k - 1 to dynode k or the anode (k = 10)
        n = 1 + k // 2
        for j in range(n):
            d = (j - (n - 1) / 2) * 0.05
            if k == 0:
                p = (CATH[0] + 0.05, CATH[1])
            else:
                x = DYN[k - 1][0] + 0.03 + d
                p = (x, surf(k - 1, x))
            if k == 10:
                q = (ANODE[0] - 0.04, ANODE[1] + 1.6 * d)
            else:
                x = DYN[k][0] - 0.03 + d
                q = (x, surf(k, x))
            c.arrow(p, q, color="accent", width=style.CTRL)
    c.text((CATH[0] + 0.12, 0.12), "electrons", pos="above right", gap=2, color="accent")
    xs = [CATH[0]] + [x for x, _ in DYN] + [ANODE[0]]
    for k, x in enumerate(xs):
        c.text((x, -1.0), f"{100 * k}" + (" V" if k in (0, 11) else ""), pos="below", size="footnotesize")
