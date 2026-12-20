"""E1, Chapter 9, fig:mmt-circuit. (a) An iron ring with a coil of N turns and a thin gap of width g; the dashed
circle of mean length l runs round the ring and across the gap. The drawing is not to scale: the gap is drawn
wider than it is. (b) B in the gap against g from B = mu_0 N I/(l/mu_r + g), for the ring of ex:mmt-gap:
l = 0.30 m, mu_r = 2000, N I = 200 A (assert: 1.68 T with no gap, 0.117 T at 2.0 mm, and half of the value with no
gap at g = l/mu_r = 0.15 mm). Like the example, the curve keeps mu_r fixed; a real ring saturates near g = 0."""

import math

import numpy as np
from _e1_03 import Frame

from phb.figlib import FULL, figure, style, tint

MU0 = 1.25663706127e-6
L, MUR, NI = 0.30, 2000.0, 200.0


def b_gap(g):
    return MU0 * NI / (L / MUR + g)


assert abs(b_gap(0.0) - 1.68) < 0.005
assert abs(b_gap(2.0e-3) - 0.117) < 0.001
assert abs(b_gap(L / MUR) - b_gap(0.0) / 2) < 1e-12

ALT = ("(a) A thick iron ring with a narrow gap at the right, and a coil of wire wound round the left side of the "
       "ring, carrying a current I. A dashed circle runs round the middle of the ring and across the gap. (b) The "
       "field in the gap against the gap width, from 0 to 2 millimetres: it falls from 1.68 tesla at no gap to "
       "half of that at 0.15 millimetre and to 0.12 tesla at 2 millimetres.")

R0, R1 = 0.75, 1.15       # inner and outer radius of the ring (drawing units)
GAP = 10.0                # half of the angle of the gap (degrees), drawn wider than it is


def ring(c):
    a0, a1 = math.radians(GAP), math.radians(360 - GAP)
    t = np.linspace(a0, a1, 160)
    outer = [(R1 * math.cos(x), R1 * math.sin(x)) for x in t]
    inner = [(R0 * math.cos(x), R0 * math.sin(x)) for x in t[::-1]]
    c.polygon(outer + inner, fill=tint("muted", 0.8), color="ink", width=style.CTRL)


@figure("e1-09-circuit", size=(FULL, 2.4), panels=2, alt=ALT)
def circuit(a, b):
    c = a
    c.view(-1.9, 1.75, -1.45, 1.45)
    ring(c)
    # the coil on the left side of the ring
    for th in np.linspace(150, 210, 9):
        x = math.radians(th)
        p = ((R0 - 0.07) * math.cos(x), (R0 - 0.07) * math.sin(x))
        q = ((R1 + 0.07) * math.cos(x), (R1 + 0.07) * math.sin(x))
        c.segment(p, q, color="ink", width=style.VECTOR)
    x = math.radians(210)
    q = ((R1 + 0.07) * math.cos(x), (R1 + 0.07) * math.sin(x))
    c.arrow(q, (q[0] - 0.35, q[1] - 0.2), color="ink", width=style.CTRL)
    c.label((q[0] - 0.35, q[1] - 0.2), "I", pos="below left")
    c.label(((R1 + 0.1) * math.cos(math.radians(180)), 0), "N", pos="left", gap=6)
    # the mean path
    rm = 0.5 * (R0 + R1)
    t = np.linspace(0, 2 * math.pi, 200)
    c.path([(rm * math.cos(x), rm * math.sin(x)) for x in t], color="accent", width=style.CTRL, dash="dashed")
    c.label((rm * math.cos(math.radians(60)), rm * math.sin(math.radians(60))), r"\ell", pos="above right",
            color="accent", gap=8)
    # the gap
    y = R1 + 0.18
    gx = R1 * math.cos(math.radians(GAP))
    gy = R1 * math.sin(math.radians(GAP))
    c.segment((gx, gy), (gx + 0.35, gy), color="muted", width=style.GRID)
    c.segment((gx, -gy), (gx + 0.35, -gy), color="muted", width=style.GRID)
    c.label((gx + 0.35, 0), "g", pos="right")
    c.caption = "the ring"
    _ = y

    f = Frame(b, (0, 2.0), (0, 2.0), (0, 0, 2.5, 1.6))
    f.axes(r"g\ (\mathrm{mm})", r"B\ (\mathrm{T})", xticks=(0, 0.5, 1.0, 1.5, 2.0), yticks=(0, 0.5, 1.0, 1.5, 2.0),
           nd=1)
    g = np.linspace(0, 2.0e-3, 300)
    f.curve(g * 1e3, b_gap(g), color="accent")
    f.mark(0.15, b_gap(L / MUR))
    b.text(f(0.15, b_gap(L / MUR)), "half", pos="right")
    f.mark(2.0, b_gap(2.0e-3))
    b.label(f(2.0, b_gap(2.0e-3)), r"0.117\,\mathrm{T}", pos="above left")
    b.caption = "the field in the gap"
