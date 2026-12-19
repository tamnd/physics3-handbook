"""E1, Chapter 8, fig:bsv-toroid. (a) A toroid of 16 turns seen from above: the ring between the radii a and b = 1.6a,
each turn drawn as a radial stroke across its top with its current up out of the page at the inner edge (a dot) and
down into the page at the outer edge (a cross). Three Amperian circles: in the hole (no current through it), inside
the ring (all N inner wires, out of the page, so B goes counterclockwise) and outside (N wires up and N down). The
net current through each is counted (assert). (b) B against r in units of mu0 N I/(2 pi a): 0, then a/r from a to b,
then 0."""

import math

import numpy as np
from _e1_02 import Frame
from _e1_08 import wire_in, wire_out

from phb.figlib import FULL, figure, style

N, A, B = 16, 1.0, 1.6
ANG = [2 * math.pi * (k + 0.5) / N for k in range(N)]


def net(r):
    return N * (r > A) - N * (r > B)


assert (net(0.6), net(1.3), net(2.0)) == (0, N, 0)
R = np.linspace(0.0, 2.4, 481)
BR = np.where((R > A) & (R < B), A / np.maximum(R, 1e-9), 0.0)

ALT = ("(a) A ring seen from above, wound with 16 turns drawn as short radial strokes. On the inner edge of the ring "
       "each turn has a dot, for a current out of the page; on the outer edge a cross, for a current into the page. "
       "A dashed circle lies in the hole, a second circle with an arrow counterclockwise lies inside the ring, and a "
       "third dashed circle lies outside. (b) A graph of the field against r: zero up to a, a jump and a fall as one "
       "over r from a to b, and zero beyond b.")


@figure("e1-08-toroid", size=(FULL, 2.3), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def toroid(a, b):
    t = np.linspace(0, 2 * math.pi, 145)
    ring = np.concatenate([np.stack([B * np.cos(t), B * np.sin(t)], 1), np.stack([A * np.cos(t), A * np.sin(t)], 1)[::-1]])
    a.region(ring, "muted", k=0.88)
    a.circle((0, 0), A, color="ink", width=style.VECTOR)
    a.circle((0, 0), B, color="ink", width=style.VECTOR)
    for g in ANG:
        u = np.array([math.cos(g), math.sin(g)])
        a.segment(A * u, B * u, color="ink", width=style.VECTOR)
        wire_out(a, A * u, r=0.075)
        wire_in(a, B * u, r=0.075)
    a.circle((0, 0), 0.6, color="muted", width=style.CTRL, dash="dashed")
    a.circle((0, 0), 2.0, color="muted", width=style.CTRL, dash="dashed")
    a.circle((0, 0), 1.3, color="accent", width=style.CURVE)
    for g in (0.25 * math.pi, 1.25 * math.pi):
        p = 1.3 * np.array([math.cos(g), math.sin(g)])
        d = np.array([-math.sin(g), math.cos(g)])
        a.arrow(p - 0.08 * d, p + 0.08 * d, color="accent", width=style.CURVE)
    a.label(1.3 * np.array([math.cos(0.25 * math.pi), math.sin(0.25 * math.pi)]), r"\mathbf{B}", pos="above right",
            color="accent", gap=3)
    a.segment((0, 0), (1.3 * math.cos(3.4), 1.3 * math.sin(3.4)), color="accent", width=style.CTRL)
    a.label((0.65 * math.cos(3.4), 0.65 * math.sin(3.4)), "r", pos="above", color="accent", gap=2)
    a.text((0, 0.3), "hole", pos="center", size="small")
    a.caption = "a toroid seen from above"

    f = Frame(b, (0, 2.4), (0, 1.15), (0, 0, 3.4, 2.0))
    f.axes(r"r", r"B\,/\,(\mu_0 N I/2\pi a)", xticks=(1.0, 1.6), yticks=(0, 0.5, 1), xticklabels=("a", "b"))
    f.curve(R[R <= A], BR[R <= A], color="accent")
    m = (R > A) & (R < B)
    f.curve(R[m], BR[m], color="accent")
    f.curve(R[R >= B], BR[R >= B], color="accent")
    f.vline(A, color="muted", width=style.CTRL, dash="dashed")
    f.vline(B, color="muted", width=style.CTRL, dash="dashed")
    b.label(f(1.3, 1 / 1.3), r"\frac{\mu_0 N I}{2\pi r}", pos="above right", color="accent", gap=4)
    b.caption = "the field against r"
