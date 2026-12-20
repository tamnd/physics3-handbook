"""M2, Chapter 10, fig:dsp-lab-setup. The set-up of lab:dsp-ripples from the side, in centimetres. A glass dish
(base 0.7 cm, walls 5 cm high) on white paper holds water 1.5 cm deep, so the surface is s = 2.2 cm above the paper.
A loudspeaker on books, cone up, drives a bendy straw whose tip dips into the water near the left wall. A lamp at
H = 1.0 m above the paper (drawn lower) lights the ripples, and the crests make bright lines on the paper. The dish,
the water and the straw are to scale; the height of the ripples is drawn larger."""

import math

from phb.figlib import FULL, figure, style, tint

from _m2_10d import H_TRAY, SURF

ALT = ("A side view of the lab. A glass dish stands on white paper and holds a shallow layer of water. To its left a "
       "loudspeaker lies on books with its cone facing up. A bendy straw is taped to the cone, reaches over the wall "
       "of the dish and dips its tip into the water. Ripples spread from the tip. High above, a lamp shines down, and "
       "the crests of the ripples make bright lines on the paper under the dish. Marks show the depth h of the water, "
       "the height s of the water surface above the paper and the height H of the lamp.")

BASE, WALL, TOP = 0.7, 0.5, 5.0
X0, X1 = 0.0, 30.0
S = 100 * SURF                    # cm, the water surface above the paper
TIP = 2.0                         # cm, the tip of the straw from the inner wall
LAM = 1.21                        # cm, the ripples of 20 Hz in the simulated readings
LAMP_Y = 14.0                     # cm in the drawing; the real lamp is at 100 cm


def box(c, x0, y0, x1, y1, fill, width=style.CTRL):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color="ink", width=width)


@figure("m2-10-lab-setup", size=(FULL, 2.3), alt=ALT)
def setup(c):
    # The paper and the table.
    c.path([(-13.0, 0.0), (37.0, 0.0)], color="ink", width=style.CURVE)
    c.path([(-1.0, -0.12), (31.0, -0.12)], color="mutedtext", width=style.CURVE)
    c.text((24.0, -0.12), "white paper", pos="below", gap=3)
    # The dish: base and two walls, in glass.
    glass = tint("accent", 0.9)
    box(c, X0, 0.0, X1, BASE, glass)
    box(c, X0, BASE, X0 + WALL, TOP, glass)
    box(c, X1 - WALL, BASE, X1, TOP, glass)
    # The water, with ripples to the right of the tip (height drawn larger).
    xi = X0 + WALL
    xt = xi + TIP
    pts = [(xi, S)]
    n = 300
    for i in range(n + 1):
        x = xt + (X1 - WALL - xt) * i / n
        a = 0.12 * math.exp(-(x - xt) / 18.0)
        pts.append((x, S + a * math.cos(2 * math.pi * (x - xt) / LAM)))
    pts += [(X1 - WALL, BASE), (xi, BASE)]
    c.polygon(pts, fill=tint("accent", 0.72), color=None)
    c.path(pts[:-2], color="accent", width=style.CTRL)
    c.text((22.0, 1.3), "water", pos="center")
    c.text((X1 - 4.0, TOP), "glass dish", pos="above", gap=3)
    # The loudspeaker on books, cone up.
    for i in range(3):
        box(c, -12.0 + 0.15 * (-1) ** i, 0.9 * i, -2.0 + 0.15 * (-1) ** i, 0.9 * (i + 1),
            tint("muted", 0.8 - 0.06 * (i % 2)))
    box(c, -10.5, 2.7, -3.5, 5.7, tint("ink", 0.3))
    c.path([(-10.0, 5.7), (-8.0, 6.6), (-6.0, 6.6), (-4.0, 5.7)], color="ink", width=style.CTRL)
    c.text((-12.3, 1.35), "books", pos="left", gap=3)
    c.text((-10.5, 4.2), "loudspeaker", pos="left", gap=3)
    # The straw: taped on the cone, over the wall, down into the water.
    c.path([(-7.0, 6.6), (xt - 0.6, 6.6), (xt, 6.0), (xt, S - 0.15)], color="ink", width=style.CURVE)
    c.text((-2.0, 6.6), "straw", pos="above", gap=3)
    # The lamp and its rays through two crests.
    c.polygon([(13.6, LAMP_Y), (16.4, LAMP_Y), (15.6, LAMP_Y - 0.8), (14.4, LAMP_Y - 0.8)], fill=tint("ink", 0.3),
              color="ink", width=style.CTRL)
    c.text((16.4, LAMP_Y - 0.3), "lamp", pos="right", gap=4)
    for xc in (11.0, 19.0):
        c.path([(15.0, LAMP_Y - 0.8), (xc, S + 0.1), (xc + (xc - 15.0) * S / (LAMP_Y - 0.8 - S) * 0.9, 0.0)],
               color="accent", width=style.CONSTR, dash="dashed")
    # Heights: H of the lamp, s of the surface, h of the water.
    c.path([(35.5, 0.0), (35.5, LAMP_Y - 0.4)], color="ink", width=style.CTRL, arrow="<->")
    c.label((35.5, 8.0), "H = 1.0\\ \\mathrm{m}", pos="right", gap=3)
    c.path([(35.1, 9.6), (35.9, 10.0)], color="ink", width=style.CTRL)
    c.path([(35.1, 9.9), (35.9, 10.3)], color="ink", width=style.CTRL)
    c.path([(31.8, 0.0), (31.8, S)], color="ink", width=style.CTRL, arrow="<->")
    c.path([(X1, S), (32.3, S)], color="ink", width=style.AXIS, dash="dotted")
    c.label((31.8, S / 2), "s", pos="right", gap=3)
    c.path([(27.6, BASE), (27.6, S)], color="ink", width=style.CTRL, arrow="<->")
    c.label((27.6, (BASE + S) / 2), "h", pos="left", gap=3)
    assert abs((S - BASE) - 100 * H_TRAY) < 1e-9
