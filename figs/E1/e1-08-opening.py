"""E1, Chapter 8, fig:bsv-opening. (a) Iron filings round a long straight wire: 700 short strokes at random places on
a card (fixed seed), each along the field of the wire, which is tangent to the circle round the wire. A filing turns
only where the field beats the friction of the card, so the chance to keep a filing falls with r (as B, 1/r); the
others lie at random angles. (b) The field lines of a short coil of four turns of radius R, 0.3R apart, cut along its
axis. The lines are computed from the Biot-Savart law (loop_field: the exact field of each loop, with the elliptic
integrals) and start at radii that cut the flux through the middle plane into equal parts, so that their density
shows the strength of the field. The coil field at the centre agrees with the sum of the four loop formulas on the
axis (assert)."""

import math

import numpy as np
from _e1_08 import coil, flux_starts, line_rz, loop_axis, side_view, wire_in, wire_out

from phb.figlib import FULL, figure, style

ZS = np.array([-0.45, -0.15, 0.15, 0.45])
FIELD = coil(ZS)
assert abs(FIELD(0.0, 0.0)[1] - float(loop_axis(ZS).sum())) < 1e-9
BOX = (0.0, 2.6, -3.0, 3.0)
STARTS = flux_starts(lambda r, z: np.array([FIELD(float(x), 0.0)[1] for x in r]), 0.92, 7, steps=400)
LINES = [line_rz(FIELD, (s, 0.0), BOX, h=0.025, nmax=5000, wires=[(1.0, z) for z in ZS], stop_wire=0.05)
         for s in STARTS]

rng = np.random.default_rng(8)
FIL = []
while len(FIL) < 700:
    p = rng.uniform(-1.9, 1.9, 2)
    r = math.hypot(*p)
    if r < 0.2:
        continue
    lined = rng.random() < min(1.0, 0.8 / r)
    a = math.atan2(p[1], p[0]) + math.pi / 2 if lined else rng.uniform(0, math.pi)
    FIL.append((p, a))

ALT = ("(a) A square card seen from above with a wire through its centre, the current coming out of the page. Many "
       "short iron filings lie on the card. Near the wire they line up in circles round it; far from it more of them "
       "lie at random. (b) A short coil of four turns cut along its axis, drawn as four dots in circles above the "
       "axis and four crosses in circles below it. Field lines pass through the coil close together and nearly "
       "straight, then spread out and loop round outside to come back to the other end. Each line is closed.")


@figure("e1-08-opening", size=(FULL, 2.45), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def opening(a, b):
    a.path([(-2, -2), (2, -2), (2, 2), (-2, 2)], color="muted", width=style.CTRL, closed=True, fill="white")
    for p, ang in FIL:
        d = 0.055 * np.array([math.cos(ang), math.sin(ang)])
        a.segment(p - d, p + d, color="ink", width=0.7)
    wire_out(a, (0.0, 0.0), r=0.14, label="I", pos="above right")
    a.caption = "iron filings round a wire"

    b.view(-2.9, 2.9, -2.3, 2.3)
    b.segment((-2.9, 0), (2.9, 0), color="muted", width=style.CONSTR, dash="dashed")
    for pts in LINES:
        for flip in (False, True):
            q = side_view(pts, flip)
            b.path(q, color="accent", width=0.7)
            k = int(np.argmin(np.abs(q[:, 0] - 0.0) + 10 * (np.abs(q[:, 1]) > 1.0)))
            if 0 < k < len(q) - 1:
                d = q[k + 1] - q[k - 1]
                d = d / np.linalg.norm(d)
                b.arrow(q[k] - 0.07 * d, q[k] + 0.07 * d, color="accent", width=0.7)
    for z in ZS:
        wire_out(b, (z, 1.0), r=0.09)
        wire_in(b, (z, -1.0), r=0.09)
    b.label((0.45, 1.0), "I", pos="above right", gap=5)
    b.label((2.2, 0.0), r"\mathbf{B}", pos="above", color="accent", gap=3)
    b.caption = "a coil of four turns"
