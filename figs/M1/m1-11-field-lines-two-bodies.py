"""M1, Chapter 11, fig:field-lines-two-bodies. The field of the Earth and the Moon together, from the sum of the two
inverse-square fields, with the mass ratio 81.30 and the distance d = 384 400 km. (a) The direction of the field on a
grid in the plane of the two bodies (arrows of one length; the bodies are drawn large). (b) The component g_x along
the line from the Earth to the Moon: it is zero at 0.900 d, 346 000 km from the Earth."""

import math

from _m1_11 import GM_E, MASS_RATIO, R_MOON_ORBIT, Frame, ball, earth

from phb.figlib import FULL, figure, style

Q = 1.0 / MASS_RATIO
X0 = 1.0 / (1.0 + math.sqrt(Q))           # the zero point in units of d
assert abs(X0 - 0.9002) < 1e-4 and round(X0 * R_MOON_ORBIT / 1e6) == 346
UNIT = GM_E / R_MOON_ORBIT ** 2            # m/s^2, the field of the Earth at the Moon


def field(x, y):
    """The field in units of GM_E/d^2 at (x, y) in units of d; the Earth at (0, 0), the Moon at (1, 0)."""
    gx = gy = 0.0
    for m, cx in ((1.0, 0.0), (Q, 1.0)):
        dx, dy = x - cx, y
        r3 = math.hypot(dx, dy) ** 3
        gx -= m * dx / r3
        gy -= m * dy / r3
    return gx, gy


ALT = ("(a) The Earth on the left and the Moon on the right, with arrows of the gravitational field on a grid. Far "
       "from the Moon all arrows point toward the Earth; close to the Moon they turn toward the Moon. A point between "
       "them, at 0.900 of the distance from the Earth, has no field. (b) A graph of the field component along the "
       "line from the Earth to the Moon, in millimetres per second squared. It is negative, toward the Earth, and "
       "crosses zero at 0.900 of the distance, then rises steeply near the Moon.")

W = 4.6      # drawing units per d in panel (a)


@figure("m1-11-field-lines-two-bodies", size=(FULL, 2.6), panels=2, ratios=(1.25, 1), alt=ALT)
def two(a, b):
    for i in range(15):
        for j in range(7):
            x, y = -0.12 + 1.26 * i / 14, -0.42 + 0.84 * j / 6
            if math.hypot(x, y) < 0.09 or (math.hypot(x, y) < 0.21 and y < 0) or math.hypot(x - 1, y) < 0.05 or (abs(y) < 1e-9 and x > 1.0):
                continue
            gx, gy = field(x, y)
            g = math.hypot(gx, gy)
            L = 0.22
            p = (W * x, W * y)
            a.arrow(p, (p[0] + L * gx / g, p[1] + L * gy / g), color="ink", width=style.CTRL)
    earth(a, (0, 0), 0.26)
    ball(a, (W, 0), 0.12, color="muted", k=0.5)
    a.text((0, -0.26), "Earth", pos="below", size="small", gap=2)
    a.text((W + 0.12, 0), "Moon", pos="right", size="small", gap=3)
    a.point((W * X0, 0), color="accent", r=2.6)
    a.label((W * X0, 0.05), r"\mathbf{g} = 0", pos="above", color="accent", gap=5)
    F = Frame(b, (0.6, 1.0), (-8.0, 8.0), (0, 0, 2.6, 2.4))
    F.axes(xlabel=r"x/d", ylabel=r"g_x / (\mathrm{mm/s^2})", xticks=[0.6, 0.7, 0.8, 0.9, 1.0],
           yticks=[-8, -4, 0, 4, 8], xticklabels=["0.6", "0.7", "0.8", "0.9", "1"], over=0.25)
    b.path([F(0.6, 0), F(1.0, 0)], color="muted", width=style.CONSTR)
    pts = []
    for k in range(400):
        x = 0.6 + 0.37 * k / 399
        v = field(x, 0)[0] * UNIT * 1e3
        if v > 8:
            break
        pts.append(F(x, v))
    b.curve(pts, color="accent")
    b.point(F(X0, 0), color="accent", r=2.4)
    b.label(F(X0, 0), r"0.900\,d", pos="above left", gap=4)
