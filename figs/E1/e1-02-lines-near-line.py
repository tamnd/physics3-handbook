"""E1, Chapter 2, fig:efl-lines-near-line. A point charge +q above a long line of negative charge, computed. The line
is a uniform segment from x = -8 to 8 with the density lambda = -0.4q per unit length, with the field of a finite
line in closed form (k = 1):
    E_x = lambda (1/r_right - 1/r_left),  E_y = (lambda/y) ((a - x)/r_right + (a + x)/r_left),
with r_left and r_right the distances to the two ends. Lines leave +q (12 of them) and end on the line. More lines
come in from far away above and below (the net charge is negative); the program starts them on the line, evenly
spaced, where no line of +q arrived, and follows them back against E. Far from +q they meet the line at right
angles."""

import math

import numpy as np

from _e1_02 import charge, draw_lines

from phb.figlib import WIDE, figure

A, LAM, Q = 8.0, -0.4, (0.0, 1.4)
BOX = (-3.4, 3.4, -1.0, 3.2)
ALT = ("A positive point charge above a long horizontal line of negative charge. The lines from the point charge "
       "spread out and curve down to end on the line. Further along the line, lines come in from above, straight down "
       "onto it, and from below, straight up onto it.")


def unit(x, y, sign):
    """The unit vector along sign*E at (x, y): the point charge +1 at Q and the segment; None where E = 0."""
    dx, dy = x - Q[0], y - Q[1]
    d2 = dx * dx + dy * dy
    f = 1.0 / (d2 * math.sqrt(d2))
    ex, ey = f * dx, f * dy
    rr, rl = math.hypot(x - A, y), math.hypot(x + A, y)
    ex += LAM * (1 / rr - 1 / rl)
    ey += LAM / y * ((A - x) / rr + (A + x) / rl)
    n = math.hypot(ex, ey)
    return None if n == 0 else (sign * ex / n, sign * ey / n)


def trace(start, sign, h=0.01, nmax=6000, box=(-8, 8, -4, 10)):
    """RK4 along sign*E/|E|; stops on the line (|y| < 0.01 inside the segment), near +q, or outside the box."""
    x, y = start
    pts = [(x, y)]
    for n in range(nmax):
        hh = h * max(1.0, min(abs(y), math.hypot(x - Q[0], y - Q[1])))
        k1 = unit(x, y, sign)
        k2 = unit(x + 0.5 * hh * k1[0], y + 0.5 * hh * k1[1], sign)
        k3 = unit(x + 0.5 * hh * k2[0], y + 0.5 * hh * k2[1], sign)
        k4 = unit(x + hh * k3[0], y + hh * k3[1], sign)
        x += hh * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]) / 6
        y += hh * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]) / 6
        pts.append((x, y))
        if n > 2 and abs(y) < 0.01 and abs(x) < A:
            pts.append((x, 0.0))
            return np.array(pts), "line"
        if n > 2 and math.hypot(x - Q[0], y - Q[1]) < 0.1:
            return np.array(pts), "charge"
        if not (box[0] <= x <= box[1] and box[2] <= y <= box[3]):
            return np.array(pts), None
    return np.array(pts), None


def compute():
    paths, landed = [], []
    n = 12
    for j in range(n):
        a = 2 * math.pi * (j + 0.5) / n
        pts, end = trace((Q[0] + 0.1 * math.cos(a), Q[1] + 0.1 * math.sin(a)), 1.0)
        paths.append(pts)
        if end == "line":
            landed.append(pts[-1][0])
    assert len(landed) == n, len(landed)
    # lines from far away: |lambda| per unit length on each side of the line, half of the 12 per unit charge
    gap = 1.0 / (n * abs(LAM) / 2)
    for x in np.arange(-A + gap / 2, A, gap):
        for side in (1, -1):
            if side == 1 and landed and min(abs(x - u) for u in landed) < gap * 0.75:
                continue
            if side == 1 and min(landed) < x < max(landed):
                continue
            pts, _ = trace((float(x), side * 0.012), -1.0)
            paths.append(pts[::-1])
    return paths


@figure("e1-02-lines-near-line", size=(WIDE, 2.5), alt=ALT)
def nearline(c):
    paths = compute()
    c.view(*BOX)
    draw_lines(c, paths, heads=(0.5,), clip=BOX)
    c.segment((BOX[0] - 0.2, 0.0), (BOX[1] + 0.2, 0.0), color="ink", width=1.6, layer=3)
    charge(c, Q, 1, r=0.14, label="+q", pos="above right")
