"""F3, Chapter 4, fig:mul-inertia-bars. The moment of inertia factor beta = I/(MR^2) of the four bodies of the race.

Each factor is computed here as the integral of (distance from the axis)^2 dm / (M R^2) over the body (Gauss-Legendre
quadrature of 40 points): the ring 1 (all mass at R), the thin spherical shell 2/3 (the mean of sin^2 theta over the
sphere), the disc 1/2 (dm = 2r dr / R^2) and the uniform ball 2/5 (shells of mass 3r^2 dr / R^3, each adding
2/3 r^2 dm), asserted to 1e-9.
The bars are grey, in the order ring, shell, disc, ball, with the value on each; under each bar a sketch of the body
in an oblique view with its axis through the centre dashed (the ring and the disc about the axis perpendicular to
their plane, drawn vertical).
"""

import math

import numpy as np

from phb.figlib import figure, style, tint

NODES, WEIGHTS = np.polynomial.legendre.leggauss(40)


def quad(f, a, b):
    """The integral of f from a to b by Gauss-Legendre quadrature of 40 points."""
    x = (a + b) / 2 + (b - a) / 2 * NODES
    return (b - a) / 2 * float(np.dot(WEIGHTS, [f(t) for t in x]))


RING = 1.0
SHELL = quad(lambda t: math.sin(t) ** 2 * math.sin(t) / 2, 0, math.pi)       # dm = M sin(theta)/2 dtheta
DISC = quad(lambda r: r ** 2 * 2 * r, 0, 1)
BALL = quad(lambda r: 2 / 3 * r ** 2 * 3 * r ** 2, 0, 1)
assert abs(SHELL - 2 / 3) < 1e-9 and abs(DISC - 0.5) < 1e-9 and abs(BALL - 0.4) < 1e-9
assert round(SHELL, 3) == 0.667

BODIES = (("ring", RING, "1"), ("thin shell", SHELL, "\\frac{2}{3}"), ("disc", DISC, "\\frac{1}{2}"),
          ("uniform ball", BALL, "\\frac{2}{5}"))
DX = 2.5                                        # the distance between the bars
W = 0.9                                         # the width of a bar
H = 3.2                                         # the height of a bar of beta = 1
RS = 0.55                                       # the radius of a sketch
YS = -1.05                                      # the centre of the sketches
FLAT = 0.32                                     # the ratio of the axes of a circle seen from above
BAR = tint("ink", 0.72)
BODY = tint("ink", 0.86)

ALT = ("A bar chart of the moment of inertia factor I over M R squared, from 0 to 1, for four bodies about an axis "
       "through the centre. The grey bars fall from left to right: ring 1, thin spherical shell 2/3, disc 1/2 and "
       "uniform ball 2/5. Under each bar is a small sketch of the body with a dashed vertical axis through its centre: "
       "a ring and a disc lying flat, seen from slightly above, a sphere drawn as a thin circle, and a ball shaded "
       "grey.")


def ellipse_pts(c, a, b, t0=0.0, t1=360.0, n=73):
    t = np.radians(np.linspace(t0, t1, n))
    return np.stack([c[0] + a * np.cos(t), c[1] + b * np.sin(t)], axis=1)


def axis(c, x):
    c.segment((x, YS - 1.25 * RS), (x, YS + 1.25 * RS), color="ink", width=style.CTRL, dash="dashed")


@figure("f3-04-inertia-bars", size=(4.3, 2.6), alt=ALT)
def bars(c):
    x0, x1 = -1.4, 3 * DX + 0.9
    c.segment((x0, 0), (x1, 0), color="ink", width=style.AXIS)
    c.arrow((x0, 0), (x0, 1.13 * H), color="ink", width=style.AXIS)
    for v in (0.25, 0.5, 0.75, 1.0):
        c.tick((x0, v * H), (1, 0))
        c.label((x0, v * H), f"{v:g}", pos="left", size="footnotesize", gap=2.6, tick=True)
    c.label((x0, 1.13 * H), "I/(MR^2)", pos="above", gap=3)

    for k, (name, beta, text) in enumerate(BODIES):
        x = k * DX
        c.polygon([(x - W / 2, 0), (x + W / 2, 0), (x + W / 2, beta * H), (x - W / 2, beta * H)], fill=BAR,
                  width=style.CONSTR)
        c.label((x, beta * H), text, pos="above", gap=3)
        c.text((x, YS - 1.3 * RS), name, pos="below", size="footnotesize", gap=3)

    # the ring, lying flat: a thick ellipse; the axis passes behind the back of the ring and in front of the front
    x = 0.0
    axis(c, x)
    c.path(ellipse_pts((x, YS), RS, FLAT * RS), color="ink", width=1.8, closed=True)
    # the thin shell: a circle with its equator
    x = DX
    c.circle((x, YS), RS, color="ink", width=style.CONSTR)
    c.path(ellipse_pts((x, YS), RS, FLAT * RS, 180, 360), color="muted", width=style.CONSTR)
    c.path(ellipse_pts((x, YS), RS, FLAT * RS, 0, 180), color="muted", width=style.CONSTR, dash="dotted")
    axis(c, x)
    # the disc, lying flat: a short cylinder seen from above
    x = 2 * DX
    t = 0.12
    side = np.vstack([ellipse_pts((x, YS - t / 2), RS, FLAT * RS, 180, 360),
                      ellipse_pts((x, YS + t / 2), RS, FLAT * RS, 360, 180)])
    c.polygon(side, fill=tint("ink", 0.7), width=style.CONSTR)
    c.path(ellipse_pts((x, YS + t / 2), RS, FLAT * RS), color="ink", width=style.CONSTR, closed=True, fill=BODY)
    axis(c, x)
    # the uniform ball: a grey disc
    x = 3 * DX
    c.circle((x, YS), RS, color="ink", width=style.CONSTR, fill=tint("ink", 0.7))
    axis(c, x)
