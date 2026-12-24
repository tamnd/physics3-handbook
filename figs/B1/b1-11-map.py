"""B1, Chapter 11, fig:wth-map, Section 1 (air pressure). A sketch of a weather map, not of a real day: a low L and a
high H, each ringed by isobars every 4 hPa (the low 1000-1008 hPa, the high 1016-1024 hPa, the line of 1012 hPa
between them), and arrows of the wind near the ground. In the northern half of the Earth the wind turns
anticlockwise around a low and clockwise around a high, and near the ground it crosses the isobars at a small angle
toward the low pressure: here 25 degrees."""

import math

from phb.figlib import figure

L, H = (2.3, 2.1), (7.1, 2.1)
RX, RY = 0.56, 0.42
TURN = math.radians(25)

ALT = ("A sketch of a weather map. On the left a capital L sits inside three nested ovals labelled 1000, 1004 and "
       "1008. On the right a capital H sits inside three nested ovals labelled 1024, 1020 and 1016. A wavy line "
       "labelled 1012 runs from top to bottom between them. Short arrows show the wind: around the L they go "
       "anticlockwise and point a little inward; around the H they go clockwise and point a little outward. A note "
       "reads isobars every 4 hPa.")


def ring(c, k):
    return [(c[0] + k * RX * math.cos(2 * math.pi * j / 96), c[1] + k * RY * math.sin(2 * math.pi * j / 96))
            for j in range(97)]


def wind(cv, c, k, ang, sense):
    """An arrow of length 0.42 at the angle ang on ring k around c: sense +1 anticlockwise and inward (a low),
    -1 clockwise and outward (a high)."""
    x, y = c[0] + k * RX * math.cos(ang), c[1] + k * RY * math.sin(ang)
    tx, ty = -k * RX * math.sin(ang) * sense, k * RY * math.cos(ang) * sense
    n = math.hypot(tx, ty)
    tx, ty = tx / n, ty / n
    a = TURN
    dx, dy = tx * math.cos(a) - ty * math.sin(a), tx * math.sin(a) + ty * math.cos(a)
    cv.arrow((x - 0.21 * dx, y - 0.21 * dy), (x + 0.21 * dx, y + 0.21 * dy), color="accent", width=0.9)


@figure("b1-11-map", size=(4.8, 2.3), alt=ALT)
def weather_map(c):
    for k, p in ((1, 1000), (2, 1004), (3, 1008)):
        c.curve(ring(L, k), color="ink", width=0.6)
        c.text((L[0], L[1] + k * RY), str(p), pos="center", halo=True)
    for k, p in ((1, 1024), (2, 1020), (3, 1016)):
        c.curve(ring(H, k), color="ink", width=0.6)
        c.text((H[0], H[1] + k * RY), str(p), pos="center", halo=True)
    mid = [(4.7 + 0.12 * math.sin(2.2 * y), y) for y in [0.2 + 3.8 * j / 60 for j in range(61)]]
    c.curve(mid, color="ink", width=0.6)
    c.text((4.7 + 0.12 * math.sin(2.2 * 3.5), 3.5), "1012", pos="center", halo=True)
    c.label(L, r"\mathbf{L}", pos="center", size="large")
    c.label(H, r"\mathbf{H}", pos="center", size="large")
    for ang in (0.3, 1.9, 3.5, 5.1):
        wind(c, L, 2.5, ang, 1)
        wind(c, H, 2.5, ang + 0.8, -1)
    for ang in (2.4, 5.6):
        wind(c, L, 1.5, ang, 1)
        wind(c, H, 1.5, ang, -1)
    c.text((4.7, 0.0), "isobars every 4 hPa", pos="below")
    c.view(0.5, 8.9, -0.3, 4.1)
