"""F4, Chapter 8, fig:stl-chain-forces. The forces on a piece of a hanging chain.

The chain in its first mode, chain(1, u) of _f4_08, drawn with the swing much enlarged and the height up the page.
The piece between u = 0.30 and u = 0.42 (accent). The tension mu g x pulls along the chain at each end of the piece,
down at the lower end and up at the upper end; the arrows have the lengths 0.30 and 0.42 times one scale, in
proportion to the tension (asserted). A schematic: the numbers are only for the shape.
"""

import numpy as np
from _f4_08 import chain

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

H, W, K = 3.0, 1.1, 2.4
U0, U1 = 0.30, 0.42
OFF = 0.08
U = np.linspace(0, 1, 401)


def at(u):
    return np.array([W * float(chain(1, u)), H * u])


def along(u):
    d = at(u + 1e-5) - at(u - 1e-5)
    return d / np.linalg.norm(d)


P0, P1 = at(U0), at(U1)
T0, T1 = -K * U0 * along(U0), K * U1 * along(U1)
assert abs(np.linalg.norm(T1) / np.linalg.norm(T0) - U1 / U0) < 1e-9

ALT = ("A chain hangs from a hook, drawn with its swing enlarged, so that it curves from the hook down and out to "
       "the right, where its lower end hangs. A short piece of it is highlighted, between the heights x and x plus "
       "delta x, marked on a vertical axis on the left. Two arrows pull along the chain at the ends of the piece: "
       "a shorter one at the lower end pointing down along the chain, marked mu g x, and a longer one at the upper "
       "end pointing up along the chain, marked mu g times x plus delta x.")


@figure("f4-08-chain-forces", size=(WIDE, 2.6), alt=ALT)
def chain_forces(c):
    ph.ceiling(c, -0.4, 0.4, H)
    c.path([at(u) for u in U], color="muted", width=style.VECTOR)
    c.path([at(u) for u in np.linspace(U0, U1, 41)], color="accent", width=2.2)
    for p, t, name in ((P0, T0, "\\mu g x"), (P1, T1, "\\mu g\\,(x + \\Delta x)")):
        q = p + OFF * np.array([t[1], -t[0]]) / np.linalg.norm(t) * np.sign(t[1])
        ph.force(c, q, t, color="ink", width=style.CURVE)
        c.label(q + t, name, pos="right", size="small", gap=3)
    xa = -0.75
    c.path([(xa, 0), (xa, H + 0.25)], color="ink", width=style.AXIS, arrow="->")
    c.label((xa, H + 0.25), "x", pos="right", gap=4)
    for p, name in ((P0, "x"), (P1, "x + \\Delta x")):
        c.path([(xa, p[1]), p], color="muted", width=style.CTRL, dash="dashed")
        c.tick((xa, p[1]), (1, 0))
        c.label((xa, p[1]), name, pos="left", size="small", gap=3)
    c.point(at(0.0), r=1.8)
