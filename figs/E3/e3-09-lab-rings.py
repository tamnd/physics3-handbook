"""E3, Chapter 9, fig:fpi-lab-rings. The rings of a glass plate in the lab, from simulated readings.

The model of the lab: window glass of index n = 1.52 and thickness d = 4.00 mm, red light of 650 nm, the card at
D = 2.00 m from the image of the focus. The step of the squares of the radii is S = D^2 n lambda / d = 988 mm^2
(eq:fpi-plate-rings), and the order at the centre m0 = 2 n d / lambda = 18707.69 (both asserted). As in the text the
excess is taken as q = 0.37, so m0 = m1 + q with m1 whole, and the order at the radius r is m(r) = m1 + q - r^2 / S.

(a) The card from -100 to 100 mm both ways: the reflected irradiance sin^2(pi m(r)) of two equal beams, from dark
(m whole, a dark ring) to full red, painted in bands of 0.05 in the order with the gamma encoding of _e3_07 (rings
of equal colour merged). The dark ring p sits at r_p = sqrt(S (p - 1 + q)): r_1 = 19.1 mm and r_8 = 85.3 mm
(asserted); ten rings fall inside 100 mm. The bands beyond 100 mm are cut to the square of the card. A scale of mm
below.

(b) r_p^2 against p for the simulated readings of tbl:fpi-lab-rings, p = 1..8, r_p^2 = 361, 1369, 2401, 3481, 4356,
5329, 6400, 7225 mm^2, with the least-squares line, of slope 986.45 mm^2, which passes 412.67 mm^2 at p = 1 (both
asserted from the data); the slope has the standard error 11 mm^2 (asserted).
"""

import math

import numpy as np

from _e3_07 import hexcol, _encode
from _e3_09b import W
from phb.figlib import figure, style
from phb.figlib import physics as ph

N, D_PLATE, LAM, DIST = 1.52, 4.00, 650e-6, 2000.0     # mm
S = DIST ** 2 * N * LAM / D_PLATE
M0 = 2 * N * D_PLATE / LAM
assert round(S, 6) == 988.0 and round(M0, 2) == 18707.69
Q = 0.37


def r_dark(p):
    return math.sqrt(S * (p - 1 + Q))


assert round(r_dark(1), 1) == 19.1 and round(r_dark(8), 1) == 85.3
assert r_dark(10) < 100.0 < r_dark(11)

P = np.arange(1, 9)
R2 = np.array([361, 1369, 2401, 3481, 4356, 5329, 6400, 7225], float)
assert [round(v) ** 2 for v in np.sqrt(R2)] == list(R2) and list(np.sqrt(R2).astype(int)) == [19, 37, 49, 59, 66,
                                                                                             73, 80, 85]
SLOPE, ICEPT = np.polyfit(P, R2, 1)
AT1 = SLOPE + ICEPT
assert round(SLOPE, 2) == 986.45 and round(AT1, 2) == 412.67
SERR = math.sqrt(np.sum((R2 - (SLOPE * P + ICEPT)) ** 2) / (len(P) - 2) / np.sum((P - P.mean()) ** 2))
assert round(SERR) == 11

K = 0.02                    # drawing units per mm in (a)
RMAX = 100.0 * math.sqrt(2)

ALT = ("Two panels, from the model and the simulated readings of the table, not a measurement. (a) The card from "
       "minus 100 to 100 millimetres both ways: red light with dark rings centred on the hole, of the radii 19, "
       "37, 48, 58 millimetres and so on, closer together farther out, ten of them inside 100 millimetres. The "
       "rings are wide and soft. (b) The square of the ring "
       "radius, from 0 to 8000 square millimetres, against the ring number p from 1 to 8, for the simulated "
       "readings: eight points on a straight fitted line of slope 986 square millimetres.")


def red(v):
    e = _encode(v)
    return hexcol((0.88 * e, 0.16 * e, 0.10 * e))


def card(c):
    """Paint the irradiance on the card in bands of the order, from the outside in."""
    phis = list(np.arange(0.0, RMAX ** 2 / S, 0.05)) + [RMAX ** 2 / S]   # phi = r^2 / S, the fall of the order
    bands = []                                   # (outer radius, colour), from the centre out
    for f0, f1 in zip(phis[:-1], phis[1:]):
        v = math.sin(math.pi * (Q - 0.5 * (f0 + f1))) ** 2
        col = red(round(v * 40) / 40)
        r1 = math.sqrt(S * f1)
        if bands and bands[-1][1] == col:
            bands[-1] = (r1, col)
        else:
            bands.append((r1, col))
    h = 100.0 * K
    for r, col in reversed(bands):
        r *= K
        if r <= h:
            c.circle((0, 0), r, color=None, fill=col)
            continue
        n = max(90, int(4 * r / K / 2))
        pts = []
        for t in np.linspace(0, 2 * math.pi, n, endpoint=False):
            p = (min(h, max(-h, r * math.cos(t))), min(h, max(-h, r * math.sin(t))))
            if not pts or (abs(p[0] - pts[-1][0]) > 1e-9 or abs(p[1] - pts[-1][1]) > 1e-9):
                pts.append(p)
        keep = [pts[i] for i in range(len(pts))           # drop the inner points of the straight runs
                if not (abs(abs(pts[i][0]) - h) < 1e-9 and abs(pts[i - 1][0] - pts[i][0]) < 1e-9
                        and abs(pts[(i + 1) % len(pts)][0] - pts[i][0]) < 1e-9)
                and not (abs(abs(pts[i][1]) - h) < 1e-9 and abs(pts[i - 1][1] - pts[i][1]) < 1e-9
                         and abs(pts[(i + 1) % len(pts)][1] - pts[i][1]) < 1e-9)]
        c.polygon(keep, fill=col, color=None)
    c.path([(-h, -h), (h, -h), (h, h), (-h, h)], color="ink", width=style.CONSTR, closed=True)
    y = -h - 0.3
    c.segment((-h, y), (h, y), color="ink", width=style.AXIS)
    for t in (-100, -50, 0, 50, 100):
        c.tick((t * K, y), (0, 1))
        c.label((t * K, y), f"{t}", pos="below", size="footnotesize", gap=2.6, tick=True)
    c.label((h, y), r"x\;(\mathrm{mm})", pos="right", gap=4)
    return len(bands)


@figure("e3-09-lab-rings", size=(W(1.0), 2.45), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def lab_rings(a, b):
    card(a)
    a.caption = "the card"
    f = ph.Frame(b, (0, 9), (0, 8000), box=(0, 0, 3.0, 2.2))
    f.axes("p", r"r_p^2", "", r"\mathrm{mm^2}", xticks=list(range(1, 9)), yticks=[0, 2000, 4000, 6000, 8000],
           grid=False, over=0.15)
    f.curve(([0.5, 8.5], [SLOPE * 0.5 + ICEPT, SLOPE * 8.5 + ICEPT]), color="accent", width=style.VECTOR)
    for p, r2 in zip(P, R2, strict=True):
        f.point(float(p), float(r2), r=2.2)
    b.text(f(5.0, SLOPE * 5.0 + ICEPT) + (0.1, -0.12), r"slope $986\ \mathrm{mm^2}$", pos="below right")
    b.caption = "simulated readings"
