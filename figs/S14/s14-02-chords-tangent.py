"""S14, Chapter 2, fig:vel-chords-tangent. Three chords from one point of a curved position-time graph, and the tangent.

The cart of 04-vel-instantaneous rolls from rest down a slope, x = 0.5 t^2 (cart_x in _s14_02b.py). The chords start
at P (2 s, 2 m) and end at 4 s, 3 s and 2.5 s; their slopes 3.0, 2.5 and 2.25 m/s are the averages of the table in the
text. The dashed tangent at P, x = 2 t - 2, has the slope 2.0 m/s.
"""

from _s14_02b import CHORD_ENDS, P_T, TANGENT_SLOPE, cart_x

from phb.figlib import figure, style
from phb.figlib import physics as ph

SLOPES = [(cart_x(t) - cart_x(P_T)) / (t - P_T) for t in CHORD_ENDS]
NAMES = [r"3.0\,\mathrm{m/s}", r"2.5\,\mathrm{m/s}", r"2.25\,\mathrm{m/s}"]
assert [f"{s:.2f}" for s in SLOPES] == ["3.00", "2.50", "2.25"]

ALT = ("A graph of position x from 0 to 10 metres against time t from 0 to 4.5 seconds. A curve rises from the origin, "
       "slowly at first and then more steeply. Three straight chords start at the point P at 2 seconds and 2 metres "
       "and end on the curve at 4, 3 and 2.5 seconds; they are marked 3.0 m/s, 2.5 m/s and 2.25 m/s. A dashed "
       "straight line touches the curve at P and is marked tangent, 2.0 m/s.")


@figure("s14-02-chords-tangent", size=(4.6, 2.6), aspect="auto", alt=ALT)
def chords(c):
    f = ph.Frame(c, (0, 4.5), (0, 10))
    f.axes("t", "x", "s", "m", xticks=range(5), yticks=range(0, 11, 2))
    f.curve(cart_x, 0, 4.5, color="accent")
    for t1, name in zip(CHORD_ENDS, NAMES):
        c.path([f(P_T, cart_x(P_T)), f(t1, cart_x(t1))], color="ink", width=style.VECTOR)
        f.point(t1, cart_x(t1), r=1.8)
        if t1 == 3:  # below the tangent, since the wedge between the curve and the tangent is too narrow
            c.label(f(t1, cart_x(t1)), name, pos="below right", gap=8)
        else:
            c.label(f(t1, cart_x(t1)), name, pos="right", gap=4)
    tan = lambda t: cart_x(P_T) + TANGENT_SLOPE * (t - P_T)
    c.path([f(1.0, tan(1.0)), f(4.5, tan(4.5))], color="accent", width=style.VECTOR, dash="dashed")
    c.label(f(3.7, tan(3.7)), r"\text{tangent, } 2.0\,\mathrm{m/s}", pos="below right", color="accent", gap=4)
    f.point(P_T, cart_x(P_T), r=2.4, color="accent")
    c.label(f(P_T, cart_x(P_T)), "P", pos="below right", gap=3)
