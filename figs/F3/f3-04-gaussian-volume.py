"""F3, Chapter 4, fig:mul-gaussian-volume. The hill e^{-(x^2 + y^2)/a^2}, one shell of it, and its slice y = 0.

The surface is drawn for a = 1 over the square -2.5a <= x, y <= 2.5a, with the heights stretched 1.6 times so that
the hill shows; the quarter x, y > 0 that faces the camera is cut away, so that the cut faces x = 0 and y = 0 show
the profile e^{-r^2/a^2}. The surface is shaded by the light on its slope, painted from the back to the front, with
a mesh every 0.5a. The shell of the accent stands on the ring a <= r <= 1.15a (dr = 0.15a) up to the surface; it
shows as a quarter in the cut and as two strips on the cut faces. The back wall y = -3a carries the slice y = 0, the
curve e^{-x^2/a^2}, with its area shaded. The volume pi a^2 (the sum of the shells 2 pi r e^{-r^2/a^2} dr) and the
area sqrt(pi) a of the slice are computed by Gauss-Legendre quadrature (asserted). The camera has x toward the lower
left and y toward the lower right, as in chapter 1, turned so that the back wall faces the reader.
"""

import math

import numpy as np

from phb.figlib import figure, style, tint

AZ, EL, ZS, L = 60.0, 22.0, 1.6, 2.5               # the camera, the stretch of the heights, the half side
R1, DR, N, MESH, WALL = 1.0, 0.15, 40, 4, -3.0      # the shell, cells per side, cells per mesh line, the wall
XG, WG = np.polynomial.legendre.leggauss(40)
RS, WR = 4 * (XG + 1), 4 * WG                       # r from 0 to 8a: the rest is below 1e-27
VOL = float(np.sum(WR * 2 * math.pi * RS * np.exp(-RS ** 2)))
XS, WX = 6 * XG, 6 * WG
AREA = float(np.sum(WX * np.exp(-XS ** 2)))
assert abs(VOL - math.pi) < 1e-12 and abs(AREA - math.sqrt(math.pi)) < 1e-12
assert math.erf(L) ** 2 > 0.998                     # the square holds all but 0.2 percent of the volume
SHELL = 2 * math.pi * R1 * math.exp(-R1 ** 2) * DR
assert abs(SHELL - math.pi * (math.exp(-R1 ** 2) - math.exp(-(R1 + DR) ** 2))) < 0.1 * SHELL

ALT = ("A round hill in space over a square base: a smooth grey surface of height 1 at the centre that falls to "
       "nearly zero at the edges, with a light mesh on it. The quarter of the hill facing the reader is cut away, "
       "so that two vertical cut faces show its bell-shaped profile. In the cut a thin cylindrical shell stands on "
       "a ring of the base at the radius r and of the width d r, up to the surface, in the accent colour; it "
       "continues as accent strips on the two cut faces. The shell is labelled volume 2 pi r e to the minus r "
       "squared over a squared d r, and the hill volume pi a squared. On a wall behind the hill, the curve e to the "
       "minus x squared over a squared, the slice y = 0, with the area under it shaded and labelled area square "
       "root of pi times a.")


def height(x, y):
    return ZS * np.exp(-(np.asarray(x) ** 2 + np.asarray(y) ** 2))


def shade(x, y) -> str:
    """The grey of the surface at (x, y): lighter where it faces the light."""
    f = height(x, y)
    n = np.array([2 * x * f, 2 * y * f, 1.0])
    light = np.array([0.45, -0.35, 1.0])
    b = float(n @ light / np.linalg.norm(n) / np.linalg.norm(light))
    return tint("muted", round(0.42 + 0.5 * b, 2))


def profile(t0, t1, n=60):
    return np.linspace(t0, t1, n)


