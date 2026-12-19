"""M1, Chapter 8, fig:race-lab-setup. The set-up of lab:rolling-race: a board of length L = 1.000 m on a stack of books,
so that the start line is h = 0.174 m above the finish line (10 degrees). A ruler holds the body at the start, a box
with a towel catches it after the finish, and a phone at the side films the board."""

import math

from _m1_08 import LAB_ANGLE, LAB_H, LAB_L, ground, wheel

from phb.figlib import WIDE, figure, style, tint

assert abs(LAB_ANGLE - 10.02) < 0.01

ALT = ("A board slopes down to the right from a stack of three books on the floor. At the top a ruler stands across "
       "the board, at the start line, and a can rests against it. A finish line is marked near the bottom end, and "
       "a box with a towel in it waits after the end. A dimension line along the board gives its length L from the "
       "start to the finish, and a vertical dimension line gives the height h of the start above the finish. A phone "
       "on a stand at the side of the board films it.")

S = 4.5                                 # drawing units per metre


@figure("m1-08-race-lab-setup", size=(WIDE, 1.9), alt=ALT)
def setup(c):
    t = math.radians(LAB_ANGLE)
    fin = (S * LAB_L * math.cos(t), 0.12)
    st = (0.0, 0.12 + S * LAB_H)
    ground(c, -1.2, fin[0] + 1.8, y=0.0)
    ux, uy = math.cos(t), -math.sin(t)
    a = (st[0] - 0.3 * ux, st[1] - 0.3 * uy)
    b = (fin[0] + 0.15 * ux, fin[1] + 0.15 * uy)
    nx, ny = -uy * 0.08, ux * 0.08
    c.polygon([a, b, (b[0] - nx, b[1] - ny), (a[0] - nx, a[1] - ny)], fill=tint("muted", 0.6), color="ink",
              width=style.VECTOR)
    for k, w in enumerate((1.0, 0.9, 0.95)):
        y0 = k * (a[1] - 0.08) / 3
        y1 = (k + 1) * (a[1] - 0.08) / 3
        c.polygon([(-0.95, y0), (-0.95 + w, y0), (-0.95 + w, y1), (-0.95, y1)],
                  fill=tint("muted", 0.85 - 0.12 * k), color="ink", width=style.CTRL)
    c.text((-0.45, (a[1] - 0.08) / 2), "books", pos="center", size="footnotesize")
    c.segment(st, (st[0] - 0.55 * uy, st[1] + 0.55 * ux), color="ink", width=style.CURVE)
    c.text((st[0] - 0.55 * uy, st[1] + 0.55 * ux), "ruler", pos="above")
    r = 0.17
    wheel(c, (st[0] + (r + 0.04) * ux - r * uy, st[1] + (r + 0.04) * uy + r * ux), r, kind="can")
    c.segment((fin[0] + 1.5 * nx, fin[1] + 1.5 * ny), (fin[0] - 1.5 * nx, fin[1] - 1.5 * ny), color="accent",
              width=style.VECTOR)
    bx = fin[0] + 0.3
    c.path([(bx, 0.06), (bx, 0), (bx + 0.9, 0), (bx + 0.9, 0.35)], color="ink", width=style.VECTOR)
    c.path([(bx + 0.05, 0.12), (bx + 0.3, 0.2), (bx + 0.55, 0.1), (bx + 0.85, 0.18)], color="muted",
           width=style.CTRL, smooth=True)
    c.text((bx + 0.9, 0.4), "catch box", pos="above")
    off = 0.38
    q0 = (st[0] - off * uy, st[1] + off * ux)
    q1 = (fin[0] - off * uy, fin[1] + off * ux)
    c.arrow(q0, q1, color="ink", width=style.CTRL, both=True, label="L", pos="above right", at=0.5)
    c.helper(st, (fin[0] + 0.05, st[1]))
    c.arrow((fin[0] + 0.05, st[1]), (fin[0] + 0.05, fin[1]), color="ink", width=style.CTRL, both=True, label="h",
            pos="right", at=0.5)
    ph = (1.6, -0.15)
    c.rounded_rect(ph[0], ph[1] - 0.55, ph[0] + 0.3, ph[1], 0.05, color="ink", width=style.VECTOR,
                   fill=tint("muted", 0.4))
    c.circle((ph[0] + 0.15, ph[1] - 0.12), 0.05, color="white", width=style.CTRL, fill="white")
    c.text((ph[0] + 0.35, ph[1] - 0.3), "phone, at the side", pos="right")
