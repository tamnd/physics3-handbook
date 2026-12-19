"""M1, Chapter 8, fig:exr-cone-inertia. A solid uniform cone of mass M, height H and base radius R turns about its axis
of symmetry. Cut it into thin discs: the disc at the height z above the tip has the radius rho = R z / H and the
thickness dz."""

import math

from phb.figlib import HALF, figure, style, tint

ALT = ("A solid cone with its tip down and its round base up, seen from the side, with its axis drawn dashed and "
       "vertical. A thin horizontal slice at the height z above the tip is shaded; its radius rho and its thickness dz "
       "are marked. The base has the radius R, and the height of the cone is H.")


def ellipse(cx, cy, a, b, t0=0.0, t1=360.0, n=80):
    return [(cx + a * math.cos(math.radians(t0 + (t1 - t0) * i / n)),
             cy + b * math.sin(math.radians(t0 + (t1 - t0) * i / n))) for i in range(n + 1)]


@figure("m1-08-exr-cone-inertia", size=(HALF, 2.8), alt=ALT)
def cone(c):
    H, R = 2.6, 1.1
    c.polygon([(0, 0), (R, H)] + ellipse(0, H, R, 0.25, 0, 180)[1:] + [(-R, H)], fill=tint("muted", 0.85),
              color="ink", width=style.VECTOR)
    c.path(ellipse(0, H, R, 0.25, 180, 360), color="ink", width=style.VECTOR)
    z, dz = 1.5, 0.14
    r0, r1 = R * z / H, R * (z + dz) / H
    c.polygon([(-r0, z), (r0, z), (r1, z + dz), (-r1, z + dz)], fill=tint("accent", 0.4), color="accent",
              width=style.CTRL)
    c.segment((0, -0.3), (0, H + 0.6), color="ink", width=style.CTRL, dash="dashed")
    c.segment((0, z), (r0, z), color="accent", width=style.CTRL)
    c.label((r0 / 2, z), r"\rho", pos="below", color="accent")
    c.label((r1, z + dz / 2), r"\mathrm{d}z", pos="right", color="accent", size="footnotesize")
    c.segment((0, H), (R, H), color="ink", width=style.CONSTR)
    c.label((R / 2, H), "R", pos="above")
    c.arrow((-R - 0.35, 0), (-R - 0.35, H), color="ink", width=style.CTRL, label="H", pos="left", at=0.5, both=True)
    c.arrow((-0.25, 0), (-0.25, z), color="muted", width=style.CTRL, label="z", pos="right", at=0.5, both=True)
