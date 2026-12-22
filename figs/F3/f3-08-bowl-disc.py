"""F3, Chapter 8, fig:ith-bowl-disc. A disc and a bowl on one circle, and the flux of 2 omega z-hat through both.

An orthographic view from the elevation of 22 degrees (x to the right, z up, y into the page). The circle C of radius R
in the plane z = 0 is run counterclockwise as seen from +z (one arrow on its front half). The flat disc on it is light
grey and the bowl, the half sphere of radius R below it, is a light accent shade with an accent outline: its outline is
the lower half of the circle of radius R in the drawing and the front half of the rim. Five vertical arrows of the
constant field 2 omega z-hat run up through the bowl and the disc; the parts behind the bowl or under the disc are
dashed. With the turntable of the text, R = 0.15 m and omega = 3.4907 rad/s, the flux through the disc is
2 omega pi R^2 = 0.4935 m^2/s (asserted). The flux through the half sphere, with the normal that the right-hand rule
gives with C (up and in), computed by Gauss-Legendre quadrature, is the same number to 1e-10, and so is the flux
through spherical caps of the depths 0.3 R, R and 2.5 R (a sock deeper than a half sphere) (asserted).
"""

import math

import numpy as np

from phb.figlib import WIDE, figure, style, tint

R_M, OMEGA = 0.15, 3.4907
FLUX = 2 * OMEGA * math.pi * R_M ** 2
assert round(FLUX, 4) == 0.4935
XG, WG = np.polynomial.legendre.leggauss(40)


def cap_flux(h):
    """The flux of 2 omega z-hat through the spherical cap of depth h below the circle of radius R_M, with the normal
    toward the centre of its sphere (up at the rim, as the right-hand rule gives with C): Gauss-Legendre in the angle
    a from the lowest point, times 2 pi in the azimuth, where the integrand does not depend on it."""
    rho = (R_M ** 2 + h ** 2) / (2 * h)
    amax = math.asin(R_M / rho) if h <= R_M else math.pi - math.asin(R_M / rho)
    a = amax / 2 * (XG + 1)
    return 2 * math.pi * float(np.sum(WG * 2 * OMEGA * np.cos(a) * rho ** 2 * np.sin(a))) * amax / 2


assert abs(cap_flux(R_M) - FLUX) < 1e-10                      # the half sphere
for depth in (0.3, 2.5):
    assert abs(cap_flux(depth * R_M) - FLUX) < 1e-10

EL = math.radians(22.0)
R = 1.0                                                       # the radius in the drawing
FEET = [(-0.72, 0.22), (-0.38, -0.42), (0.0, 0.32), (0.36, -0.3), (0.7, 0.12)]
ZLO, ZHI = -1.42, 0.78


def P(x, y, z):
    """The orthographic view: x to the right, and z and y into the drawing upward."""
    return np.array([x, z * math.cos(EL) + y * math.sin(EL)])


ALT = ("A circle C drawn in perspective as an ellipse, with an arrow that runs counterclockwise as seen from above. "
       "The flat disc on the circle is light grey. Below it hangs a bowl, a half sphere with the same rim, shaded in "
       "a light accent colour. Five vertical arrows of the field 2 omega z-hat come up from below, pass through the "
       "bowl and the disc, and go on upward; their parts hidden behind the bowl are dashed. The radius R of the "
       "circle is marked. Beside the drawing: the flux through the disc equals the flux through the bowl, 2 omega "
       "pi R squared, which is 0.4935 square metres per second for R = 0.15 m and omega = 3.4907 rad/s.")


@figure("f3-08-bowl-disc", size=(WIDE, 2.5), alt=ALT)
def bowl_disc(c):
    t = np.linspace(0.0, 2 * math.pi, 181)
    rim = np.array([P(R * math.cos(u), R * math.sin(u), 0.0) for u in t])
    front = np.array([P(R * math.cos(u), R * math.sin(u), 0.0) for u in np.linspace(math.pi, 2 * math.pi, 91)])
    lower = np.array([(R * math.cos(u), R * math.sin(u)) for u in np.linspace(0.0, -math.pi, 91)])
    c.path(np.vstack([front, lower]), color="accent", width=style.VECTOR, closed=True, fill=tint("accent", 0.82),
           layer=1)
    c.path(rim, color="ink", width=style.CURVE, closed=True, fill=tint("ink", 0.86), layer=1)
    k = 140
    c.path(rim[k - 3:k + 2], color="ink", width=style.CURVE, arrow="->")
    o = P(0, 0, 0)
    c.segment(o, P(R, 0, 0), color="muted", width=style.CONSTR)
    c.point(o, color="ink", r=1.2)
    c.label(P(0.54 * R, 0, 0), "R", pos="above", gap=2)
    c.label(P(R * math.cos(0.5), R * math.sin(0.5), 0), "C", pos="above right", gap=2)
    for x, y in FEET:
        ysil = -math.sqrt(R * R - x * x)                     # where the arrow meets the outline of the bowl
        ydisc = y * math.sin(EL)                              # where it comes out of the disc
        lo, top = P(x, y, ZLO), P(x, y, ZHI)
        c.segment(lo, (x, ysil), color="ink", width=style.VECTOR)
        c.segment((x, ysil), (x, ydisc), color="muted", width=style.CTRL, dash="dashed")
        c.arrow((x, ydisc), top, color="ink", width=style.VECTOR)
    c.label(P(*FEET[0], ZHI), "2\\omega\\hat{\\mathbf{z}}", pos="above", gap=2)
    c.text(P(-R, 0, 0) + (-0.08, 0.0), "disc", pos="left")
    c.text((-0.86, -0.62), "bowl", pos="left", color="accent", gap=4)
    x0 = 1.28
    c.text((x0, 0.62), "flux through the disc", pos="right", gap=0)
    c.text((x0, 0.34), "= flux through the bowl", pos="right", gap=0, color="accent")
    c.label((x0, 0.04), "= 2\\omega\\pi R^2 = " + f"{FLUX:.4f}" + "\\ \\mathrm{m^2/s}", pos="right", gap=0)
    c.text((x0, -0.3), "for $R = 0.15$ m, $\\omega = 3.4907$ rad/s", pos="right", gap=0, color="muted")
