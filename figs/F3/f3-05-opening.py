"""F3, Chapter 5, fig:grd-opening. The temperature of a room with a heater and a window, and the flow of its heat.

(a) The model of _f3_05.room on the room of 5.0 m by 4.0 m, as grey bands every 1 C (darker is warmer) with the
isotherms; the arrows of the heat flow, along -grad T, with a length that grows with |grad T|; and one path of the heat
(accent), a field line of -grad T from beside the heater to the window. (b) T along the middle line y = 2.0 m, from
the heater to the window: 27 C, 19 C in the middle and 13 C at the glass (asserted in _f3_05).
"""

import math

import numpy as np
from _f3_05 import ROOM_BOX, arrow_grid, grad, level_label, line_with_arrow, room, sample, shade, trace

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LEVELS = list(range(14, 27))
GRID = sample(room, ROOM_BOX, 100)


def flow(x, y):
    return -grad(room, x, y)


START = (0.15 + 0.45 * np.cos(0.45), 2.0 + 0.45 * np.sin(0.45))   # on a ring round the heater
PATH = trace(flow, START, ROOM_BOX, h=0.02, stop=lambda p: p[0] > 4.97)
D = (3.75, 0.95)                                                  # a point near the door
assert PATH[-1][0] > 4.9 and 1.0 < PATH[-1][1] < 3.0          # the path ends on the window

ALT = ("(a) A map of a room seen from above, 5 metres wide and 4 metres deep, shaded in grey: dark at a heater in the "
       "middle of the left wall, light at a window in the middle of the right wall. Thin lines of equal temperature "
       "make rings round the heater and bend round the window. Small arrows point away from the heater and toward "
       "the window, across the lines, longest near the heater and near the window. A coloured curve runs from "
       "beside the heater, across the lines, to the window. A point D near a door in the lower wall has a thicker "
       "arrow that points to the right and a little up, toward the window side. (b) A graph of the temperature along the middle of the "
       "room: 27 degrees at the heater, falling to about 19 degrees in the middle, and to 13 degrees at the window.")


@figure("f3-05-opening", size=(FULL, 2.45), panels=2, ratios=(1.15, 1.0), share=False, alt=ALT)
def opening(a, b):
    lines = shade(a, GRID, LEVELS, width=style.CONSTR)
    arrow_grid(a, flow, np.arange(0.45, 4.8, 0.5), np.arange(0.4, 3.9, 0.5), scale=0.09, cap=0.42, least=0.12,
               skip=lambda x, y: (x < 0.5 and abs(y - 2) < 0.4) or math.dist((x, y), D) < 0.45)
    line_with_arrow(a, PATH, color="accent", width=style.CURVE, at=0.45, head=0.06)
    x0, x1, y0, y1 = ROOM_BOX
    a.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="ink", width=style.CURVE, closed=True)
    a.path([(0.0, 1.55), (0.12, 1.55), (0.12, 2.45), (0.0, 2.45)], color="ink", width=style.VECTOR, closed=True,
           fill="white")
    a.path([(5.0, 1.0), (5.0, 3.0)], color="white", width=2.4)
    a.path([(4.96, 1.0), (4.96, 3.0)], color="ink", width=style.CONSTR)
    a.path([(5.04, 1.0), (5.04, 3.0)], color="ink", width=style.CONSTR)
    a.path([(3.2, 0.0), (4.0, 0.0)], color="white", width=2.4)          # the door, open into the room
    a.path([(3.2, 0.0), (3.2, 0.8)], color="ink", width=style.VECTOR)
    a.path([(3.2 + 0.8 * np.cos(t), 0.8 * np.sin(t)) for t in np.linspace(0, np.pi / 2, 24)], color="ink",
           width=style.CONSTR, dash="dashed")
    d = -grad(room, *D) / np.hypot(*grad(room, *D)) * 0.55
    a.path([D, (D[0] + d[0], D[1] + d[1])], color="ink", width=style.CURVE, arrow="->")
    a.point(D, color="ink")
    a.label(D, r"\mathrm{D}", pos="above", size="footnotesize", halo=True)
    a.text((3.6, -0.05), "door", pos="below", size="footnotesize", halo=True)
    a.text((0.18, 2.7), "heater", pos="above right", size="footnotesize", halo=True)
    a.text((4.9, 3.05), "window", pos="above left", size="footnotesize", halo=True)
    for lev, near in ((25, (0.75, 1.0)), (21, (1.2, 3.6)), (19, (2.4, 3.6)), (15, (4.1, 3.6))):
        level_label(a, lines[lev], rf"{lev}", near)
    a.caption = "the map of the room"

    f = ph.Frame(b, (0, 5), (10, 28), box=(0, 0, 3.0, 2.2))
    f.axes("x", "T", "m", r"^\circ C", xticks=[0, 1, 2, 3, 4, 5], yticks=[10, 15, 20, 25])
    f.curve(lambda x: room(x, 2.0), 0, 5)
    f.point(0, room(0, 2.0), color="accent")
    f.point(5, room(5, 2.0), color="accent")
    b.text(f(0.25, 27.0), "heater", pos="right", size="footnotesize")
    b.text(f(4.8, 12.6), "window", pos="left", size="footnotesize")
    b.caption = "along the middle line"
