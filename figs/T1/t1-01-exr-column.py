"""T1, Chapter 1, fig:tem-exr-column. The column of a liquid-in-glass thermometer three times, for exr:tem-column.

A ruler in millimetres from 0 to 200, with a tick each 2 mm, a longer tick each 10 mm and a number each 20 mm, and
beside it the bore of the thermometer, the column (accent) starting at the zero of the ruler: 12.0 mm in melting
ice, 172.0 mm in boiling water and 60.0 mm in the bath. The answer (60.0 - 12.0)/(172.0 - 12.0) x 100 = 30.0 is
asserted. The drawing is 1/100 in for each mm.
"""

from phb.figlib import WIDE, figure, style, tint

LEN = [12.0, 172.0, 60.0]
assert round((LEN[2] - LEN[0]) / (LEN[1] - LEN[0]) * 100, 1) == 30.0
U = 0.01                            # inches of the drawing per mm

ALT = ("Three drawings of a thermometer beside a ruler in millimetres from 0 to 200. The column of liquid starts at "
       "the zero of the ruler. (a) In melting ice it ends at 12 millimetres. (b) In boiling water it ends at 172 "
       "millimetres. (c) In a bath it ends at 60 millimetres.")


def column(c, n):
    c.polygon([(0.0, 0.0), (0.22, 0.0), (0.22, 200 * U), (0.0, 200 * U)], fill="white", color="ink",
              width=style.CTRL)
    for mm in range(0, 201, 2):
        long = 0.1 if mm % 10 == 0 else 0.05
        c.path([(0.22 - long, mm * U), (0.22, mm * U)], color="ink", width=style.CONSTR)
        if mm % 20 == 0:
            c.text((0.0, mm * U), str(mm), pos="left", gap=2, size="footnotesize")
    c.polygon([(0.26, -0.1), (0.36, -0.1), (0.36, 205 * U), (0.26, 205 * U)], fill=tint("muted", 0.9),
              color="ink", width=style.CTRL)
    c.polygon([(0.29, -0.1), (0.33, -0.1), (0.33, n * U), (0.29, n * U)], fill="accent", color="accent",
              width=style.CTRL)


@figure("t1-01-exr-column", size=(WIDE, 2.6), panels=3, alt=ALT)
def exr_column(a, b, c):
    for p, n, name in zip((a, b, c), LEN, ("melting ice", "boiling water", "bath")):
        column(p, n)
        p.caption = name
