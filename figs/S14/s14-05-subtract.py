"""S14, Chapter 5, fig:tdm-subtract. A car turns a corner at a steady 10 m/s (made up, TURN of _s14_05a), from east to
north. (a) The road seen from above, with the velocity v1 before the corner and v2 after it, of the same length.
(b) dv = v2 + (-v1): v2, then -v1 from its head; dv goes from the tail of v2 to the head of -v1, (-10, 10) m/s, which
is 14.14 m/s to the north-west. Scale: 0.06 in per m/s in (a), 0.09 in per m/s in (b).
"""

from _s14_05a import TURN_V1, TURN_V2, north, open_arrow

from phb.figlib import figure, style

ALT = ("Two panels. (a) An L-shaped road seen from above: it goes to the right and then turns up. On the first part "
       "an open arrow v_1 points to the right; on the second part an open arrow v_2 of the same length points up. "
       "A north arrow marked N points up. (b) An open arrow v_2 points up. From its head an open arrow -v_1 of the same "
       "length points to the left. A coloured open arrow Δv goes from the tail of v_2 to the head of -v_1, up and to "
       "the left.")


@figure("s14-05-subtract", size=(4.6, 2.3), panels=2, alt=ALT)
def subtract(a, b):
    road = [(0.0, 0.0), (1.75, 0.0), (1.75, 1.8), (1.35, 1.8), (1.35, 0.4), (0.0, 0.4)]
    a.path(road, color="ink", width=style.CTRL, closed=True, fill="muted!25")
    u = 0.06
    open_arrow(a, (0.25, 0.2), (0.25 + u * TURN_V1[0], 0.2), color="ink", w=0.03, head=0.12)
    a.label((0.25 + u * TURN_V1[0] / 2, 0.0), r"\mathbf{v}_1", pos="below", gap=3)
    open_arrow(a, (1.55, 0.9), (1.55, 0.9 + u * TURN_V2[1]), color="ink", w=0.03, head=0.12)
    a.label((1.75, 0.9 + u * TURN_V2[1] / 2), r"\mathbf{v}_2", pos="right", gap=3)
    north(a, (0.4, 1.2))
    k = 0.09
    o = (1.2, 0.1)
    top = (o[0], o[1] + k * TURN_V2[1])
    end = (top[0] - k * TURN_V1[0], top[1])
    open_arrow(b, o, top, color="ink", w=0.03, head=0.12)
    b.label((o[0], (o[1] + top[1]) / 2), r"\mathbf{v}_2", pos="right", gap=5)
    open_arrow(b, top, end, color="ink", w=0.03, head=0.12)
    b.label(((top[0] + end[0]) / 2, top[1]), r"-\mathbf{v}_1", pos="above", gap=5)
    open_arrow(b, o, end, color="accent", w=0.03, head=0.12)
    b.label(((o[0] + end[0]) / 2, (o[1] + end[1]) / 2), r"\Delta\mathbf{v}", pos="below left", color="accent", gap=5)
