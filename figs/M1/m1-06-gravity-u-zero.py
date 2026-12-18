"""M1, Chapter 6, fig:gravity-u-zero. A ball of 0.50 kg falls from a shelf at 1.8 m to a table at 0.8 m. U_g = m g y
with the zero at the floor (8.8 J to 3.9 J) and at the table (4.9 J to 0 J): the change is -4.9 J both times."""

from _m1_06 import G, ground

from phb.figlib import WIDE, figure, style, tint

M, YS, YT = 0.50, 1.8, 0.8
U_FLOOR = (M * G * YS, M * G * YT)
U_TABLE = (M * G * (YS - YT), 0.0)
assert [round(u, 1) for u in U_FLOOR] == [8.8, 3.9] and [round(u, 1) for u in U_TABLE] == [4.9, 0.0]
assert abs((U_FLOOR[1] - U_FLOOR[0]) - (U_TABLE[1] - U_TABLE[0])) < 1e-12

ALT = ("A side view: a floor, a table 0.8 metres high and a shelf at 1.8 metres on a wall. A ball sits on the shelf, "
       "and a dashed copy shows it on the table. Two scales at the side give its potential energy: with the zero at "
       "the floor, 8.8 joules on the shelf and 3.9 joules on the table; with the zero at the table, 4.9 joules and 0. "
       "The change is minus 4.9 joules for both.")


@figure("m1-06-gravity-u-zero", size=(WIDE, 2.5), alt=ALT)
def zero(c):
    ground(c, -0.4, 3.0, 0.0)
    c.segment((-0.4, 0), (-0.4, 2.3), color="ink", width=style.VECTOR)
    c.segment((-0.4, YS), (0.6, YS), color="ink", width=style.CURVE)
    c.polygon([(1.0, YT), (2.6, YT), (2.6, YT - 0.08), (1.0, YT - 0.08)], fill=tint("muted", 0.6), color="ink",
              width=style.VECTOR)
    for x in (1.15, 2.45):
        c.segment((x, YT - 0.08), (x, 0), color="ink", width=style.VECTOR)
    r = 0.12
    c.circle((0.25, YS + r), r, color="accent", width=style.VECTOR, fill=tint("accent", 0.5))
    c.circle((1.8, YT + r), r, color="accent", width=style.VECTOR, dash="dashed")
    c.arrow((0.55, YS + 0.05), (1.65, YT + 0.3), color="muted", width=style.CTRL, dash="dashed")
    for x, (u1, u2), lab in ((4.0, U_FLOOR, r"\text{zero at floor}"), (6.2, U_TABLE, r"\text{zero at table}")):
        y0 = 0.0 if x == 4.0 else YT
        c.segment((x, -0.05), (x, 2.2), color="ink", width=style.AXIS)
        c.segment((x - 0.08, y0), (x + 0.08, y0), color="ink", width=style.VECTOR)
        c.label((x + 0.08, y0), r"U_g = 0", pos="right", size="footnotesize")
        for y, u in ((YS, u1), (YT, u2)):
            if u > 0:
                c.point((x, y), color="accent")
                c.label((x, y), f"{u:.1f}" + r"\ \mathrm{J}", pos="right", size="footnotesize", gap=3.5)
        c.label((x, 2.2), lab, pos="above", size="footnotesize")
    for y in (YS, YT):
        c.helper((2.7 if y == YT else 0.7, y), (4.0, y))
        c.helper((4.85, y), (6.2, y))
