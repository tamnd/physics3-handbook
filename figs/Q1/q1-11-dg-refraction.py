"""Q1, Chapter 11, fig:dbw-dg-refraction. The 54 V beam of Davisson and Germer inside and outside the nickel, a
schematic with the true angles. The beam comes in along the normal and is reflected by planes tilted 22 degrees to
the face, 0.0805 nm apart; the reflected wave inside makes 2 x 22 = 44 degrees with the normal, and Bragg's law at
the glancing angle 68 degrees gives the wavelength inside, lambda_in = 2 (0.0805 nm) sin 68 deg = 0.149 nm. At the
face the component of the wave vector along the surface is kept, so sin(theta_out) = (lambda_out/lambda_in) sin 44
deg with lambda_out = h/sqrt(2 m e 54 V) = 0.167 nm: theta_out = 51 degrees. The crests are drawn 1.6 units per nm
apart along each ray. The program checks the two wavelengths and the angles.
"""

import math

from _q1_01 import E, H, M_E

from phb.figlib import FULL, figure, style

ALT = ("A horizontal line marks the face of the crystal, with vacuum above and nickel below. Below the line, a set "
       "of parallel lines tilted 22 degrees marks atomic planes. A vertical arrow comes down into the crystal and "
       "turns at the planes into a ray at 44 degrees from the normal. At the face this ray bends away from the "
       "dashed normal and leaves at 51 degrees from it. Short crests cross the ray inside, labelled lambda in, and "
       "the ray outside, labelled lambda out; they are closer together inside.")

TILT = 22.0
DP = 0.0805
LAM_IN = 2 * DP * math.sin(math.radians(90 - TILT))
LAM_OUT = H / math.sqrt(2 * M_E * E * 54) * 1e9
TH_IN = 2 * TILT
TH_OUT = math.degrees(math.asin(LAM_OUT / LAM_IN * math.sin(math.radians(TH_IN))))
assert round(LAM_IN, 3) == 0.149 and round(LAM_OUT, 3) == 0.167
assert round(TH_OUT) == 51 and round(LAM_OUT / LAM_IN, 2) == 1.12
KS = 1.6
DEPTH = 1.2


def crests(c, p, u, length, step, start):
    n = (-u[1], u[0])
    s = start
    while s < length - 0.05:
        q = (p[0] + s * u[0], p[1] + s * u[1])
        c.segment((q[0] - 0.09 * n[0], q[1] - 0.09 * n[1]), (q[0] + 0.09 * n[0], q[1] + 0.09 * n[1]), color="ink",
                  width=style.CTRL)
        s += step


@figure("q1-11-dg-refraction", size=(FULL, 2.6), alt=ALT)
def dg_refraction(c):
    c.segment((-1.6, 0), (3.4, 0), color="ink", width=style.VECTOR)
    c.text((-1.6, 0.15), "vacuum", pos="above right", size="footnotesize", gap=2)
    c.text((-1.6, -0.15), "nickel", pos="below right", size="footnotesize", gap=2)
    t = math.tan(math.radians(TILT))
    p = (0.0, -DEPTH)
    for k in range(-3, 4):
        y0 = p[1] + k * 0.38 / math.cos(math.radians(TILT))
        xa, xb = max(-0.6, (y0 + 0.08) / t), min(3.0, (y0 + 2.2) / t)
        if xb > xa + 0.2:
            c.segment((xa, y0 - t * xa), (xb, y0 - t * xb), color="muted", width=style.CONSTR)
    c.text((2.4, -1.8), "planes", pos="right", size="footnotesize", gap=3, halo=True)
    c.arrow((0, 1.4), (0, p[1] + 0.02), color="accent", width=style.VECTOR)
    ui = (math.sin(math.radians(TH_IN)), math.cos(math.radians(TH_IN)))
    li = DEPTH / ui[1]
    q = (p[0] + li * ui[0], 0.0)
    c.segment(p, q, color="accent", width=style.VECTOR)
    uo = (math.sin(math.radians(TH_OUT)), math.cos(math.radians(TH_OUT)))
    c.arrow(q, (q[0] + 1.9 * uo[0], 1.9 * uo[1]), color="accent", width=style.VECTOR)
    c.segment((q[0], -1.0), (q[0], 1.4), color="muted", width=style.CTRL, dash="dashed")
    crests(c, p, ui, li, KS * LAM_IN, 0.3)
    crests(c, q, uo, 1.9, KS * LAM_OUT, 0.3)
    c.angle(q, p, (q[0], -1), label=rf"{TH_IN:.0f}^\circ", r=24)
    c.angle(q, (q[0] + uo[0], uo[1]), (q[0], 1), label=rf"{TH_OUT:.0f}^\circ", r=24)
    mid = (p[0] + 0.5 * li * ui[0], p[1] + 0.5 * li * ui[1])
    c.label(mid, r"\lambda_\mathrm{in}", pos="below right", size="footnotesize", gap=6)
    c.label((q[0] + 1.2 * uo[0], 1.2 * uo[1]), r"\lambda_\mathrm{out}", pos="below right", size="footnotesize", gap=4)