@figure("f3-04-gaussian-volume", size=(4.75, 2.75), view=(AZ, EL), alt=ALT)
def gaussian_volume(c):
    a, e = math.radians(AZ), math.radians(EL)
    ex, ey = math.cos(a), math.sin(a)
    t = profile(-L, L, 121)
    wall = [(-L, WALL, 0), (L, WALL, 0), (L, WALL, 1.2 * ZS), (-L, WALL, 1.2 * ZS)]
    c.path(wall, color="muted", width=style.CONSTR, closed=True, fill="white", layer=1)
    c.path([(-L, WALL, 0)] + [(x, WALL, z) for x, z in zip(t, height(t, 0))] + [(L, WALL, 0)], color=None,
           closed=True, fill=tint("muted", 0.72), layer=1)
    c.path([(x, WALL, z) for x, z in zip(t, height(t, 0))], color="ink", width=style.CURVE, layer=1)

    h = 2 * L / N
    cells, edges = [], {}
    for i in range(N):
        for j in range(N):
            x0, y0 = -L + i * h, -L + j * h
            if x0 >= -1e-9 and y0 >= -1e-9:
                continue                               # the quarter that is cut away
            cells.append(((x0 + h / 2) * ex + (y0 + h / 2) * ey, i, j))
    cells.sort()
    order = {(i, j): k for k, (_, i, j) in enumerate(cells)}
    for (i, j), k in order.items():
        for key in (("x", i, j), ("x", i + 1, j), ("y", i, j), ("y", i, j + 1)):
            if key[1 if key[0] == "x" else 2] % MESH == 0:
                edges[key] = max(edges.get(key, -1), k)
    after = {}
    for key, k in edges.items():
        after.setdefault(k, []).append(key)
    for k, (_, i, j) in enumerate(cells):
        x0, y0 = -L + i * h, -L + j * h
        xs, ys = [x0, x0 + h, x0 + h, x0], [y0, y0, y0 + h, y0 + h]
        col = shade(x0 + h / 2, y0 + h / 2)
        c.path(list(zip(xs, ys, height(xs, ys))), color=col, width=0.3, closed=True, fill=col, layer=1)
        for kind, p, q in after.get(k, []):
            s = profile(0, h, 5)
            if kind == "x":
                x, ys2 = -L + p * h, -L + q * h + s
                pts = list(zip([x] * 5, ys2, height(x, ys2)))
            else:
                xs2, y = -L + p * h + s, -L + q * h
                pts = list(zip(xs2, [y] * 5, height(xs2, y)))
            c.path(pts, color=tint("ink", 0.55), width=0.3, layer=1)

    u = profile(0, L, 61)
    w = profile(R1, R1 + DR, 9)
    for face in ((lambda s, z: (s, 0, z)), (lambda s, z: (0, s, z))):
        c.path([face(0, 0)] + [face(s, z) for s, z in zip(u, height(u, 0))] + [face(L, 0)], color="ink",
               width=style.CTRL, closed=True, fill=tint("muted", 0.93), layer=1)
        c.path([face(R1, 0)] + [face(s, z) for s, z in zip(w, height(w, 0))] + [face(R1 + DR, 0)],
               color="accent", width=style.CTRL, closed=True, fill=tint("accent", 0.55), layer=1)
    c.path([(0, 0, 0), (L, 0, 0), (L, L, 0), (0, L, 0)], color="muted", width=style.CONSTR, closed=True,
           fill=tint("muted", 0.97), layer=1)
    c.path([(0, 0, 0), (0, 0, ZS)], color="ink", width=style.CTRL, layer=1)
    q = math.radians(45)
    c.path([(0, 0, 0), (R1 * math.cos(q), R1 * math.sin(q), 0)], color="ink", width=style.CTRL, layer=1)
    phi = np.radians(np.linspace(0, 90, 46))
    ro, ri = R1 + DR, R1
    zo, zi = height(ro, 0), height(ri, 0)
    ring = [(ro * math.cos(p), ro * math.sin(p), 0) for p in phi]
    ring += [(ri * math.cos(p), ri * math.sin(p), 0) for p in phi[::-1]]
    c.path(ring, color="accent", width=style.CONSTR, closed=True, fill=tint("accent", 0.55), layer=1)
    outer = [(ro * math.cos(p), ro * math.sin(p), 0) for p in phi]
    outer += [(ro * math.cos(p), ro * math.sin(p), zo) for p in phi[::-1]]
    c.path(outer, color="accent", width=style.CTRL, closed=True, fill=tint("accent", 0.5), opacity=0.55, layer=1)
    top = [(ro * math.cos(p), ro * math.sin(p), zo) for p in phi]
    top += [(ri * math.cos(p), ri * math.sin(p), zi) for p in phi[::-1]]
    c.path(top, color="accent", width=style.CTRL, closed=True, fill=tint("accent", 0.6), layer=1)

    c.path([(0, 0, ZS), (0, 0, 1.45 * ZS)], color="ink", width=style.AXIS, arrow="->")
    c.label((0, 0, 1.45 * ZS), "z", pos="above", gap=2)
    c.label((0, 0, ZS), "1", pos="above left", gap=2)
    c.path([(L, 0, 0), (L + 0.6, 0, 0)], color="ink", width=style.AXIS, arrow="->")
    c.label((L + 0.6, 0, 0), "x", pos="below left", gap=1.5)
    c.path([(0, L, 0), (0, L + 0.6, 0)], color="ink", width=style.AXIS, arrow="->")
    c.label((0, L + 0.6, 0), "y", pos="below right", gap=1.5)
    c.label((0.5 * R1 * math.cos(q), 0.5 * R1 * math.sin(q), 0), "r", pos="right", gap=2)
    b = math.radians(30)
    c.label((ro * math.cos(b), ro * math.sin(b), 0), "\\mathrm{d}r", pos="below left", gap=2)
    foot = c.P((ro * math.cos(q), ro * math.sin(q), 0))
    c.construction(foot + (0, -0.06), foot + (0, -0.95))
    c.text(foot + (0, -0.95), "volume $2\\pi r\\,e^{-r^2/a^2}\\,\\mathrm{d}r$", pos="below")
    c.text(c.P((-0.6, 1.2, ZS)) + (0.4, 0.2), "volume $\\pi a^2$", pos="right")
    area = c.P((1.6, WALL, 0.72 * ZS))                # left of the curve, clear of the wall edge
    c.text(area, "area", pos="center")
    c.text(area + (0, -0.18), "$\\sqrt{\\pi}\\,a$", pos="center")
