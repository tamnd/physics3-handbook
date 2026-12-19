"""E1, Chapter 12, fig:mxw-leaking. A charged ball in a conducting liquid. At each of eight points round it the
current density J points outward (ink) and the displacement current density eps0 dE/dt points inward with the same
size (accent), side by side; their sum is zero, and B = 0 everywhere."""

import math

from phb.figlib import WIDE, figure, style, tint

ALT = ("A charged ball, marked plus, in a shaded conducting liquid. At eight points round it two arrows of the same "
       "length lie side by side: one in ink points outward, the current density J, and one in the accent points "
       "inward, the displacement current density. A note says that B is zero.")


@figure("e1-12-leaking", size=(WIDE, 2.4), alt=ALT)
def leaking(c):
    c.view(-2.6, 2.6, -1.6, 1.6)
    c.rounded_rect(-2.5, -1.5, 2.5, 1.5, 0.2, color="muted", width=style.CTRL, fill=tint("muted", 0.9))
    c.circle((0, 0), 0.4, color="accent", width=style.CURVE, fill=tint("accent", 0.75))
    c.text((0, 0), "+Q", color="accent")
    for k in range(8):
        t = math.radians(45 * k + 22.5)
        u = (math.cos(t), math.sin(t))
        n = (-u[1], u[0])
        d = 0.07
        p0 = (0.6 * u[0] + d * n[0], 0.6 * u[1] + d * n[1])
        p1 = (1.2 * u[0] + d * n[0], 1.2 * u[1] + d * n[1])
        c.arrow(p0, p1, color="ink")
        q0 = (1.2 * u[0] - d * n[0], 1.2 * u[1] - d * n[1])
        q1 = (0.6 * u[0] - d * n[0], 0.6 * u[1] - d * n[1])
        c.arrow(q0, q1, color="accent")
    c.label((1.25 * math.cos(0.39), 1.25 * math.sin(0.39)), r"\mathbf{J}", pos="right")
    c.label((1.25 * math.cos(-0.39), 1.25 * math.sin(-0.39)), r"\varepsilon_0\,\partial\mathbf{E}/\partial t",
            pos="right", color="accent")
    c.label((-1.75, 1.2), r"\mathbf{B} = 0")
