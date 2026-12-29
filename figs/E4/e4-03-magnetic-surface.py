"""E4, Chapter 3, fig:fim-magnetic-surface. The conditions on B and H at the surface of iron, and a line of B that
leaves it.

The surface is y = 0, iron with mu_r = 1000 below (the darker tint) and air above. Units of the drawing.
(a) Not to scale. A flat pillbox across the surface (a short cylinder of radius 0.6 and height 0.5, in a slight
perspective): B_perp enters through its lower face and leaves through its upper face, two accent arrows of the same
length, since the flux of B through the closed box is zero. A thin loop across the surface (0.7 by 0.2, run
counterclockwise): with no free current through it, the line integral of H round it is zero, so the parts H_par just
below and just above the surface are two accent arrows of the same length.
(b) ex:fim-iron-surface. B = 1.0 T in the iron at 85 deg to the normal. The normal part B cos 85 = 0.0872 T is the
same on both sides; H_par = B sin 85/(mu0 mu_r) = 793 A/m is the same on both sides, so in the air B_par = mu0 H_par
= 9.96e-4 T. The field in the air is sqrt(0.0872^2 + 0.000996^2) = 0.0872 T at arctan(tan 85/1000) = 0.65 deg from
the normal (eq:fim-magnetic-refraction); asserted, with the check tan(0.65 deg)/tan(85 deg) = 1/1000. The line is
drawn at these angles: in the iron it rises 0.0875 for each unit along the surface and reaches it at x = 0.9, and in
the air it goes up almost along the dashed normal. The angle 85 deg is marked against the normal below the surface;
0.65 deg is too small to draw and is a label beside the line.
"""

import math

import numpy as np

from _e4_03c import MU0, head
from phb.figlib import FULL, figure, style, tint

MUR, B_IRON, THETA = 1000.0, 1.0, 85.0
T1 = math.radians(THETA)
T2 = math.atan(math.tan(T1) / MUR)
B_N = B_IRON * math.cos(T1)
H_PAR = B_IRON * math.sin(T1) / (MU0 * MUR)
B_AIR = math.hypot(B_N, MU0 * H_PAR)
assert abs(B_N - 0.0872) < 5e-5 and round(H_PAR) == 793 and abs(MU0 * H_PAR - 9.96e-4) < 0.005e-4
assert abs(math.atan2(MU0 * H_PAR, B_N) - T2) < 1e-12
assert f"{math.degrees(T2):.2f}" == "0.65" and f"{B_AIR:.3f}" == "0.087" and abs(B_AIR - 0.0872) < 5e-5
assert abs(math.tan(T2) / math.tan(T1) - 1 / MUR) < 1e-15
X0, X1, Y0, Y1 = -2.1, 2.1, -1.3, 1.3
R, RY, HB = 0.6, 0.17, 0.25


def materials(c):
    c.polygon([(X0, Y0), (X1, Y0), (X1, 0), (X0, 0)], fill=tint("muted", 0.72), color=None, layer=0)
    c.polygon([(X0, 0), (X1, 0), (X1, Y1), (X0, Y1)], fill=tint("muted", 0.95), color=None, layer=0)
    c.segment((X0, 0), (X1, 0), color="ink", width=style.CURVE)
    c.text((X0 + 0.08, Y1 - 0.18), "air", pos="right")
    c.text((X0 + 0.08, Y0 + 0.18), f"iron, $\\mu_\\mathrm{{r}} = {MUR:.0f}$", pos="right")


def ell(cx, cy, a0, a1, n=60):
    t = np.radians(np.linspace(a0, a1, n))
    return np.stack([cx + R * np.cos(t), cy + RY * np.sin(t)], axis=1)


ALT = ("Two drawings of a horizontal surface between darker iron below, marked mu r = 1000, and lighter air above. "
       "(a) On the left a flat cylinder, a pillbox, straddles the surface; an accent arrow B perpendicular points up "
       "into its lower face from below, and another of the same length points up out of its upper face; below, the "
       "equation: the flux of B through the closed surface is zero. On the right a thin rectangular loop straddles "
       "the surface, with arrows round it counterclockwise; an accent arrow H parallel points to the right just "
       "below the surface, and another of the same length just above it; below, the equation: the integral of H "
       "round the loop is zero. (b) A single line of B runs in the iron from the left, almost along the surface, "
       "rising slowly at 85 degrees to a dashed vertical normal, and is marked 1.0 T. Where it reaches the surface "
       "it turns sharply and goes straight up into the air, almost along the normal, at 0.65 degrees to it, and is "
       "marked 0.087 T.")


