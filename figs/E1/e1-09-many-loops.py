"""E1, Chapter 9, fig:mmt-many-loops. A thin slab of magnetized matter seen from the front, with M out of the page.
(a) Each small cell carries a current round its edge with the moment of the cell. Where two cells touch, their
currents run in opposite directions and cancel. (b) What is left is one current round the edge of the slab, the
bound surface current, with the current per length K_b = M."""

from _e1_09 import outof

from phb.figlib import FULL, figure, style, tint

NX, NY, S = 5, 3, 1.0

ALT = ("(a) A grid of five by three small square cells, each with a current going counterclockwise round its edge. "
       "Along each inner edge two currents run side by side in opposite directions. (b) The same slab with one "
       "current going counterclockwise round its outer edge only. In both, a dot in a circle shows that M points "
       "out of the page.")


def square_loop(c, x0, y0, s, inset, color="accent", width=style.VECTOR):
    x1, y1 = x0 + s, y0 + s
    a, b, cc, d = (x0 + inset, y0 + inset), (x1 - inset, y0 + inset), (x1 - inset, y1 - inset), (x0 + inset, y1 - inset)
    c.path([a, b, cc, d], color=color, width=width, closed=True)
    for p, q in ((a, b), (b, cc), (cc, d), (d, a)):
        m = (0.5 * (p[0] + q[0]), 0.5 * (p[1] + q[1]))
        dx, dy = (q[0] - p[0]), (q[1] - p[1])
        n = (dx * dx + dy * dy) ** 0.5
        c.arrow((m[0] - 0.09 * dx / n, m[1] - 0.09 * dy / n), (m[0] + 0.09 * dx / n, m[1] + 0.09 * dy / n),
                color=color, width=width)


@figure("e1-09-many-loops", size=(FULL, 1.75), panels=2, alt=ALT)
def loops(a, b):
    for c in (a, b):
        c.view(-0.4, NX * S + 0.4, -0.75, NY * S + 0.4)
        c.path([(0, 0), (NX * S, 0), (NX * S, NY * S), (0, NY * S)], color="ink", width=style.CTRL, closed=True,
               fill=tint("muted", 0.88), layer=0)
    for i in range(NX):
        for j in range(NY):
            square_loop(a, i * S, j * S, S, 0.12)
            outof(a, (i * S + S / 2, j * S + S / 2), r=0.1)
    a.caption = "small current loops"
    W, H = NX * S, NY * S
    e = 0.12
    b.path([(e, e), (W - e, e), (W - e, H - e), (e, H - e)], color="accent", width=style.CURVE, closed=True)
    for x in (1.0, 2.5, 4.0):
        b.arrow((x - 0.1, e), (x + 0.1, e), color="accent", width=style.CURVE)
        b.arrow((x + 0.1, H - e), (x - 0.1, H - e), color="accent", width=style.CURVE)
    for y in (0.9, 2.1):
        b.arrow((W - e, y - 0.1), (W - e, y + 0.1), color="accent", width=style.CURVE)
        b.arrow((e, y + 0.1), (e, y - 0.1), color="accent", width=style.CURVE)
    for x in (1.0, 2.5, 4.0):
        for y in (0.9, 2.1):
            outof(b, (x, y), r=0.12)
    b.label((2.5, 0.9), r"\mathbf{M}", pos="below", gap=6)
    b.label((W / 2, 0), r"K_\mathrm{b} = M", pos="below", color="accent")
    b.caption = "the current on the edge"
