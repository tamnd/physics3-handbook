"""M3, Chapter 2, fig:lag-multiplier. The push of the wire on a bead let go at the top of a hoop, from the multiplier
of f = r - R in @sec:lag-multipliers: F_N/(m g) = 2 + 3 cos theta toward the centre, with theta from the bottom.
(a) The push at every 30 degrees, drawn to scale (0.11 R for each m g), toward the centre where it is positive and
outward where it is negative; it changes sign at cos theta = -2/3, 131.8 degrees. (b) The push against the angle:
the fixed hoop (solid), the result of Newton's laws in ex:cns-hoop-two-ways at every 15 degrees (dots), and a hoop
that turns at Omega_c (dashed), 2 + 3 cos theta + 2 sin^2 theta (@exr:lag-turning-push). The push is a normal force,
so it takes the colour of a normal force in M1 (ph.FORCES), and the figure draws nothing in the accent."""

import math

import numpy as np

import _m3_02 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

SCALE = 0.11                                   # units of R for each m g


def push(th, s=0.0):
    return 2 + 3 * math.cos(th) + 2 * s * s * math.sin(th) ** 2


ZERO = math.degrees(math.acos(-2 / 3))
assert abs(ZERO - 131.8) < 0.05 and abs(push(math.radians(ZERO))) < 1e-12
assert abs(max(push(math.radians(d / 10), 1.0) for d in range(1801)) - 5.125) < 1e-4
ALT = ("Two panels. (a) A circular hoop with arrows on its right half at every 30 degrees from the bottom. At the "
       "bottom the arrow points up toward the centre and is longest, five times the weight. The arrows shrink "
       "going up. A small mark at 131.8 degrees shows where the push is zero, and the two arrows above it point "
       "outward. (b) A graph of the push in units of m g, from minus 1 to 6, against theta from 0 to 180 degrees. "
       "The solid curve 2 plus 3 cos theta falls from 5 to minus 1 and crosses zero at 131.8 degrees, with dots on "
       "it. A dashed curve for the turning hoop starts at 5 too, rises to 5.1 near 41 degrees and stays above the "
       "solid curve, ending at minus 1.")


@figure("m3-02-multiplier", size=(0.9 * FULL, 2.5), panels=2, alt=ALT)
def multiplier(a, b):
    a.view(-1.25, 1.5, -1.35, 1.35)
    a.circle((0, 0), 1.0, color="ink", width=ph.PART)
    a.point((0, 0), r=1.2)
    for deg in range(0, 181, 30):
        th = math.radians(deg)
        p = np.array([math.sin(th), -math.cos(th)])
        n = push(th)
        a.circle(p, 0.045, color="ink", width=style.CTRL, fill=k.BODY)
        tip = p - SCALE * n * p                     # positive: toward the centre
        start = p - 0.05 * np.sign(n) * p
        if abs(n) > 0.3:
            ph.force(a, start, tip - start, kind="normal")
    z = math.radians(ZERO)
    pz = np.array([math.sin(z), -math.cos(z)])
    a.segment(0.9 * pz, 1.1 * pz, color="ink", width=style.CTRL)
    a.label(1.1 * pz, r"131.8^\circ", pos="right", gap=2)
    a.label((0, -1.0), r"5\,mg", pos="below", gap=6)
    a.caption = "the push at every $30^\\circ$"
    f = ph.Frame(b, (0, 180), (-1, 6), box=(0, 0, 3.2, 2.2))
    f.axes(r"\theta", r"F_\mathrm{N}/(mg)", xunit=r"^\circ", yunit="", xticks=[0, 45, 90, 135, 180],
           yticks=[-1, 0, 1, 2, 3, 4, 5, 6], xat=-1)
    b.segment(f(0, 0), f(180, 0), color="ink", width=style.CTRL)
    f.curve(lambda d: push(math.radians(d)), color=ph.FORCES["normal"], width=style.VECTOR)
    f.curve(lambda d: push(math.radians(d), 1.0), color=ph.FORCES["normal"], width=style.VECTOR, dash="dashed")
    for d in range(0, 181, 15):
        f.point(d, push(math.radians(d)), r=1.8)
    b.label(f(150, push(math.radians(150), 1.0)), r"\Omega = \Omega_\mathrm{c}", pos="above right", gap=3)
    b.text(f(100, push(math.radians(100))), "fixed hoop", pos="below left", gap=3)   # in the empty corner under the curve
    b.caption = "the push against the angle"
