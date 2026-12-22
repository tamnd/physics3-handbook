"""F3, Chapter 8, fig:ith-any-surface. A thin cone from a point charge meets a closed surface of odd shape in a patch.

The cut of the surface is the smooth curve r(phi) = 1 + 0.3 cos 2phi + 0.15 sin 3phi about the charge q at the origin
(ink). The cone is the thin wedge between phi = 35 and 45 degrees, shaded in a light accent, and the patch where it
meets the surface is drawn thick in the accent. At the middle of the patch, at r = 1.182, the outward normal n-hat and
the radial direction r-hat are ink arrows, with the angle alpha = 34.6 degrees between them, found from
cos alpha = r/sqrt(r^2 + r'^2) and asserted against the drawn curve. The distance r is marked on the wedge, the
patch dA, and the opening dOmega of the cone by a small arc at the charge. A column of notes on the right gives
dOmega = cos alpha dA/r^2, the flux through the patch = (q/4 pi eps0) dOmega, and the total q/eps0 (accent).
Asserts: in the cut, cos alpha ds/r summed along the patch is the opening 10 degrees of the wedge (to 1e-4), and
summed round the whole curve it is 2 pi (to 1e-6), whatever the shape.
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

PHI0, HALF = math.radians(40), math.radians(5)


def rad(f):
    return 1 + 0.3 * np.cos(2 * f) + 0.15 * np.sin(3 * f)


def drad(f):
    return -0.6 * np.sin(2 * f) + 0.45 * np.cos(3 * f)


def curve(f):
    r = rad(f)
    return np.stack([r * np.cos(f), r * np.sin(f)], axis=-1)


def normal(f):
    """The outward unit normal of the counterclockwise curve: the tangent turned clockwise."""
    t = drad(f) * np.array([math.cos(f), math.sin(f)]) + rad(f) * np.array([-math.sin(f), math.cos(f)])
    n = np.array([t[1], -t[0]])
    return n / np.linalg.norm(n)


def cone_sum(f0, f1, n=20000):
    """The sum of cos(alpha) ds / r along the curve from f0 to f1 (the planar solid angle), by midpoints."""
    f = np.linspace(f0, f1, n + 1)
    p = curve(f)
    m = 0.5 * (p[1:] + p[:-1])
    d = p[1:] - p[:-1]
    out = np.stack([d[:, 1], -d[:, 0]], axis=1)                 # outward normal times ds
    return float(np.sum(np.sum(out * m, axis=1) / np.sum(m * m, axis=1)))


R0 = float(rad(PHI0))
RHAT = np.array([math.cos(PHI0), math.sin(PHI0)])
NHAT = normal(PHI0)
ALPHA = math.degrees(math.acos(float(NHAT @ RHAT)))
assert abs(R0 - 1.182) < 5e-4
assert abs(ALPHA - math.degrees(math.atan2(abs(drad(PHI0)), R0))) < 1e-9
assert abs(ALPHA - 34.6) < 0.05
pts = curve(np.array([PHI0 - 1e-5, PHI0 + 1e-5]))               # the drawn curve has the same tilt
tan = pts[1] - pts[0]
assert abs(math.degrees(math.acos(abs(tan @ RHAT) / np.linalg.norm(tan))) - (90 - ALPHA)) < 1e-4
assert abs(cone_sum(PHI0 - HALF, PHI0 + HALF) - 2 * HALF) < 1e-4
assert abs(cone_sum(0, 2 * math.pi) - 2 * math.pi) < 1e-6
assert float(NHAT[0] * -RHAT[1] + NHAT[1] * RHAT[0]) > 0      # n-hat is turned counterclockwise from r-hat

ALT = ("A smooth closed curve of odd shape, the cut through a closed surface, about a point charge q. A thin accent "
       "wedge leaves the charge up and to the right and meets the curve in a short thick accent patch, labelled dA. "
       "The distance r is marked along the wedge, and a small arc at the charge marks d Omega. At the patch, two "
       "arrows: r hat along the wedge and the normal n hat, tilted from it by the angle alpha. Notes at the right: "
       "d Omega = cos alpha dA / r squared; flux through the patch = (q / 4 pi epsilon 0) d Omega; total q / "
       "epsilon 0.")


@figure("f3-08-any-surface", size=(WIDE, 2.6), alt=ALT)
def any_surface(c):
    f = np.linspace(PHI0 - HALF, PHI0 + HALF, 41)
    c.polygon(np.vstack([[0, 0], curve(f)]), fill=tint("accent", 0.7), color=None, layer=0)
    c.path([[0, 0], curve(PHI0 - HALF)], color="accent", width=style.CONSTR)
    c.path([[0, 0], curve(PHI0 + HALF)], color="accent", width=style.CONSTR)
    c.path(curve(np.linspace(0, 2 * math.pi, 361)), color="ink", width=style.CURVE, closed=True)
    c.path(curve(f), color="accent", width=2.4)

    P = R0 * RHAT
    c.arrow(P, P + 0.5 * RHAT, color="ink", width=style.VECTOR)
    c.arrow(P, P + 0.5 * NHAT, color="ink", width=style.VECTOR)
    c.label(P + 0.5 * RHAT, "\\hat{\\mathbf{r}}", pos="right", gap=2)
    c.label(P + 0.5 * NHAT, "\\hat{\\mathbf{n}}", pos="above", gap=2)
    c.angle(P, P + RHAT, P + NHAT, label="\\alpha", r=16)
    c.label(curve(PHI0 + HALF), "\\mathrm{d}A", pos="above left", color="accent", gap=2)
    c.label(0.5 * P, "r", pos="below right", gap=3)
    c.arc((0, 0), 0.3, math.degrees(PHI0 - HALF), math.degrees(PHI0 + HALF), color="ink", width=style.CTRL)
    c.label(0.3 * np.array([math.cos(PHI0 + HALF), math.sin(PHI0 + HALF)]), "\\mathrm{d}\\Omega",
            pos="above left", gap=2)
    c.point((0, 0), "q", pos="below left")

    x0 = 1.62
    c.label((x0, 0.42), "\\mathrm{d}\\Omega = \\cos\\alpha\\,\\mathrm{d}A/r^2", pos="right", gap=0)
    c.text((x0, 0.02), "flux through the patch", pos="right", gap=0)
    c.label((x0 + 0.12, -0.24), "= (q/4\\pi\\varepsilon_0)\\,\\mathrm{d}\\Omega", pos="right", gap=0)
    c.text((x0, -0.66), "total $q/\\varepsilon_0$", pos="right", gap=0, color="accent")
