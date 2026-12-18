"""M1, Chapter 8, fig:exr-bolt-torque. A wheel nut must be turned with a torque of 40 N m. The spanner holds the force
0.20 m from the centre of the nut. Part (a): the push is at right angles to the handle. Part (b): the push is at 60
degrees to the handle."""

import math

from phb.figlib import WIDE, figure, style, tint

ALT = ("A spanner on a wheel nut, seen face on. The handle runs to the right; a hand pushes down at its end, 0.20 m "
       "from the centre of the nut. A solid arrow pushes at right angles to the handle, and a dashed arrow pushes at "
       "60 degrees to it.")


@figure("m1-08-exr-bolt-torque", size=(WIDE, 1.8), alt=ALT)
def bolt(c):
    L = 3.2
    c.polygon([(-0.1, -0.35), (L + 0.12, -0.1), (L + 0.12, 0.1), (-0.1, 0.35)], fill=tint("muted", 0.75),
              color="ink", width=style.VECTOR)
    c.circle((0, 0), 0.45, color="ink", width=style.VECTOR, fill=tint("muted", 0.75))
    hexa = [(0.26 * math.cos(math.radians(60 * k)), 0.26 * math.sin(math.radians(60 * k))) for k in range(6)]
    c.polygon(hexa, fill="white", color="ink", width=style.VECTOR)
    c.point((0, 0))
    p = (L, 0.0)
    c.arrow((L, 1.3), (L, 0.12), color="accent", width=style.CURVE, label=r"\mathbf{F}", pos="right", at=0.0)
    a = math.radians(60)
    q = (L - 1.2 * math.cos(a), 1.2 * math.sin(a) + 0.12)
    c.arrow(q, (L, 0.12), color="accent", width=style.VECTOR, dash="dashed")
    c.angle(p, (q[0], q[1] - 0.12), (L - 1, 0), label=r"60^\circ", r=24)
    c.brace((L, -0.4), (0, -0.4), r"0.20\ \mathrm{m}")
