"""Z0, the gallery of the physics kit (docs/figures.md): free-body diagrams of a point at rest, a block pulled at an
angle, and a ball on a string. free_body gives back the net force."""

import math

from phb.figlib import FULL, figure
from phb.figlib import physics as ph


@figure("z0-free-body", size=(FULL, 1.9), panels=3,
        alt="Three free-body diagrams: a point with its weight and the normal force; a block pulled by T at 30 "
            "degrees with weight, normal force, friction and the net force; a ball that hangs on a string.")
def free_body(a, b, c):
    net = ph.free_body(a, [((0, -1.0), "m g"), ((0, 1.0), "N")], body="point")
    assert abs(net).max() < 1e-12
    a.caption = "at rest"
    t = math.radians(30)
    T, mg, f = 1.5, 1.3, 0.4
    N = mg - T * math.sin(t)                    # no motion across the floor
    net = ph.free_body(b, [((T * math.cos(t), T * math.sin(t)), "T"), ((0, -mg), "m g"), ((0, N), "N"),
                           ((-f, 0), "f")], body="block", size=(0.9, 0.6), net=r"\mathbf{F}_{\mathrm{net}}")
    assert math.isclose(net[0], T * math.cos(t) - f) and abs(net[1]) < 1e-12
    b.caption = "pulled"
    ph.ceiling(c, -0.6, 0.6, 1.6)
    ph.rope(c, [(0, 1.6), (0, 0.18)])
    ph.free_body(c, [((0, 0.9), "T", (0, 0.18)), ((0, -0.9), "m g", (0, -0.18))], body="ball", size=(0.36, 0.36))
    c.caption = "hanging"
