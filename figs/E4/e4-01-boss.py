"""E4, Chapter 1, fig:bnd-boss. Two uses of the ball in a field.

(a) Units with a = 1 and E0 = 1, a cut through the axis: a hemispherical bump on a grounded plane z = 0 in a field
normal to the plane. V = z (1 - 1/r^3), the upper half of the ball of eq:lgd-ball (sec:bnd-spheres). The lines of
the field are the level lines of the Stokes stream function psi = (rho^2/2)(1 + 2/r^3), rho = |x|; far away
psi = rho_inf^2/2, and the lines with rho_inf < sqrt(3) end on the bump. Equipotentials (muted) at V = 0.25 to 2.25;
lines of the field (ink) at rho_inf = 0.3, 0.6, ..., 2.7. Asserted: the field at the top is 3, by a difference.
(b) sigma/(eps0 E0) = q + 3 cos theta (eq:bnd-charged-ball) against theta from 0 to 180 degrees, with q = Q/(4 pi
eps0 a^2 E0) = 0 (ink), 1 (accent) and 3 (dashed). The dots mark the zeros: 90, 109.47 and 180 degrees (asserted).
"""

import math

import numpy as np

from _e4_01 import keep
from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

BOX = (-2.8, 2.8, 0.0, 2.6)


def v(x, z):
    r = math.hypot(x, z)
    return z * (1 - 1 / r ** 3) if r > 1e-9 else 0.0


def psi(x, z):
    r = math.hypot(x, z)
    return 0.5 * x * x * (1 + 2 / r ** 3) if r > 1e-9 else 0.0


H = 1e-6
assert abs((v(0, 1 + 2 * H) - v(0, 1)) / (2 * H) - 3) < 1e-4
ZEROS = [math.degrees(math.acos(-q / 3)) for q in (0, 1, 3)]
assert abs(ZEROS[0] - 90) < 1e-9 and abs(ZEROS[1] - 109.47) < 0.005 and abs(ZEROS[2] - 180) < 1e-9


def outside(x, z):
    return x * x + z * z > 1.0 and z > 0


ALT = ("(a) A cut through a half ball standing on a flat grounded plane, in a vertical field. Grey equipotentials "
       "run flat high up and bend over the bump, crowding at its top; dark vertical lines of the field come down "
       "from above, and the ones near the axis bend onto the bump, crowding at its top, marked 3 E0. (b) The "
       "charge on a ball against the angle from 0 to 180 degrees, three cosine curves shifted up by 0, 1 and 3. "
       "Dots mark where each crosses zero, at 90 degrees, at about 110 degrees, and at 180 degrees, where the "
       "highest curve only touches zero.")


@figure("e4-01-boss", size=(FULL, 2.1), panels=2, ratios=(1.1, 0.9), share=False, alt=ALT)
def boss(a, b):
    a.view(*BOX)
    for lev in [0.25 * k for k in range(1, 10)]:
        for p in keep(ph.contour(v, BOX, lev, n=220), outside):
            a.path(p, color="muted", width=style.GRID)
    for k in range(1, 10):
        rho = 0.3 * k
        for p in keep(ph.contour(psi, BOX, 0.5 * rho * rho, n=220), outside):
            a.path(p, color="ink", width=style.VECTOR)
    half = [(math.cos(t), math.sin(t)) for t in np.linspace(0, math.pi, 91)]
    a.polygon(half, fill=tint("ink", 0.6), color="ink",
              width=style.CURVE)
    ph.ground(a, -2.8, 2.8, 0.0)
    a.label((0.0, 1.0), "3E_0", pos="above", halo=True)
    a.caption = "a bump on a plane"

    f = ph.Frame(b, (0.0, 180.0), (-3.0, 6.0), box=(0, 0, 2.6, 2.0))
    f.axes("\\theta", "\\sigma/\\varepsilon_0E_0", "°", "", xticks=[0, 45, 90, 135, 180],
           yticks=[-3, 0, 3, 6], grid=False, xat=-3.0)
    b.segment(f(0, 0), f(180, 0), color="light", width=style.GRID)
    for q, color, dash in ((0, "ink", "solid"), (1, "accent", "solid"), (3, "ink", "dashed")):
        f.curve(lambda t, q=q: q + 3 * math.cos(math.radians(t)), color=color, dash=dash, n=180)
    for z in ZEROS:
        f.point(z, 0.0, color="accent")
    b.label(f(40, 3 + 3 * math.cos(math.radians(40))), "Q = 12\\pi\\varepsilon_0a^2E_0", pos="above right",
            size="footnotesize")
    b.label(f(6, -2.3), "Q = 4\\pi\\varepsilon_0a^2E_0", pos="right", color="accent",
            size="footnotesize")
    b.label(f(80, 3 * math.cos(math.radians(80))), "Q = 0", pos="below left", size="footnotesize")
    b.caption = "charge on a ball"
