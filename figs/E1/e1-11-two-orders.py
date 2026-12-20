"""E1, Chapter 11, fig:lac-two-orders. Two ways to bring two coils from no current to the currents I_1 and I_2,
drawn in the plane of the two currents. Order 1 (solid): raise I_1 with coil 2 open, then raise I_2 while I_1 stays
fixed. Order 2 (dashed): I_2 first, then I_1. The work on each leg is written beside it. The end state, and so the
energy of the field, is the same, so M_12 = M_21."""

from phb.figlib import WIDE, figure, style

ALT = ("A plane with the current I 1 along the horizontal axis and I 2 along the vertical axis. A solid path goes "
       "from the origin along the I 1 axis and then straight up to the point with the final currents. A dashed path "
       "goes up the I 2 axis first and then across to the same point. Each leg is labelled with the work done on it.")


@figure("e1-11-two-orders", size=(WIDE, 2.3), alt=ALT)
def two_orders(c):
    X, Y = 3.0, 1.8
    c.arrow((0, 0), (X + 0.6, 0), color="ink", width=style.AXIS)
    c.arrow((0, 0), (0, Y + 0.5), color="ink", width=style.AXIS)
    c.label((X + 0.6, 0), "I_1", pos="right")
    c.label((0, Y + 0.5), "I_2", pos="above")
    c.path([(0, 0), (X, 0), (X, Y)], color="accent", width=style.CURVE)
    c.arrow((X / 2 - 0.1, 0), (X / 2 + 0.1, 0), color="accent")
    c.arrow((X, Y / 2 - 0.1), (X, Y / 2 + 0.1), color="accent")
    c.path([(0, 0), (0, Y), (X, Y)], color="ink", width=style.VECTOR, dash="dashed")
    c.point((X, Y), color="ink", r=2.2)
    c.label((X / 2, 0), r"\tfrac{1}{2}L_1I_1^2", pos="below", color="accent")
    c.label((X, Y / 2), r"\tfrac{1}{2}L_2I_2^2 + M_{12}I_1I_2", pos="right", color="accent")
    c.label((0, Y / 2), r"\tfrac{1}{2}L_2I_2^2", pos="left")
    c.label((X / 2, Y), r"\tfrac{1}{2}L_1I_1^2 + M_{21}I_1I_2", pos="above")
    c.text((X * 0.55, Y * 0.42), "order 1", pos="center", size="small", color="accent")
    c.text((X * 0.25, Y * 0.78), "order 2", pos="center", size="small")
