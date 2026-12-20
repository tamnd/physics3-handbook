"""M1, Chapter 7, fig:relative-velocity-reverses. x against t for the carts of ex:elastic-two-carts with the collision
at t = 0, x = 0: cart 1 (2.0 kg) at x = 3t before and x = t after; cart 2 (1.0 kg) at x = 0 before and x = 4t after; the
centre of mass at x = 2t (dashed). The gap closes at 3.0 m/s and opens at 3.0 m/s."""

from _m1_07 import Frame

from phb.figlib import FULL, figure, style

M1, M2 = 2.0, 1.0
assert (M1 * 3 + M2 * 0) / (M1 + M2) == 2.0 and (M1 * 1 + M2 * 4) / (M1 + M2) == 2.0
assert 4 - 1 == 3 - 0

ALT = ("A graph of position in metres against time in seconds, from minus 1 to 1 second. The collision is at the "
       "origin. Before it, cart 1 moves along a line of slope 3 and cart 2 stays at zero. After it, cart 1 moves along "
       "a line of slope 1 and cart 2 along a line of slope 4. A dashed straight line of slope 2 through the origin is "
       "the centre of mass. Vertical marks show the gap between the carts, which closes at 3.0 and opens at 3.0 metres "
       "per second.")


@figure("m1-07-relative-velocity-reverses", size=(FULL, 2.6), alt=ALT)
def xt(c):
    f = Frame(c, (-1, 1), (-3, 4), (0, 0, 6.0, 4.2))
    f.axes(xlabel=r"t\ (\mathrm{s})", ylabel=r"x\ (\mathrm{m})", xticks=(-1, -0.5, 0.5, 1), yticks=(-3, -2, -1, 1, 2, 3, 4),
           xat=-3, yat=-1, over=0.3)
    c.curve([f(-1, -3), f(0, 0), f(1, 1)], color="series1")
    c.curve([f(-1, 0), f(0, 0), f(1, 4)], color="series2", dash="dashed" if False else "solid")
    c.curve([f(-1, -2), f(1, 2)], color="muted", width=style.VECTOR, dash="dashed")
    c.label(f(-0.75, -2.25), r"\text{cart }1", pos="below right", color="series1")
    c.label(f(-0.75, 0), r"\text{cart }2", pos="above", color="series2")
    c.label(f(0.62, 0.62), r"\text{cart }1", pos="below right", color="series1")
    c.label(f(0.72, 3.25), r"\text{cart }2", pos="left", color="series2")
    c.label(f(1, 2), r"\text{CM}", pos="right", color="mutedtext")
    c.point(f(0, 0), r=2.2)
    for t, y0, y1, lab in ((-0.5, -1.5, 0.0, r"3.0\ \mathrm{m/s}\ \text{closing}"),
                           (0.5, 0.5, 2.0, r"3.0\ \mathrm{m/s}\ \text{opening}")):
        c.segment(f(t, y0), f(t, y1), color="ink", width=style.CTRL)
        c.tick(f(t, y0), (1, 0), length=3)
        c.tick(f(t, y1), (1, 0), length=3)
    c.text(f(-0.55, 1.6), "gap closes at 3.0 m/s", pos="center", halo=True)  # on a white ground: grid lines cross the words
    c.text(f(0.4, -1.3), "gap opens at 3.0 m/s", pos="center", halo=True)
