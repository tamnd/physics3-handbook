"""E1, Chapter 8, fig:bsv-symmetry-fails. (a) A circular loop of radius R cut through its axis, with its field lines
(loop_field, traced with RK4) and a circle C of radius 0.6R round the upper wire. The circulation of B round C,
summed over 2000 steps, is mu0 I (2 in the units mu0 I/(2R) of loop_field; assert), but |B| on C changes by more than
a factor of 2 (assert): the arrows at 8 points of C have lengths proportional to |B|. (b) A short straight piece of
wire with a circle C round it, a flat surface S1 that the wire crosses and a bag-like surface S2 on the same edge that
hangs below the end of the wire and that no current crosses."""

import math

import numpy as np
from _e1_08 import coil, flux_starts, line_rz, side_view, wire_in, wire_out

from phb.figlib import FULL, figure, style

FIELD = coil([0.0])
CEN, RC = np.array([0.0, 1.0]), 0.6
PH = np.linspace(0, 2 * math.pi, 2001)
CP = CEN + RC * np.stack([np.cos(PH), np.sin(PH)], 1)


def bxy(p):
    br, bz = FIELD(abs(p[1]), p[0])
    return np.array([bz, br if p[1] >= 0 else -br])


mid = 0.5 * (CP[1:] + CP[:-1])
CIRC = float(sum(bxy(m) @ d for m, d in zip(mid, np.diff(CP, axis=0))))
assert abs(CIRC - 2.0) < 2e-3, CIRC
SAMP = [CEN + RC * np.array([math.cos(g), math.sin(g)]) for g in np.radians(np.arange(0, 360, 45))]
MAGS = [float(np.linalg.norm(bxy(p))) for p in SAMP]
assert max(MAGS) / min(MAGS) > 2.0, MAGS
BOX = (0.0, 2.6, -2.6, 2.6)
STARTS = flux_starts(lambda r, z: np.array([FIELD(float(x), 0.0)[1] for x in r]), 0.85, 5, steps=200)
LINES = [line_rz(FIELD, (s, 0.0), BOX, h=0.03, nmax=4000, wires=[(1.0, 0.0)], stop_wire=0.05) for s in STARTS]

ALT = ("(a) A loop of current cut through its axis: a dot above the axis and a cross below it, with closed field "
       "lines round each. A circle C round the upper wire carries eight arrows for the field at points on it; the "
       "arrows near the axis side are long and those on the outer side are short. (b) A short straight piece of wire "
       "with an arrow for the current upward. A horizontal circle C goes round its middle. A flat disc on C is "
       "crossed by the wire; a bag-shaped surface on the same circle hangs below the lower end of the wire and is "
       "not crossed by it.")


@figure("e1-08-symmetry-fails", size=(FULL, 2.4), panels=2, ratios=(1.25, 1.0), share=False, alt=ALT)
def symfail(a, b):
    a.view(-2.4, 2.4, -2.1, 2.1)
    a.segment((-2.4, 0), (2.4, 0), color="muted", width=style.CONSTR, dash="dashed")
    for pts in LINES:
        for flip in (False, True):
            a.path(side_view(pts, flip), color="accent", width=0.5, opacity=0.6)
    a.circle(CEN, RC, color="ink", width=style.CTRL, dash="dashed")
    s = 0.45 / max(MAGS)
    for p, m in zip(SAMP, MAGS):
        v = bxy(p)
        a.arrow(p, p + s * m * v / np.linalg.norm(v), color="accent", width=style.VECTOR)
    wire_out(a, (0.0, 1.0), r=0.1)
    wire_in(a, (0.0, -1.0), r=0.1)
    a.label(CEN + RC * np.array([math.cos(2.4), math.sin(2.4)]), "C", pos="above left", gap=3)
    a.label((0.0, 1.0), "I", pos="above right", gap=5)
    a.caption = "a loop: B changes along C"

    b.view(-1.5, 1.5, -1.8, 1.25)
    t = np.linspace(0, 2 * math.pi, 145)
    ell = np.stack([0.95 * np.cos(t), 0.28 * np.sin(t)], 1)
    b.region(ell, "accent")
    bag = np.stack([0.95 * np.cos(np.linspace(math.pi, 2 * math.pi, 73)),
                    -1.55 * np.sin(np.linspace(0, math.pi, 73)) * 1.0], 1)
    b.path(bag, color="muted", width=style.CTRL, dash="dashed")
    b.segment((0, -0.8), (0, 0.9), color="ink", width=1.4)
    b.arrow((0, 0.35), (0, 0.6), color="ink", width=1.4)
    b.path(ell, color="ink", width=style.CURVE, closed=True)
    b.arrow(ell[30], ell[34], color="ink", width=style.CURVE)
    b.label((0, 0.6), "I", pos="right", gap=3)
    b.label(ell[20], "C", pos="above right", gap=2)
    b.label((-0.55, 0.0), r"S_1", pos="center", color="accent")
    b.label(bag[20], r"S_2", pos="below left", color="muted", gap=2)
    b.caption = "a piece of wire: two surfaces"
