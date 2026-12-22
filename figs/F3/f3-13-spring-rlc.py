"""F3, Chapter 13, fig:sod-spring-rlc. The mass, spring and damper beside the RLC loop, term by term.

(a) A wall on the left, a spring k (top) and a damper b (bottom, a cylinder with a piston) from the wall to a block m
that moves along x; the equation m x'' + b x' + k x = 0 below. (b) A loop with a coil L, a resistor R and a capacitor
C, with the current I marked; the equation L q'' + R q' + q/C = 0 below.
"""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

ALT = ("(a) A wall on the left joined to a block marked m by two parts side by side: a spring marked k above and a "
       "damper marked b below, a piston in a cylinder. An arrow along the floor marks x. Below it is the equation m "
       "x double dot plus b x dot plus k x equals zero. (b) A rectangular loop with a coil marked L on the left, a "
       "resistor marked R on top and a capacitor marked C on the right, with an arrow for the current I. Below it "
       "is the equation L q double dot plus R q dot plus q over C equals zero.")


def damper(c, p, q, label):
    """A damper from p to q (horizontal): a rod from p into an open cylinder fixed to q."""
    (x0, y), (x1, _) = p, q
    L = x1 - x0
    cy0, cy1 = x0 + 0.35 * L, x1 - 0.12 * L
    h = 0.11
    c.path([(cy0, y + h), (cy1, y + h), (cy1, y - h), (cy0, y - h)], color="ink", width=1.0)
    c.segment((cy1, y), (x1, y), color="ink", width=1.0)
    px = cy0 + 0.35 * (cy1 - cy0)
    c.segment((x0, y), (px, y), color="ink", width=1.0)
    c.segment((px, y - 0.8 * h), (px, y + 0.8 * h), color="ink", width=1.6)
    c.label(((cy0 + cy1) / 2, y + h), label, pos="above", gap=2)


@figure("f3-13-spring-rlc", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def spring_rlc(a, b):
    a.view(-0.3, 2.6, -0.95, 1.2)
    ph.wall(a, 0.0, -0.05, 1.0, side="left")
    ph.spring(a, (0.0, 0.75), (1.45, 0.75), coils=6, width=0.18, label="k")
    damper(a, (0.0, 0.25), (1.45, 0.25), "b")
    ph.block(a, (1.8, 0.47), 0.7, 0.95, label="m")
    ph.ground(a, 0.0, 2.4, -0.05)
    a.arrow((1.45, -0.3), (2.25, -0.3), color="accent", label="x", pos="right")
    a.label((1.15, -0.72), "m\\ddot x + b\\dot x + kx = 0", pos="center")
    a.caption = "mass, damper, spring"

    b.view(-0.5, 2.1, -0.95, 1.2)
    p, q, r, s = (0, -0.05), (0, 0.85), (1.6, 0.85), (1.6, -0.05)
    ph.inductor(b, p, q, label="L", size=0.6, side=-1)
    ph.resistor(b, q, r, label="R", size=0.6)
    ph.capacitor(b, r, s, label="C", side=-1)
    ph.wire(b, [s, p])
    ph.current(b, (0.3, -0.05), (1.3, -0.05), label="I", side=-1)
    b.label((0.8, -0.72), "L\\ddot q + R\\dot q + q/C = 0", pos="center")
    b.caption = "coil, resistor, capacitor"
