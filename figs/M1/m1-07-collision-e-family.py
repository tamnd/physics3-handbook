"""M1, Chapter 7, fig:collision-e-family. eq:collision-e for two carts of 1.0 kg, A at 2.0 m/s and B at rest:
vA = 1 - e, vB = 1 + e (m/s), with the centre of mass at 1.0 m/s. Marked: e = 0, 0.5 and 1 (the cases of
fig:collision-1d-cases)."""

from _m1_07 import Frame, collide

from phb.figlib import FULL, figure, style

for e in (0.0, 0.25, 0.5, 0.75, 1.0):
    a, b = collide(1.0, 1.0, 2.0, 0.0, e)
    assert abs(a - (1 - e)) < 1e-12 and abs(b - (1 + e)) < 1e-12

ALT = ("A graph of the velocities after the collision, in metres per second, against the coefficient of restitution "
       "e from 0 to 1. The line for cart B rises from 1.0 to 2.0. The line for cart A falls from 1.0 to 0. A dashed "
       "horizontal line at 1.0 is the velocity of the centre of mass. Points mark e equal to 0, 0.5 and 1, labelled "
       "clay, rubber and springs.")


@figure("m1-07-collision-e-family", size=(FULL, 2.3), alt=ALT)
def family(c):
    f = Frame(c, (0, 1), (0, 2), (0, 0, 6.0, 3.4))
    f.axes(xlabel=r"e", ylabel=r"v_\mathrm{f}\ (\mathrm{m/s})", xticks=(0.25, 0.5, 0.75, 1.0), yticks=(0.5, 1.0, 1.5, 2.0),
           xat=0, yat=0, over=0.3)
    c.curve([f(0, 1), f(1, 2)], color="series1")
    c.curve([f(0, 1), f(1, 0)], color="series2")
    c.curve([f(0, 1), f(1, 1)], color="muted", width=style.VECTOR, dash="dashed")
    c.label(f(1, 2), r"v_{B\mathrm{f}}", pos="right", color="series1")
    c.label(f(1, 0), r"v_{A\mathrm{f}}", pos="above right", color="series2")
    c.label(f(1, 1), r"v_\mathrm{cm}", pos="right", color="mutedtext")
    for e, word in ((0.0, "clay"), (0.5, "rubber"), (1.0, "springs")):
        for v in (1 - e, 1 + e):
            c.point(f(e, v), r=2.2)
        c.text(f(e, 0), word, pos="below", gap=14, color="mutedtext")
