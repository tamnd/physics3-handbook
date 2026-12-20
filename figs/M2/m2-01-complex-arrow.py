"""M2, Chapter 1, fig:sho-complex-arrow. The turning arrow x~ e^{i omega0 t} in the complex plane (@eq:sho-complex).

|x~| = A, the complex amplitude x~ = A e^{-i phi} at t = 0 is drawn dashed at the angle -phi = -35 degrees, and the
arrow at a later time at the angle omega0 t - phi = 55 degrees. Its real part, the shadow on the real axis, is x(t).
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PHI = math.radians(35)
NOW = math.radians(55)
ALT = ("The complex plane with a real axis Re and an imaginary axis Im, and a dashed circle of radius A about the "
       "origin. A dashed arrow x tilde points into the lower right, at the angle minus phi below the real axis. A "
       "solid arrow of the same length points to the upper right, at the angle omega zero t minus phi above the real "
       "axis. A curved arrow between them shows the turn counterclockwise, labelled omega zero. A dashed line drops "
       "from the tip of the solid arrow to the real axis, where a dot is labelled x of t.")


@figure("m2-01-complex-arrow", size=(FULL, 2.6), alt=ALT)
def arrow(c):
    c.path([(-1.4, 0), (1.5, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([(0, -1.3), (0, 1.4)], color="ink", width=style.AXIS, arrow="->")
    c.label((1.5, 0), "\\operatorname{Re}", pos="right")
    c.label((0, 1.4), "\\operatorname{Im}", pos="right")
    c.circle((0, 0), 1.0, color="muted", width=style.CONSTR, dash="dashed")
    p0 = (math.cos(PHI), -math.sin(PHI))
    p1 = (math.cos(NOW), math.sin(NOW))
    c.arrow((0, 0), p0, color="accent", width=style.VECTOR, dash="dashed")
    c.label(p0, "\\tilde{x}", pos="below right", color="accent")
    c.angle((0, 0), p0, (1, 0), label="\\varphi", r=22)
    c.arrow((0, 0), p1, color="accent", width=style.CURVE)
    c.label(p1, "\\tilde{x}e^{i\\omega_0 t}", pos="above right", color="accent")
    c.angle((0, 0), (1, 0), p1, label="\\omega_0 t - \\varphi", r=34)
    c.arc((0, 0), 1.18, -20, 40, color="ink", width=style.CTRL, arrow="->")
    c.label((1.18 * math.cos(math.radians(10)), 1.18 * math.sin(math.radians(10))), "\\omega_0", pos="right",
            gap=3)
    c.segment(p1, (p1[0], 0), color="muted", width=style.CTRL, dash="dashed")
    c.point((p1[0], 0), "x(t)", pos="below right", r=2.2)
    c.label((-0.72, 0.72), "A", pos="above left")
