"""M2, Chapter 11, fig:wsp-rect-modes. The modes (1, 1), (2, 1), (1, 2) and (2, 2) of a rectangular membrane
L_x = 0.40 m by L_y = 0.30 m seen from above, with the sign of the displacement at one instant and the nodal lines.
The frequencies are f_mn = (v/2) sqrt((m/L_x)^2 + (n/L_y)^2) with v = sqrt(S/sigma), S = 2000 N/m and
sigma = 0.35 kg/m^2, as in ex:wsp-rect-frequencies: 157, 227, 269 and 315 Hz."""

import math

from phb.figlib import FULL, figure

from phb.figlib import tint

LX, LY = 0.40, 0.30
V = math.sqrt(2000 / 0.35)


def freq(m, n):
    return V / 2 * math.hypot(m / LX, n / LY)


assert [round(freq(*k)) for k in ((1, 1), (2, 1), (1, 2), (2, 2))] == [157, 227, 269, 315]

ALT = ("Four rectangles, each 0.40 by 0.30 metres, seen from above. Each shows one mode of a membrane with fixed "
       "edges: the parts that move up are tinted red, the parts that move down grey, and the nodal lines between "
       "them are solid red lines. Mode (1, 1) has no nodal line and a frequency of 157 hertz. Mode (2, 1) has one "
       "nodal line across the middle of the long side, at 227 hertz. Mode (1, 2) has one nodal line along the "
       "long side, at 269 hertz. Mode (2, 2) has both lines, at 315 hertz.")


@figure("m2-11-rect-modes", size=(FULL, 1.55), panels=4, alt=ALT)
def rect_modes(*cs):
    for c, (m, n) in zip(cs, ((1, 1), (2, 1), (1, 2), (2, 2)), strict=True):
        for i in range(m):
            for j in range(n):
                x0, x1, y0, y1 = i * LX / m, (i + 1) * LX / m, j * LY / n, (j + 1) * LY / n
                col = tint("accent", 0.72) if (i + j) % 2 == 0 else tint("muted", 0.8)
                c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=None, closed=True, fill=col, layer=1)
        c.path([(0, 0), (LX, 0), (LX, LY), (0, LY)], closed=True, color="ink", width=0.9)
        for i in range(1, m):
            c.path([(i * LX / m, 0), (i * LX / m, LY)], color="accent", width=1.2)
        for j in range(1, n):
            c.path([(0, j * LY / n), (LX, j * LY / n)], color="accent", width=1.2)
        for i in range(m):
            for j in range(n):
                s = "+" if (i + j) % 2 == 0 else "-"
                c.label(((i + 0.5) * LX / m, (j + 0.5) * LY / n), s, pos="center", color="mutedtext")
        c.label((LX / 2, LY), f"f_{{{m}{n}}} = {round(freq(m, n))}\\ \\mathrm{{Hz}}", pos="above", gap=3)
        c.caption = f"$({m}, {n})$"
    a = cs[0]
    a.label((LX / 2, 0), "L_x", pos="above", gap=3)       # inside the frame, so that the panels line up
    a.label((0, LY / 2), "L_y", pos="right", gap=3)
