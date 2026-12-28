"""M3, Chapter 6, fig:sml-pendulums. The unequal pendulums of ex:sml-pendulums (l = 0.50 m, m1 = 0.20 kg, m2 = 0.30 kg,
k = 2.0 N/m). (a) The two modes, drawn at one instant: both bobs out by the same amount at omega_1 = sqrt(g/l) = 4.43
rad/s; the bobs against each other, the heavy one 0.667 times as far, at omega_2 = 6.02 rad/s. Bob radii go as the
cube root of the masses. (b) The two angular frequencies against k from 0 to 4 N/m: omega_1 stays at 4.43 rad/s and
omega_2^2 = g/l + k/mu rises from it; the dots mark k = 2.0 N/m."""

import math

import numpy as np

import _m3_06 as k
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LR, GAP, AMP = 1.6, 1.2, 0.25
R1 = 0.12
R2 = R1 * (k.M2 / k.M1) ** (1 / 3)
ALT = ("Two panels. (a) Two pairs of pendulums hanging from a ceiling, each pair joined by a spring between the bobs; "
       "the right bob of each pair is the larger. In the left pair both bobs are pushed the same distance to the "
       "right, marked 4.43 radians per second. In the right pair the small bob is pushed right and the large bob "
       "left, two thirds as far, marked 6.02 radians per second. (b) A graph of angular frequency against the "
       "spring constant from 0 to 4 newtons per metre. A flat line at 4.43 is omega 1. A curve omega 2 starts at "
       "the same value at zero and rises, reaching 6.02 at 2 newtons per metre, where both curves carry a dot.")


def pair(c, x0, s1, s2, rate):
    ph.ceiling(c, x0 - GAP / 2 - 0.3, x0 + GAP / 2 + 0.3, 0.0)
    bobs = []
    for px, s, r in ((x0 - GAP / 2, s1, R1), (x0 + GAP / 2, s2, R2)):
        c.segment((px, 0.0), (px, -LR - 0.25), color="muted", width=style.CTRL, dash="dashed")
        p = np.array([px + s, -math.sqrt(LR * LR - s * s)])
        c.segment((px, 0.0), tuple(p), color="ink", width=ph.PART)
        bobs.append((p, r))
    (p1, r1), (p2, r2) = bobs
    ph.spring(c, tuple(p1 + (r1, 0)), tuple(p2 - (r2, 0)), coils=5, width=0.12, lead=0.05)
    for (p, r), name in zip(bobs, ("m_1", "m_2")):
        ph.ball(c, tuple(p), r=r, fill="muted", k=0.7)
        c.label(tuple(p - (0, r)), name, pos="below", gap=2)
    c.label((x0, -LR - 0.6), rate, pos="below", gap=2)


@figure("m3-06-pendulums", size=(FULL, 2.5), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def pendulums(a, b):
    pair(a, -1.45, AMP, AMP, rf"{k.W1:.2f}\,\mathrm{{rad/s}}")
    pair(a, 1.45, AMP, -AMP * k.M1 / k.M2, rf"{k.W2:.2f}\,\mathrm{{rad/s}}")
    a.view(-2.4, 2.4, -2.5, 0.2)
    a.caption = "the two modes"
    f = ph.Frame(b, (0, 4.2), (0, 8.5), box=(0, 0, 2.8, 2.2))
    f.axes("k", r"\omega", "N/m", "rad/s", xticks=[0, 1, 2, 3, 4], yticks=[0, 2, 4, 6, 8])
    f.curve(lambda x: k.W1 + 0 * x, 0, 4, color="series1", width=style.CURVE)
    f.curve(lambda x: np.sqrt(k.G / k.L + x / k.MU), 0, 4, color="series2", width=style.CURVE)
    b.segment(f(k.KS, 0), f(k.KS, k.W2), color="muted", width=style.CTRL, dash="dashed")
    f.point(k.KS, k.W1, color="series1", r=2.2)
    f.point(k.KS, k.W2, color="series2", r=2.2)
    b.label(f(4, k.W1), r"\omega_1", pos="below left", color="series1", gap=3)
    b.label(f(4, math.sqrt(k.G / k.L + 4 / k.MU)), r"\omega_2", pos="below right", color="series2", gap=3)
    b.caption = "against the spring"
