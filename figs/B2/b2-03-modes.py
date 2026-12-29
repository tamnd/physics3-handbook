"""B2, Chapter 3, fig:ghg-modes, Section 3 (a dipole that changes). How molecules vibrate, as five sketches: the
stretch of nitrogen, which keeps the molecule the same at both ends; the symmetric stretch of carbon dioxide (no
change of dipole, 1333 cm^-1); its bend (667 cm^-1, 15.0 micrometres) and its antisymmetric stretch (2349 cm^-1, 4.26
micrometres), which change the dipole; and the bend of water (1595 cm^-1, 6.27 micrometres), a bent molecule with a
dipole at rest (refs/herzberg1945, refs/cccbdb2022). The arrows show the motion of the atoms, not to scale."""

import math

from phb.figlib import figure
from phb.figlib.tikz import tint

assert round(1e4 / 667, 1) == 15.0 and round(1e4 / 2349, 2) == 4.26 and round(1e4 / 1595, 2) == 6.27

ALT = ("Five sketches of molecules as balls with arrows for the motion of the atoms. Nitrogen, two N atoms moving "
       "apart: stretch, no dipole. Carbon dioxide, a straight O C O, in three ways: the two O atoms moving out "
       "together, symmetric stretch, no dipole; the C atom moving up and the two O atoms down, bend at 15.0 "
       "micrometres, dipole changes; the two O atoms moving left and the C atom right, antisymmetric stretch at "
       "4.26 micrometres, dipole changes. Water, a bent H O H, with the two H atoms moving towards each other: "
       "bend at 6.27 micrometres, dipole changes.")

R_BIG, R_H = 0.2, 0.13


def atom(c, x, y, name, r=R_BIG):
    c.circle((x, y), r, color="ink", width=0.6, fill=tint("ink", 0.88))
    c.label((x, y), f"\\mathrm{{{name}}}", pos="center", gap=0)


def bond(c, p, q, r0=R_BIG, r1=R_BIG):
    d = math.dist(p, q)
    ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    c.segment((p[0] + r0 * ux, p[1] + r0 * uy), (q[0] - r1 * ux, q[1] - r1 * uy), color="ink", width=1.0)


def mv(c, p, q):
    c.arrow(p, q, color="series2", width=1.0)


def caption(c, x, lines, active):
    for i, (kind, s) in enumerate(lines):
        y = -0.95 - 0.32 * i
        if kind == "m":
            c.label((x, y), s, pos="center")
        else:
            c.text((x, y), s, pos="center", color=("series1" if active and i == len(lines) - 1 else "ink"))


def linear(c, x, names):
    xs = [x - 0.6, x, x + 0.6] if len(names) == 3 else [x - 0.35, x + 0.35]
    for a, b in zip(xs, xs[1:]):
        bond(c, (a, 0), (b, 0))
    for xx, n in zip(xs, names):
        atom(c, xx, 0, n)
    return xs


@figure("b2-03-modes", size=(5.3, 2.2), aspect="equal", alt=ALT)
def modes(c):
    step = 2.4
    x0, x1, x2, x3, x4 = (i * step for i in range(5))
    c.text((x0, 0.95), "nitrogen", pos="center")
    c.text((x2, 0.95), "carbon dioxide", pos="center")
    c.text((x4, 0.95), "water", pos="center")
    # nitrogen: stretch
    a, b = linear(c, x0, ["N", "N"])
    mv(c, (a - 0.25, 0), (a - 0.6, 0))
    mv(c, (b + 0.25, 0), (b + 0.6, 0))
    caption(c, x0, [("t", "stretch"), ("t", "no dipole")], False)
    # carbon dioxide: symmetric stretch
    a, _, b = linear(c, x1, ["O", "C", "O"])
    mv(c, (a, 0.25), (a - 0.35, 0.25))
    mv(c, (b, 0.25), (b + 0.35, 0.25))
    caption(c, x1, [("t", "symmetric stretch"), ("t", "no dipole")], False)
    # carbon dioxide: bend
    a, m, b = linear(c, x2, ["O", "C", "O"])
    mv(c, (m, 0.25), (m, 0.6))
    mv(c, (a, -0.25), (a, -0.6))
    mv(c, (b, -0.25), (b, -0.6))
    caption(c, x2, [("t", "bend"), ("m", r"15.0\ \mu\mathrm{m}"), ("t", "dipole changes")], True)
    # carbon dioxide: antisymmetric stretch
    a, m, b = linear(c, x3, ["O", "C", "O"])
    for xx, d in ((a, -1), (m, 1), (b, -1)):
        mv(c, (xx - 0.15 * d, 0.3), (xx + 0.15 * d, 0.3))
    caption(c, x3, [("t", "antisymmetric stretch"), ("m", r"4.26\ \mu\mathrm{m}"), ("t", "dipole changes")], True)
    # water: bend
    o = (x4, 0.15)
    hs = [(x4 + s * 0.7 * math.sin(math.radians(52.25)), 0.15 - 0.7 * math.cos(math.radians(52.25))) for s in (-1, 1)]
    for h in hs:
        bond(c, o, h, R_BIG, R_H)
        atom(c, h[0], h[1], "H", R_H)
    atom(c, o[0], o[1], "O")
    for (hx, hy), s in zip(hs, (-1, 1)):
        mv(c, (hx + s * 0.1, hy - 0.22), (hx - s * 0.25, hy - 0.22))
    caption(c, x4, [("t", "bend"), ("m", r"6.27\ \mu\mathrm{m}"), ("t", "dipole changes")], True)
