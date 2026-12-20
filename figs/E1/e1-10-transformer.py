"""E1, Chapter 10, fig:far-transformer. A transformer, not to scale.

A closed square core of iron, made of thin insulated sheets (the thin lines on the bottom limb). The primary coil of
N_p turns on the left limb joins an AC supply, V_p; the secondary coil of N_s turns, fewer, on the right limb joins
a load, V_s. The changing flux Phi_B goes round the core (the dashed loop) and through every turn of both coils.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

XO, YO = 1.3, 1.1              # the outer half width and half height of the core
LIMB = 0.4                     # the width of a limb
XI, YI = XO - LIMB, YO - LIMB  # the inner hole
XC, YC = XO - LIMB / 2, YO - LIMB / 2          # the middle line of the core, where the flux goes round
NP, NS = 9, 4                  # the turns drawn
HP, HS = 0.55, 0.4             # the half heights of the two coils
XS = 2.25                      # the line of the supply, and of the load on the other side
assert NP > NS and HP < YI and HS < YI

ALT = ("A square ring of iron. A primary coil of many turns on its left side joins an AC supply V p. A secondary coil "
       "of fewer turns on its right side joins a load V s. A dashed loop with arrows, labelled Phi B, goes round "
       "inside the iron through both coils.")


def ac_source(c, p, q, size=0.22):
    """An AC supply from p to q: a circle with one period of a sine wave in it."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    m = 0.5 * (p + q)
    u = (q - p) / np.linalg.norm(q - p)
    c.path([p, m - size * u], color="ink", width=style.CURVE)
    c.path([m + size * u, q], color="ink", width=style.CURVE)
    c.circle(m, size, color="ink", width=style.VECTOR, fill="white")
    s = np.linspace(-1, 1, 40)
    c.path(np.stack([m[0] + 0.6 * size * s, m[1] + 0.35 * size * np.sin(math.pi * s)], axis=1), color="ink",
           width=style.VECTOR)


def winding(c, x, n, h):
    """The near halves of n turns round the limb at x, from -h to h: lines across the limb, a little slanted.
    Gives back the ends of the top and the bottom turn on the outer side of the limb."""
    side = math.copysign(1.0, x)
    lo, hi = x - side * (LIMB / 2 + 0.06), x + side * (LIMB / 2 + 0.06)       # inner and outer ends
    ys = np.linspace(-h, h, n)
    for y in ys:
        c.segment((lo, y - 0.04), (hi, y + 0.04), color="ink", width=style.CURVE)
    return (hi, ys[-1] + 0.04), (hi, ys[0] + 0.04)


@figure("e1-10-transformer", size=(WIDE, 2.5), alt=ALT)
def transformer(c):
    core = tint("muted", 0.75)
    c.path([(-XO, -YO), (XO, -YO), (XO, YO), (-XO, YO)], color="ink", width=style.VECTOR, closed=True, fill=core)
    c.path([(-XI, -YI), (XI, -YI), (XI, YI), (-XI, YI)], color="ink", width=style.VECTOR, closed=True, fill="white")
    for k in (1, 2, 4, 5):     # the edges of the sheets, seen on the bottom limb (the middle left for the flux)
        y = -YO + LIMB * k / 6
        c.segment((-XI + 0.1, y), (XI - 0.1, y), color="muted", width=style.CONSTR)

    # the flux round the middle of the core, clockwise
    c.path([(-XC, -YC), (-XC, YC), (XC, YC), (XC, -YC)], color="accent", width=style.VECTOR, dash="dashed",
           closed=True)
    for p, q in (((-0.1, YC), (0.1, YC)), ((0.1, -YC), (-0.1, -YC))):
        c.path([p, q], color="accent", width=style.VECTOR, arrow="->")
    c.label((0, YC - LIMB / 2), r"\Phi_B", pos="below", color="accent")

    # the primary and its supply
    top, bot = winding(c, -XC, NP, HP)
    ph.wire(c, [top, (-XS, top[1]), (-XS, 0.3)])
    ph.wire(c, [bot, (-XS, bot[1]), (-XS, -0.3)])
    ac_source(c, (-XS, 0.3), (-XS, -0.3))
    c.label((-XS + 0.22, 0), r"V_\text{p}", pos="right")
    c.label((-XI, 0), r"N_\text{p}", pos="right", gap=8)
    c.text((-XC, -YO), "primary", pos="below", size="small")

    # the secondary and its load
    top, bot = winding(c, XC, NS, HS)
    ph.wire(c, [top, (XS, top[1])])
    ph.wire(c, [bot, (XS, bot[1])])
    ph.resistor(c, (XS, top[1]), (XS, bot[1]), size=0.6)
    c.label((XS - 0.15, 0.04), r"V_\text{s}", pos="left")
    c.text((XS + 0.15, 0.04), "load", pos="right", size="small")
    c.label((XI, 0), r"N_\text{s}", pos="left", gap=8)
    c.text((XC, -YO), "secondary", pos="below", size="small")

    c.text((0, YO), "iron core", pos="above", size="small")
