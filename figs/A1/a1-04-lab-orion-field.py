"""A1, Chapter 4, fig:tel-lab-orion-field. The field of the star count of lab:tel-dark-sky: (a) a map of Orion, north
up and east to the left, with the box of the count, the four-sided figure of Betelgeuse, Bellatrix, Rigel and Saiph,
and all the stars of the Bright Star Catalogue to V = 6.5, each a dot whose area grows with its brightness, ink inside
the box and grey outside; (b) the number N of stars inside the box of magnitude m_V or brighter.

The stars are those of data/A1/bright-stars/extract/lab-fields.csv (J2000), with two stars closer than 1 arcminute
joined into one, as the eye sees them (zeta Ori A and B, lambda Ori and two other pairs). The map is the gnomonic
projection about RA 83.8, Dec -0.5 degrees, in degrees of the sky. The four corner stars are not counted. The program
checks the count table of the text.
"""

import _a1_04 as k
from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

STARS, BOX, INS = k.orion()
TABLE = k.count_table(INS)
assert TABLE == [(2.0, 2), (2.5, 3), (3.0, 4), (3.5, 5), (4.0, 7), (4.5, 10), (5.0, 21), (5.5, 30), (6.0, 44),
                 (6.5, 68)]
NAMES = {"2061": ("Betelgeuse", "left"), "1790": ("Bellatrix", "right"), "1713": ("Rigel", "right"),
         "2004": ("Saiph", "left")}
X0, X1, Y0, Y1 = -8.0, 8.0, -13.4, 10.6


def r_star(m: float) -> float:
    """The radius in points of the dot of a star of magnitude m: the area grows with the brightness."""
    return min(3.2, 0.45 + 0.42 * (6.5 - m))


ALT = ("Two panels. (a) A map of the constellation Orion, north up and east to the left, with the stars as black dots "
       "whose size grows with their brightness. A four-sided box joins Betelgeuse at the upper left, Bellatrix at the "
       "upper right, Rigel at the lower right and Saiph at the lower left; the three stars of the belt lie across its "
       "middle and the sword below them. (b) A staircase graph of the number of stars in the box of each magnitude or "
       "brighter, against the magnitude from 1.5 to 6.5: 2 stars to magnitude 2, 4 to 3, 7 to 4, 21 to 5, 44 to 6 and "
       "68 to 6.5. The count grows two to three times for each magnitude fainter. A row of six dots in the corner "
       "shows the sizes of the magnitudes 1 to 6 on the map.")


def field(c):
    c.view(X0, X1, Y0, Y1)
    c.path(list(BOX), color="muted", width=0.6, closed=True, dash="dashed")
    ins = {s["hr"] for s in INS}
    for s in STARS:
        x, y = s["xy"]
        if X0 < x < X1 and -11.8 < y < Y1 and not (x > 4.0 and y < -9.0):
            c.point((x, y), color="ink" if s["hr"] in ins or s["hr"] in NAMES else "muted", r=r_star(s["vmag"]))
    by = {s["hr"]: s for s in STARS}
    for hr, (name, pos) in NAMES.items():
        c.text(by[hr]["xy"], name, pos=pos, gap=r_star(by[hr]["vmag"]) + 2, halo=True)
    # the directions: north up, east to the left
    p = (7.0, -13.0)
    c.path([p, (p[0], p[1] + 1.8)], color="muted", width=0.5, arrow="->")
    c.path([p, (p[0] - 1.8, p[1])], color="muted", width=0.5, arrow="->")
    c.text((p[0], p[1] + 1.8), "N", pos="above", gap=1, color="mutedtext")
    c.text((p[0] - 1.8, p[1]), "E", pos="left", gap=1, color="mutedtext")


def counts(c):
    x0, x1, y0, y1 = 1.5, 6.6, 0, 70
    f = ph.Frame(c, (x0, x1), (y0, y1), box=(0, 0, 3.0, 3.4))
    f.axes("m_V", "N", xticks=[2, 3, 4, 5, 6], yticks=[0, 10, 20, 30, 40, 50, 60, 70])
    ms = sorted(s["vmag"] for s in INS)
    pts, n = [f(x0, 0)], 0
    for m in ms:
        pts += [f(m, n), f(m, n + 1)]
        n += 1
    pts.append(f(6.5, n))
    c.path(pts, color="accent", width=1.2)
    for m, n in TABLE:
        f.point(m, n, color="ink", r=1.6)
    # the sizes of the dots of the map
    for i, m in enumerate(range(1, 7)):
        p = f(2.1 + 0.5 * i, 57)
        c.point(p, color="ink", r=r_star(m))
        c.label(p, str(m), pos="below", gap=4.5, size="footnotesize")
    c.text(f(3.35, 57), "dots of the map", pos="above", gap=5)


@figure("a1-04-lab-orion-field", size=(WIDE, 3.0), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def lab_orion_field(a, b):
    field(a)
    counts(b)
