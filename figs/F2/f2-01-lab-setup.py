"""F2, Chapter 1, fig:msr-scale-lab-setup. The set-up of @lab:msr-scale-check, seen from the side.

A kitchen scale on a level table, with a stack of 5 coins in the middle of its pan. Beside it, the other 15 of the 20
coins in a row (asserted: 5 + 15 = 20), and a sheet with a table: the number of coins n, the nominal mass n m_0 and
three readings r_1, r_2, r_3, one row for each stack of 1, 2, 5, 10 and 20 coins.
"""

from phb.figlib import figure, style, tint

STACK, ROW, TOTAL = 5, 15, 20
assert STACK + ROW == TOTAL
STACKS = (1, 2, 5, 10, 20)
COLS = ("n", "nm_0", "r_1", "r_2", "r_3")

ALT = ("A kitchen scale seen from the side on a table, with a display on its front and a stack of five coins in the "
       "middle of its pan. To its right, fifteen coins lie in a row on the table. Further right, a sheet holds a table "
       "with the columns n, n m 0, r 1, r 2 and r 3, and the rows 1, 2, 5, 10 and 20, with empty cells for the "
       "readings.")


@figure("f2-01-lab-setup", size=(4.7, 2.1), alt=ALT)
def lab_setup(c):
    # the table top
    c.segment((-0.2, 0.0), (4.6, 0.0), color="ink", width=style.CURVE)
    c.region([(-0.2, -0.12), (4.6, -0.12), (4.6, 0.0), (-0.2, 0.0)], color="muted", k=0.8)
    # the scale
    c.rounded_rect(0.0, 0.0, 1.3, 0.35, 0.06, color="ink", width=style.VECTOR, fill=tint("muted", 0.9))
    c.rounded_rect(0.35, 0.08, 0.95, 0.26, 0.02, color="ink", width=style.AXIS, fill="white")
    c.text((0.65, 0.17), "25 g")
    c.segment((0.05, 0.42), (1.25, 0.42), color="ink", width=style.CURVE)
    c.segment((0.65, 0.35), (0.65, 0.42), color="ink", width=style.AXIS)
    for k in range(STACK):
        y = 0.43 + 0.045 * k
        c.rounded_rect(0.5, y, 0.8, y + 0.04, 0.01, color="ink", width=style.AXIS, fill=tint("accent", 0.7))
    c.text((0.65, 0.43 + 0.045 * STACK + 0.02), "stack of 5 coins", pos="above")
    c.text((0.65, -0.14), "kitchen scale", pos="below")
    # the row of coins
    for k in range(ROW):
        x = 1.5 + 0.1 * k
        c.rounded_rect(x, 0.005, x + 0.08, 0.04, 0.01, color="ink", width=style.AXIS, fill=tint("accent", 0.7))
    c.text((1.5 + 0.05 * ROW, -0.14), "15 more coins", pos="below")
    # the sheet, propped up behind the coins
    x0, y0, cw, rh = 3.15, 0.15, 0.28, 0.2
    w, h = cw * len(COLS), rh * (len(STACKS) + 1)
    c.polygon([(x0 - 0.05, y0 - 0.05), (x0 + w + 0.05, y0 - 0.05), (x0 + w + 0.05, y0 + h + 0.05),
               (x0 - 0.05, y0 + h + 0.05)], color="ink", width=style.VECTOR, fill="white")
    for i in range(len(STACKS) + 2):
        c.segment((x0, y0 + i * rh), (x0 + w, y0 + i * rh), color="muted", width=style.CONSTR)
    for j in range(len(COLS) + 1):
        c.segment((x0 + j * cw, y0), (x0 + j * cw, y0 + h), color="muted", width=style.CONSTR)
    for j, col in enumerate(COLS):
        c.label((x0 + (j + 0.5) * cw, y0 + h - rh / 2), col, pos="center")
    for i, n in enumerate(STACKS):
        c.label((x0 + cw / 2, y0 + h - (i + 1.5) * rh), str(n), pos="center", size="footnotesize", tick=True)
    c.text((x0 + w / 2, -0.14), "record sheet", pos="below")
