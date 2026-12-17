"""M1, Chapter 6, fig:work-energy-derivation. A body on a curved path with its velocity and the net force, split into
the part along v (it does the work and changes the speed) and the part at a right angle (it bends the path)."""

import math

from _m1_06 import dot, force

from phb.figlib import WIDE, figure, style


def path(s):
    return (s, 0.9 * math.sin(0.55 * s) + 0.05 * s * s)


ALT = ("A curved path rising to the right. At one point a body has its velocity v along the path. The net force points "
       "up and back at an angle. Dashed arrows split it into a part along the velocity and a part at a right angle to "
       "it. The part along v is labelled: changes the speed. The part at a right angle is labelled: bends the path.")


@figure("m1-06-work-energy-derivation", size=(WIDE, 2.2), alt=ALT)
def split(c):
    c.curve([path(-0.5 + 6.5 * i / 200) for i in range(201)], color="muted", width=style.VECTOR)
    s0 = 2.4
    p = path(s0)
    q = path(s0 + 1e-4)
    L = math.dist(p, q)
    t = ((q[0] - p[0]) / L, (q[1] - p[1]) / L)
    n = (-t[1], t[0])
    dot(c, p)
    c.arrow(p, (p[0] + 1.5 * t[0], p[1] + 1.5 * t[1]), color="ink", label=r"\mathbf{v}", pos="below right")
    fpar, fperp = 0.9, 1.4
    F = (fpar * t[0] + fperp * n[0], fpar * t[1] + fperp * n[1])
    force(c, p, F, r"\mathbf{F}_\text{net}", pos="above")
    a = (p[0] + fpar * t[0], p[1] + fpar * t[1])
    b = (p[0] + fperp * n[0], p[1] + fperp * n[1])
    c.arrow(p, a, color="accent", width=style.VECTOR, dash="dashed")
    c.arrow(p, b, color="accent", width=style.VECTOR, dash="dashed")
    c.segment(a, (p[0] + F[0], p[1] + F[1]), color="muted", width=style.CONSTR, dash="dotted")
    c.segment(b, (p[0] + F[0], p[1] + F[1]), color="muted", width=style.CONSTR, dash="dotted")
    c.right_angle(p, a, b)
    c.text(b, "bends the path", pos="left", size="footnotesize", gap=4)
    c.text((p[0] + 0.75 * fpar * t[0], p[1] + 0.75 * fpar * t[1]), "changes the speed", pos="below right",
           size="footnotesize", gap=8)
