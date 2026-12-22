"""S14, Chapter 2, fig:vel-exr-number-line. Three points P, Q and R on a street, with the origin at a lamp post and the
positive direction to the east (exr:vel-signs). P is at -4 m, Q at +1 m and R at +3.5 m.
"""

from phb.figlib import figure, style

POINTS = (("P", -4.0), ("Q", 1.0), ("R", 3.5))

ALT = ("A horizontal axis x in metres from -5 to 5, with a tick at each metre but numbers only at -5, 0 and 5. A lamp "
       "post stands at 0. The word east is at the right end of the axis, next to its arrow, and west at the left end. "
       "Three dots on the axis are marked P, Q and R.")


@figure("s14-02-exr-number-line", size=(4.6, 1.5), alt=ALT)
def street(c):
    c.path([(-5.4, 0), (5.5, 0)], color="ink", width=style.AXIS, arrow="->")
    for k in range(-5, 6):
        c.tick((k, 0), (0, 1), length=4.0 if k % 5 == 0 else 2.5)
        if k % 5 == 0:
            c.label((k, 0), str(k), pos="below", size="footnotesize", gap=3, tick=True)
    c.label((5.5, 0), r"x\ (\mathrm{m})", pos="right", gap=2)
    c.text((5.5, 0), "east", pos="above left")
    c.text((-5.4, 0), "west", pos="above right")
    c.path([(0, 0.05), (0, 1.0), (0.3, 1.0)], color="ink", width=style.CURVE)
    c.circle((0.3, 0.92), 0.07, color="ink", width=style.CTRL, fill="accent!25")
    for name, x in POINTS:
        c.point((x, 0), color="accent", r=2.4)
        c.label((x, 0), r"\text{" + name + "}", pos="above", gap=4)
