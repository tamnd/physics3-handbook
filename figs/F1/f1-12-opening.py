"""F1, Chapter 12, fig:san-opening. The height of the first lowest point of the path of the Mars Climate Orbiter
above Mars: planned after the last correction (226 km), predicted in the week before the burn (150 to 170 km) and an
hour before it (110 km), and found by the board after the loss (57 km). The dashed line is the lowest height the
orbiter could survive, 80 km. All from mcomib1999, pp. 13-14, through _f1_12.
"""

from phb.figlib import FULL, figure, style

from _f1_01 import Frame
from _f1_12 import MCO_FOUND, MCO_HOUR, MCO_PLANNED, MCO_SURVIVE, MCO_WEEK

ALT = ("A graph of height above Mars, in kilometres, from 0 to 250 up, against four stages across. The planned "
       "height after the last correction is a dot at 226 km. A week before the burn the prediction is a bar from 150 "
       "to 170 km. An hour before it is a dot at 110 km. The height found afterward is a dot in the accent at 57 km. "
       "A dashed line at 80 km is marked as the lowest height the orbiter could survive, and the band under it is "
       "shaded. The four dots are joined by a thin line that falls from left to right.")


@figure("f1-12-opening", size=(FULL, 2.7), alt=ALT)
def opening(c):
    f = Frame(c, (0.5, 4.5), (0.0, 250.0), (0.6, 0.55, 5.0, 2.5))
    f.axes(ylabel="height above Mars (km)", xticks=[], yticks=[0, 50, 100, 150, 200, 250], grid=False)
    for y in (50, 100, 150, 200, 250):
        f.hline(y)
    c.region([f(0.5, 0), f(4.5, 0), f(4.5, MCO_SURVIVE), f(0.5, MCO_SURVIVE)], color="accent", k=0.9)
    f.hline(MCO_SURVIVE, color="accent", width=style.CTRL, dash="dashed")
    c.text(f(0.55, MCO_SURVIVE), "lowest height it could survive", pos="above right", gap=2)
    mid = sum(MCO_WEEK) / 2
    pts = [(1, MCO_PLANNED), (2, mid), (3, MCO_HOUR), (4, MCO_FOUND)]
    c.path([f(x, y) for x, y in pts], color="muted", width=style.CONSTR)
    p, q = f(2, MCO_WEEK[0]), f(2, MCO_WEEK[1])
    c.path([p, q], color="ink", width=style.CURVE)
    for y in MCO_WEEK:
        a = f(2, y)
        c.path([(a[0] - 0.05, a[1]), (a[0] + 0.05, a[1])], color="ink", width=style.CTRL)
    for x, y in pts[:3]:
        if x != 2:
            f.mark(x, y, r=2.4)
    f.mark(4, MCO_FOUND, color="accent", r=2.6)
    c.text(f(1, MCO_PLANNED), "226 km", pos="above", gap=5)
    c.text(f(2, MCO_WEEK[1]), "150 to 170 km", pos="above right", gap=3)
    c.text(f(3, MCO_HOUR), "110 km", pos="above right", gap=4)
    c.text(f(4, MCO_FOUND), "57 km", pos="right", gap=6, color="accent")
    for x, words in ((1, "planned"), (2, "a week before"), (3, "an hour before"), (4, "found afterward")):
        c.text(f(x, 0), words, pos="below", gap=5)
