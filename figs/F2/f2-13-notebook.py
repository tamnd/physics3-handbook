"""F2, Chapter 13, fig:rpt-notebook. A page of a lab notebook, with simulated readings.

The page records the ten drops with the phone half way up in Part B of lab:sys-corrections (LB_T[1], LB_M[1], LB_S[1]),
as they were read, with one drop struck out and kept, and notes in the margin on what each part of the page is for.
The struck-out time is made up for the drawing; the other ten are the simulated readings of Chapter 12.
"""

import math

from _f2_12 import LB_M, LB_S, LB_T

from phb.figlib import FULL, figure, style, tint

DROPS = [f"{t:.3f}" for t in LB_T[1]]
assert DROPS == ["0.452", "0.451", "0.449", "0.453", "0.450", "0.451", "0.449", "0.452", "0.455", "0.450"]
assert (f"{1e3 * LB_M[1]:.1f}", f"{1e3 * LB_S[1]:.1f}") == ("451.2", "1.9")
STRUCK = "0.471"                     # made up: the ball touched the stool on the way down
ROWS = [DROPS[:3] + [STRUCK] + DROPS[3:5], DROPS[5:]]
assert sum(len(r) for r in ROWS) == 11 and math.isclose(sum(float(t) for t in DROPS) / 10, LB_M[1])

ALT = ("A page of a notebook with ruled lines and, on its right, five notes with arrows that point to lines of the "
       "page. The page reads: Lab of Ch. 12, Part B, phone on the stool. 14 March 2026, 20:40, kitchen, 22 "
       "degrees C, phone A. 49.21 degrees N, 0 m; simulated readings. H = 1.000 m, h_p = 0.5 m. "
       "Drops, in s, then eleven times in two rows: 0.452, 0.451, 0.449, 0.471 struck out with a line, 0.453, 0.450, "
       "and 0.451, 0.449, 0.452, 0.455, 0.450. Under them: 4th, ball hit the stool, repeated. Then t bar = 451.2 ms, s "
       "= 1.9 ms. The model t bar = t_f + (2 h_p - H)/c_s. Files: drops-2026-03-14.csv, budget-v2.ods. The notes "
       "read: date, place, conditions; raw readings, as read; mistake struck out, kept; the model used; files with "
       "versions.")

X0, X1, Y0, Y1 = 0.1, 3.4, 0.1, 3.1
XL = 0.3                              # the left edge of the writing
DY = 0.235
XN = 3.55                             # the left edge of the notes


def line_y(i):
    return Y1 - 0.3 - DY * i


@figure("f2-13-notebook", size=(FULL, 3.2), aspect="auto", alt=ALT)
def notebook(c):
    c.rounded_rect(X0, Y0, X1, Y1, 0.06, color="ink", width=style.VECTOR, fill=tint("muted", 0.95))
    for i in range(11):
        y = line_y(i) - 0.1
        c.segment((X0 + 0.05, y), (X1 - 0.05, y), color="light", width=style.GRID)
    c.segment((XL - 0.08, Y0 + 0.05), (XL - 0.08, Y1 - 0.05), color="accent", width=style.CONSTR)
    c.text((XL, line_y(0)), "Lab of Ch. 12, Part B, phone on the stool", pos="right")
    c.text((XL, line_y(1)), "14 March 2026, 20:40, kitchen, 22 °C, phone A", pos="right")
    c.text((XL, line_y(2)), "49.21° N, 0 m; simulated readings", pos="right")
    c.label((XL, line_y(3)), r"H = 1.000\ \mathrm{m}, \quad h_\mathrm{p} = 0.5\ \mathrm{m}", pos="right")
    c.text((XL, line_y(4)), "Drops, in s:", pos="right")
    for r, row in enumerate(ROWS):
        for j, t in enumerate(row):
            x = XL + 0.08 + 0.52 * j
            y = line_y(5 + r)
            c.label((x, y), t, pos="right")
            if t == STRUCK:
                c.segment((x + 0.02, y), (x + 0.37, y), color="ink", width=style.VECTOR)
    c.text((XL, line_y(7)), "4th: ball hit the stool, repeated", pos="right")
    c.label((XL, line_y(8)), r"\bar{t} = 451.2\ \mathrm{ms}, \quad s = 1.9\ \mathrm{ms}", pos="right")
    c.label((XL, line_y(9)), r"\bar{t} = t_\mathrm{f} + (2h_\mathrm{p} - H)/c_\text{s}", pos="right")
    c.text((XL, line_y(10)), "Files: drops-2026-03-14.csv, budget-v2.ods", pos="right")
    notes = ((1.5, "date, place, conditions", X1 - 0.05), (5.5, "raw readings, as read", X1 - 0.05),
             (7.0, "mistake struck out, kept", 2.45), (9.0, "the model used", 2.6),
             (10.0, "files with versions", 3.15))
    for i, (row, words, xa) in enumerate(notes):
        y = line_y(row)
        c.text((XN, y), words, pos="right")
        c.path([(XN - 0.04, y), (xa, y)], color="muted", width=style.CONSTR, arrow="->")
