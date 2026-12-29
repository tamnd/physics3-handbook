"""F5, Chapter 8, fig:lin-opening. The IEEE 14-bus case in the DC model, and its DC flows against the AC flows.

(a) A sketch of the 14 buses and their 20 connections, in the usual arrangement of the one-line diagram; the places
are chosen for clarity and are not geographic. Each connection is drawn with a width that grows with the size of its
DC flow, from Example_grid (grid_flows of _f5_08): 0.5 pt plus 2.5 pt for each 150 MW. An accent arrow at its middle
points along the flow; line 7-8 carries no real power in the DC model and has no arrow. The three transformers, 4-7,
4-9 and 5-6, are dashed. Accent squares mark buses 1 and 2, whose generators make real power. (b) The DC flow of
each connection against the AC flow of the case file, in MW, with the dashed line DC = AC. The largest gap is on
line 1-2, 147.84 against 156.80 MW.
"""

import math

from _f5_08 import grid_flows

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

BR, DC, AC = grid_flows()
assert len(BR) == 20 and sum(1 for e in BR if e[5] != 1) == 3
assert f"{DC[0]:.2f}" == "147.84" and f"{AC[0]:.2f}" == "156.80"
assert f"{max(abs(d - a) for d, a in zip(DC, AC)):.2f}" == "8.97"
assert sum(1 for d, a in zip(DC, AC) if abs(d - a) < 1) == 15

# the places of the buses 1 to 14 in the sketch
XY = [(0.3, 2.6), (0.9, 0.6), (4.2, 0.6), (3.4, 2.0), (1.7, 2.6), (1.7, 4.0), (4.4, 3.0), (5.5, 3.0), (3.6, 4.0),
      (2.9, 4.6), (2.3, 4.6), (0.8, 5.4), (1.9, 5.6), (3.4, 5.6)]
# the side of each bus number, clear of its connections
POS = ["above", "below", "below", "right", "above left", "left", "below", "below", "right", "above",
       "above", "left", "above", "above"]

ALT = ("Two panels. Left: a sketch of a power grid with 14 numbered dots joined by 20 straight connections, 17 solid "
       "and 3 dashed. Accent squares sit at dots 1 and 2. The connections are drawn in widths that differ: the one "
       "from 1 to 2 is the widest, those from 1 to 5, 2 to 3, 4 to 5 and 2 to 4 are wide, and those among dots 10 to "
       "14 at the top are thin. A small accent arrow on each connection, except the one from 7 to 8, points along "
       "it. Right: dots for the 20 connections, with the AC flow across and the DC flow up, both from minus 75 to "
       "160 megawatts, and a dashed diagonal line. All dots lie close to the line. The dot at the top right, "
       "labelled 1-2, lies a little below it, at about 157 across and 148 up.")


@figure("f5-08-opening", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def opening_fig(a, b):
    for (f, t, _, _, _, tap), d in zip(BR, DC):
        p, q = XY[f], XY[t]
        w = 0.5 + 2.5 * abs(d) / 150
        a.segment(p, q, color="ink", width=w, dash="dashed" if tap != 1 else "solid")
        if abs(d) > 0.5:
            s = 1 if d > 0 else -1
            ux, uy = (q[0] - p[0]), (q[1] - p[1])
            ln = math.hypot(ux, uy)
            ux, uy = s * ux / ln, s * uy / ln
            mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
            a.arrow((mx - 0.13 * ux, my - 0.13 * uy), (mx + 0.13 * ux, my + 0.13 * uy), color="accent",
                    width=style.VECTOR)
    for i, (x, y) in enumerate(XY):
        if i in (0, 1):
            h = 0.13
            a.polygon([(x - h, y - h), (x + h, y - h), (x + h, y + h), (x - h, y + h)], fill=tint("accent", 0.3),
                      color="accent", width=style.VECTOR)
        else:
            a.point((x, y), r=2.2)
        # the squares of buses 1 and 2 are larger than the dots, so their numbers sit a little further out
        a.text((x, y + (0.1 if i == 0 else 0)), str(i + 1), pos=POS[i])
    a.caption = "the 14-bus grid"
    g = ph.Frame(b, (-75, 160), (-75, 160), box=(0, 0, 2.2, 2.2))
    g.axes("P_\\mathrm{AC}", "P_\\mathrm{DC}", "MW", "MW", xticks=[-50, 0, 50, 100, 150],
           yticks=[-50, 0, 50, 100, 150], grid=False)
    b.segment(g(-75, -75), g(160, 160), color="muted", width=style.CTRL, dash="dashed")
    for d, ac in zip(DC, AC):
        g.point(ac, d, r=1.8)
    b.text(g(AC[0], DC[0]), "1-2", pos="below")
    b.caption = "DC against AC"
