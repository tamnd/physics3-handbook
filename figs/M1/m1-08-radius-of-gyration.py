"""M1, Chapter 8, fig:radius-of-gyration. (a) A uniform disc of mass M and radius R has I = M R^2 / 2. A thin ring of the
same mass with the radius k = R / sqrt 2 has the same I: k is the radius of gyration. (b) The ratio k / R for five
bodies: a thin ring 1, a thin spherical shell sqrt(2/3) = 0.816, a disc sqrt(1/2) = 0.707, a uniform ball
sqrt(2/5) = 0.632, and the Earth sqrt(0.3308) = 0.575 (the value of I / M R^2 of the model PREM, refs/dziewonski1981)."""

import math

from _m1_08 import axis_dot

from phb.figlib import WIDE, figure, style, tint

ALT = ("(a) A disc of radius R and, inside the same outline, a dashed thin ring of radius k, about 0.71 R, with the "
       "same mass and the same moment of inertia. (b) Bars of k over R for five bodies: thin ring 1, thin spherical "
       "shell 0.82, disc 0.71, uniform ball 0.63, Earth 0.58. The Earth is the lowest, because its mass is "
       "concentrated toward its centre.")

EARTH = 0.3308
KR = [("ring", 1.0), ("shell", math.sqrt(2 / 3)), ("disc", math.sqrt(0.5)), ("ball", math.sqrt(0.4)),
      ("Earth", math.sqrt(EARTH))]
assert [round(v, 3) for _, v in KR] == [1.0, 0.816, 0.707, 0.632, 0.575]


@figure("m1-08-radius-of-gyration", size=(WIDE, 2.3), alt=ALT)
def gyr(c):
    R = 1.3
    o = (0.0, 0.0)
    c.circle(o, R, color="ink", width=style.VECTOR, fill=tint("muted", 0.85))
    k = R / math.sqrt(2)
    c.circle(o, k, color="accent", width=style.CURVE, dash="dashed")
    a = math.radians(30)
    c.segment(o, (R * math.cos(a), R * math.sin(a)), color="ink", width=style.CTRL)
    c.label((0.88 * R * math.cos(a), 0.88 * R * math.sin(a)), "R", pos="above left")
    b = math.radians(-60)
    c.segment(o, (k * math.cos(b), k * math.sin(b)), color="accent", width=style.CTRL)
    c.label((0.55 * k * math.cos(b), 0.55 * k * math.sin(b)), r"k = R/\sqrt{2}", pos="left", color="accent")
    axis_dot(c, o)
    c.text((-R - 0.2, R + 0.3), "(a)", pos="right")
    x0, y0, H, w, step = 2.4, -1.3, 2.4, 0.38, 0.86
    c.segment((x0 - 0.15, y0), (x0 + step * len(KR), y0), color="ink", width=style.AXIS)
    for i, (name, v) in enumerate(KR):
        x = x0 + i * step
        col = "accent" if name == "Earth" else "muted"
        c.polygon([(x, y0), (x + w, y0), (x + w, y0 + H * v), (x, y0 + H * v)], fill=tint(col, 0.5), color="ink",
                  width=style.CTRL)
        c.label((x + w / 2, y0 + H * v), f"{v:.2f}", pos="above", size="footnotesize")
        c.text((x + w / 2, y0), name, pos="below", size="footnotesize")
    c.label((x0 - 0.2, y0 + 0.5 * H), "k/R", pos="left")
    c.text((x0 - 0.35, R + 0.3), "(b)", pos="right")
