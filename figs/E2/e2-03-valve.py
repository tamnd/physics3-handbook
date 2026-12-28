"""E2, Chapter 3, fig:dio-valve. The 1N4148 as a part, and a diode as a valve for current.

(a) The glass body of the 1N4148, about 3.4 mm long and 1.9 mm across [vishay2024diode], drawn large, with its black
band at the cathode, its leads, and the symbol below it with the bar on the side of the band. (b) Two loops
of a battery of 4.5 V, a diode and a lamp: with the triangle along the current from the + terminal the lamp lights
(rays drawn), turned round it stays dark.
"""

from _e2_01 import diode

from phb.figlib import FILL, FULL, figure, tint
from phb.figlib import physics as ph

ALT = ("Two panels. The first shows a small glass diode drawn large: a rounded body about 3.4 millimetres long with "
       "a wire lead at each end and a black band near the right end. The left lead is the anode and the right lead, "
       "by the band, is the cathode. Below it is the symbol, a triangle pointing right with a bar at its tip, on the "
       "side of the band. The second panel shows two circuits, each a battery of 4.5 volts, a diode and a lamp in a "
       "loop. In the left circuit the diode points along the current from the positive terminal and the lamp is "
       "lit, drawn with short rays. In the right circuit the diode is turned round and the lamp is dark.")


def loop(c, x0: float, forward: bool):
    """A loop of a battery (on the left, + at the top, its label inside the loop), a diode along the top and a lamp
    on the right."""
    ph.battery(c, (x0, 0.3), (x0, 0.9), r"4.5\ \mathrm{V}", size=0.12, plate=0.22, side=-1)
    ph.wire(c, [(x0, 0.9), (x0, 1.3), (x0 + 0.25, 1.3)])
    if forward:
        diode(c, (x0 + 0.25, 1.3), (x0 + 0.95, 1.3))
    else:
        diode(c, (x0 + 0.95, 1.3), (x0 + 0.25, 1.3))
    ph.wire(c, [(x0 + 0.95, 1.3), (x0 + 1.2, 1.3), (x0 + 1.2, 1.0)])
    ph.lamp(c, (x0 + 1.2, 1.0), (x0 + 1.2, 0.2))
    ph.wire(c, [(x0 + 1.2, 0.2), (x0 + 1.2, 0.0), (x0, 0.0), (x0, 0.3)])
    if forward:
        ph.current(c, (x0 + 0.5, 0.0), (x0 + 0.1, 0.0), label="I", side=-1)
        for d in ((1, 0), (0.7, 0.7), (0.7, -0.7)):
            p = (x0 + 1.2 + 0.28 * d[0], 0.6 + 0.28 * d[1])
            q = (x0 + 1.2 + 0.42 * d[0], 0.6 + 0.42 * d[1])
            c.path([p, q], color="accent", width=0.8)
        c.text((x0 + 0.6, -0.15), "lit", pos="below", size="footnotesize", color="accent")
    else:
        c.text((x0 + 0.6, -0.15), "dark", pos="below", size="footnotesize")


@figure("e2-03-valve", size=(FULL, 1.9), panels=2, share=True, ratios=(1.0, 1.45), alt=ALT)
def valve(a, b):
    # the body, 3.4 mm by 1.9 mm, drawn 1.0 by 0.56
    x0, x1, h = 0.4, 1.4, 0.28
    a.path([(0.0, 1.2), (x0, 1.2)], color="muted", width=1.2)
    a.path([(x1, 1.2), (1.8, 1.2)], color="muted", width=1.2)
    a.rounded_rect(x0, 1.2 - h, x1, 1.2 + h, 0.12, color=None, fill=tint("accent", 0.85), layer=FILL)
    a.rounded_rect(x0, 1.2 - h, x1, 1.2 + h, 0.12, color="ink", width=0.9)
    a.path([(1.12, 1.2 - h), (1.25, 1.2 - h), (1.25, 1.2 + h), (1.12, 1.2 + h)], color=None, closed=True,
           fill="ink", layer=FILL)
    a.text((0.38, 1.2), "anode", pos="below left", size="footnotesize")
    a.text((1.42, 1.2), "cathode", pos="below right", size="footnotesize")
    a.text((1.19, 1.2 - h), "band", pos="below", size="footnotesize")
    a.label((0.9, 1.2 + h), r"3.4\ \mathrm{mm}", pos="above", size="footnotesize")
    diode(a, (0.2, 0.35), (1.6, 0.35), size=0.34)
    a.caption = "the part and its symbol"
    loop(b, 0.0, True)
    loop(b, 1.95, False)
    b.caption = "two ways round"