@figure("e4-03-magnetic-surface", size=(FULL, 2.2), panels=2, alt=ALT)
def magnetic_surface(a, b):
    for c in (a, b):
        c.view(X0, X1, Y0 - 0.45, Y1)
        materials(c)
    # (a) the pillbox on the left
    xp = -1.0
    a.path(ell(xp, -HB, 180, 360), color="ink", width=style.VECTOR)
    a.path(ell(xp, -HB, 0, 180), color="ink", width=style.CTRL, dash="dashed")
    a.path(ell(xp, HB, 0, 360), color="ink", width=style.VECTOR, closed=True)
    for s in (-1, 1):
        a.segment((xp + s * R, -HB), (xp + s * R, HB), color="ink", width=style.VECTOR)
    xb, lb = xp + 0.25, 0.5
    a.arrow((xb, -HB - RY - lb), (xb, -HB - RY * 0.5), color="accent", width=style.CURVE)
    a.arrow((xb, HB - RY * 0.5), (xb, HB - RY * 0.5 + lb + RY * 0.5), color="accent", width=style.CURVE)
    for y in (-HB - RY - lb * 0.5, HB + lb * 0.6):
        a.label((xb, y), "B_\\perp", pos="right", color="accent", gap=3)
    a.label((xp, Y0), "\\oint\\mathbf{B}\\cdot\\mathrm{d}\\mathbf{a} = 0", pos="below", gap=3)
    # the thin loop on the right
    xl, w, h = 1.05, 0.7, 0.1
    a.path([(xl - w, -h), (xl + w, -h), (xl + w, h), (xl - w, h)], color="ink", width=style.VECTOR, closed=True)
    a.arrow((xl - 0.2, -h), (xl + 0.25, -h), color="ink", width=style.VECTOR)
    a.arrow((xl + 0.2, h), (xl - 0.25, h), color="ink", width=style.VECTOR)
    lh = 0.8
    for y in (-0.42, 0.42):
        a.arrow((xl - lh / 2, y), (xl + lh / 2, y), color="accent", width=style.CURVE)
        a.label((xl + lh / 2, y), "H_\\parallel", pos="right", color="accent", gap=3)
    a.label((xl, Y0), "\\oint\\mathbf{H}\\cdot\\mathrm{d}\\boldsymbol{\\ell} = 0", pos="below", gap=3)
    a.caption = "a pillbox and a thin loop"

    # (b) a line of B that leaves the iron
    xc = 0.9
    d1 = np.array([math.sin(T1), math.cos(T1)])
    d2 = np.array([math.sin(T2), math.cos(T2)])
    p0 = np.array([xc, 0.0]) - d1 * (xc - X0) / d1[0]
    p1 = np.array([xc, 0.0]) + d2 * Y1 / d2[1]
    b.segment((xc, -1.0), (xc, 0.95), color="muted", width=style.CTRL, dash="dashed")
    b.path([p0, (xc, 0.0), p1], color="ink", width=style.CURVE)
    head(b, np.array([xc, 0.0]) - d1 * 1.6, d1, size=0.05)
    head(b, np.array([xc, 0.0]) + d2 * 0.75, d2, size=0.05)
    b.angle((xc, 0.0), p0, (xc, -1.0), r=24)
    b.label((xc - 0.42, -0.36), f"{THETA:.0f}°", pos="center", math=False, halo=True)
    b.label((xc + 0.03, 0.42), f"{math.degrees(T2):.2f}°", pos="right", math=False, gap=3)
    b.label((xc + 0.03, 0.9), f"{B_AIR:.3f}\\ \\mathrm{{T}}", pos="right", gap=3)
    b.label(np.array([xc, 0.0]) - d1 * 2.3, f"{B_IRON:.1f}\\ \\mathrm{{T}}", pos="below", gap=3)
    b.label((xc - 0.05, 0.95), "\\mathbf{B}", pos="left", gap=3)
    b.caption = "a line of $\\mathbf{B}$"
