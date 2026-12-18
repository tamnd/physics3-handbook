"""M1, Chapter 5, fig:staging. One stage against two, with the same fuel and the same payload."""

import math

from phb.figlib import FULL, figure, style, tint

from _m1_05 import STAGE1, STAGE2, U_EX, num

ALT = ("Two rows of mass columns, the height of each in proportion to its mass. Top: one stage burns from 21 t to "
       "3 t and reaches 5.06 km/s. Bottom: two stages; the first burns from 21 t to 7.5 t and drops 1.5 t of empty "
       "tanks, then the second burns from 6 t to 1.5 t. The two stages reach 6.28 km/s.")

K = 0.12  # cm of drawing for 1 t
W = 0.7


def column(c, x, y, parts):
    """A column of blocks from the bottom up: parts is a list of (mass in t, kind)."""
    fills = {"fuel": tint("series1", 0.6), "dry": tint("muted", 0.45), "pay": tint("series2", 0.4)}
    for m, kind in parts:
        c.polygon([(x, y), (x + W, y), (x + W, y + K * m), (x, y + K * m)], color="ink", width=style.CTRL,
                  fill=fills[kind])
        y += K * m
    return y


def step(c, x0, x1, y, dv):
    c.arrow((x0, y), (x1, y), color="ink", width=style.CTRL, label=f"+{num(dv, 2)}", pos="above", at=0.5)


@figure("m1-05-staging", size=(FULL, 3.2), alt=ALT)
def staging(c):
    # one stage: 18 t fuel, 2 t dry, 1 t payload
    y = 3.6
    c.text((-0.3, y + 1.26), "one stage", pos="left")
    column(c, 0.0, y, [(2, "dry"), (18, "fuel"), (1, "pay")])
    column(c, 3.2, y, [(2, "dry"), (1, "pay")])
    step(c, 1.0, 3.0, y + 0.3, U_EX * math.log(7))
    c.label((0.35, y), "21\\,\\mathrm{t}", pos="below")
    c.label((3.55, y), "3\\,\\mathrm{t}", pos="below")
    c.text((4.3, y + 0.2), f"{num(STAGE1, 2)} km/s", pos="right")
    # two stages: stage 1 of 13.5 t fuel and 1.5 t dry; stage 2 of 4.5 t fuel and 0.5 t dry; payload 1 t
    y = 0.4
    c.text((-0.3, y + 1.26), "two stages", pos="left")
    column(c, 0.0, y, [(1.5, "dry"), (13.5, "fuel"), (0.5, "dry"), (4.5, "fuel"), (1, "pay")])
    column(c, 2.4, y, [(1.5, "dry"), (0.5, "dry"), (4.5, "fuel"), (1, "pay")])
    column(c, 4.8, y, [(0.5, "dry"), (4.5, "fuel"), (1, "pay")])
    column(c, 7.2, y, [(0.5, "dry"), (1, "pay")])
    step(c, 1.0, 2.2, y + 0.3, U_EX * math.log(21 / 7.5))
    c.arrow((3.2, y + 0.1), (4.6, y + 0.1), color="muted", width=style.CTRL, dash="dashed")
    c.text((3.9, y - 0.05), "drop", pos="below", color="muted")
    step(c, 5.7, 7.0, y + 0.3, U_EX * math.log(4))
    for x, m in ((0.35, "21"), (2.75, "7.5"), (5.15, "6"), (7.55, "1.5")):
        c.label((x, y), m + "\\,\\mathrm{t}", pos="below")
    c.text((8.1, y + 0.2), f"{num(STAGE2, 2)} km/s", pos="right")
    # the key
    for i, (kind, word) in enumerate((("pay", "payload"), ("dry", "tanks and engines"), ("fuel", "fuel"))):
        fills = {"fuel": tint("series1", 0.6), "dry": tint("muted", 0.45), "pay": tint("series2", 0.4)}
        yy = 5.6 - 0.45 * i
        c.polygon([(6.0, yy), (6.3, yy), (6.3, yy + 0.25), (6.0, yy + 0.25)], color="ink", width=style.CTRL,
                  fill=fills[kind])
        c.text((6.4, yy + 0.12), word, pos="right")
