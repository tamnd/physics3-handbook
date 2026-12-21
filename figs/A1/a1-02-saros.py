"""A1, Chapter 2, fig:ems-saros. Why the saros works: the whole numbers of synodic, draconic and anomalistic months
on a line of time from 6520 to 6650 days, and below it the half day around 6585.4 days enlarged, where 223 synodic,
242 draconic and 239 anomalistic months end.

The months are the mean values of the text: synodic 29.530589 d, draconic 27.212221 d, anomalistic 27.554550 d. The
program checks the products of the text, 223 x 29.530589 = 6585.321 d, 242 x 27.212221 = 6585.357 d and
239 x 27.554550 = 6585.537 d, and that the three end within 0.22 day of one another.
"""

import math

from phb.figlib import WIDE, figure, style

MONTHS = [("synodic", 29.530589, 223), ("draconic", 27.212221, 242), ("anomalistic", 27.554550, 239)]
ENDS = [n * t for _, t, n in MONTHS]
assert [round(e, 3) for e in ENDS] == [6585.321, 6585.357, 6585.537]
SPREAD = max(ENDS) - min(ENDS)
assert round(SPREAD, 2) == 0.22

T0, T1 = 6520.0, 6650.0         # the line of time, days
Z0, Z1 = 6585.25, 6585.60       # the enlarged part, days
W = 10.0                        # the width of both lines in the drawing
ROW_TOP, ROW_ZOOM = 0.75, 0.5   # the spacing of the rows of the two lines
Y_TOP, Y_ZOOM = 3.6, 0.0        # the axes of time of the two lines


def xm(t: float) -> float:
    return W * (t - T0) / (T1 - T0)


def xz(t: float) -> float:
    return W * (t - Z0) / (Z1 - Z0)


ALT = ("Three rows of tick marks on a line of time from 6520 to 6650 days, one row each for the synodic, the "
       "draconic and the anomalistic month, with a mark at the end of each whole number of months. Near 6585 days the "
       "marks of 223 synodic, 242 draconic and 239 anomalistic months fall at the same place, while the other marks "
       "do not line up. Below, the half day from 6585.25 to 6585.60 days is enlarged: the three marks fall at "
       "6585.321, 6585.357 and 6585.537 days, within 0.22 day of one another.")


def axis(c, y: float, ticks, text, x):
    c.path([(0, y), (W + 0.4, y)], color="ink", width=style.AXIS, arrow="->")
    for t, s in zip(ticks, text):
        c.tick((x(t), y), (0, 1))
        c.label((x(t), y), s, pos="below", size="footnotesize", gap=2.6, tick=True)
    c.text((W + 0.4, y), "days", pos="right", gap=3, size="footnotesize")


def rows(c, y_axis: float, row: float, x, t0: float, t1: float, numbers: bool):
    for i, (name, t, n_key) in enumerate(MONTHS):
        y = y_axis + row * (3 - i)
        c.path([(0, y), (W, y)], color="light", width=style.GRID)
        c.text((0, y), name, pos="left", gap=4)
        for n in range(math.ceil(t0 / t), math.floor(t1 / t) + 1):
            key = n == n_key
            colour = "accent" if key else "ink"
            c.segment((x(n * t), y - 0.14), (x(n * t), y + 0.14), color=colour, width=1.4 if key else 0.7)
            if numbers or key:
                c.text((x(n * t), y + 0.14), str(n), pos="above right" if not numbers else "above", gap=1.2,
                       size="footnotesize", color="accent" if key else "mutedtext")


@figure("a1-02-saros", size=(WIDE, 2.8), alt=ALT)
def saros(c):
    rows(c, Y_TOP, ROW_TOP, xm, T0, T1, numbers=True)
    axis(c, Y_TOP, range(6520, 6641, 20), [str(t) for t in range(6520, 6641, 20)], xm)
    rows(c, Y_ZOOM, ROW_ZOOM, xz, Z0, Z1, numbers=False)
    zt = [6585.3, 6585.4, 6585.5, 6585.6]
    axis(c, Y_ZOOM, zt, [f"{t:.1f}" for t in zt], xz)
    # the lines down to the enlarged part
    ytop_zoom = Y_ZOOM + 3 * ROW_ZOOM + 0.25
    xc = xm((Z0 + Z1) / 2)
    c.path([(xc, Y_TOP - 0.05), (0.0, ytop_zoom)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(xc, Y_TOP - 0.05), (W, ytop_zoom)], color="muted", width=style.CONSTR, dash="dashed")
    c.brace((xz(min(ENDS)), Y_ZOOM + 3 * ROW_ZOOM + 0.5), (xz(max(ENDS)), Y_ZOOM + 3 * ROW_ZOOM + 0.5), "0.22 d",
            math=False)
