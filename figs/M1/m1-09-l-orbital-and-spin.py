"""M1, Chapter 9, fig:l-orbital-and-spin. The angular momentum of the Earth about the Sun: the orbital part
R x M V, at right angles to the plane of the orbit, and the spin part L_cm along the axis of the Earth, tilted by 23.4
degrees. Not to scale; the ratio 4.5e6 is computed from the numbers of ex:earth-orbital-l and ex:earth-spin-l."""

import math

from phb.figlib import FULL, figure, style, tint

L_ORB = 5.97e24 * 2.978e4 * 1.496e11
L_SPIN = 8.03e37 * 2 * math.pi / 86164
assert round(L_ORB / L_SPIN / 1e6, 1) == 4.5
TILT = 23.4

ALT = ("The Sun at the centre of a flat ellipse, the orbit of the Earth seen at a slant. A long arrow labelled R cm "
       "cross M v cm stands up from the Sun, at right angles to the plane of the orbit. On the orbit at the front right "
       "is the Earth, with an arrow R cm from the Sun to it and an arrow v cm along the orbit. A short arrow L cm points "
       "along the axis of the Earth, tilted by 23.4 degrees from the upright direction.")


@figure("m1-09-l-orbital-and-spin", size=(FULL, 2.4), alt=ALT)
def lparts(c):
    rx, ry = 3.0, 0.75
    c.path([(rx * math.cos(t / 100 * 2 * math.pi), ry * math.sin(t / 100 * 2 * math.pi)) for t in range(101)],
           color="muted", width=style.CTRL, closed=True, fill=tint("muted", 0.9))
    c.circle((0, 0), 0.28, color="accent", width=style.VECTOR, fill=tint("accent", 0.55))
    c.text((0.0, -0.28), "Sun", pos="below")
    c.arrow((0, 0.28), (0, 2.2), color="accent", width=style.CURVE,
            label=r"\mathbf{R}_\mathrm{cm}\times M\mathbf{v}_\mathrm{cm}", pos="right")
    t = math.radians(-55)
    e = (rx * math.cos(t), ry * math.sin(t))
    c.arrow((0, 0), (e[0] * 0.93, e[1] * 0.93), color="ink", width=style.CTRL, label=r"\mathbf{R}_\mathrm{cm}", pos="below",
            at=0.5)
    tang = (-rx * math.sin(t), ry * math.cos(t))
    n = math.hypot(*tang)
    c.arrow(e, (e[0] + 1.0 * tang[0] / n, e[1] + 1.0 * tang[1] / n), color="ink", width=style.VECTOR,
            label=r"\mathbf{v}_\mathrm{cm}", pos="right")
    c.circle(e, 0.16, color="ink", width=style.VECTOR, fill=tint("muted", 0.5))
    a = math.radians(TILT)
    top = (e[0] - 0.8 * math.sin(a), e[1] + 0.8 * math.cos(a))
    c.segment(e, (e[0], e[1] + 0.95), color="muted", width=style.CONSTR, dash="dashed")
    c.arrow(e, top, color="accent", width=style.CURVE, label=r"\mathbf{L}_{\mathrm{cm}}", pos="left")
    c.angle(e, (e[0], e[1] + 1), top, r=22)
    c.label((e[0] + 0.05, e[1] + 0.95), r"23.4^\circ", pos="above right", size="footnotesize")
