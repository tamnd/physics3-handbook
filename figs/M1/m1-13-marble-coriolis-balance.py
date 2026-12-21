"""M1, Chapter 13, fig:marble-coriolis-balance. The step from the Coriolis force to eq:marble-curvature, for run 4 of
the sample record of lab:rotating-marble: Omega = 1.92 rad/s, v = 0.28 m/s. (a) In the frame of the turntable,
seen from above, the marble passes over the axis with the velocity v. The Coriolis acceleration 2 Omega v points to
the right of v, toward the centre of the circle that fits the path there, at the radius 1/kappa = v / 2 Omega =
7.3 cm. kappa v^2 = 2 Omega v gives kappa = 2 Omega / v = 13.7 1/m. Drawn to scale in cm; the arrows are not to a
scale. (b) The size of the two accelerations against the distance r from the axis, inside the window of 4 cm: the
Coriolis acceleration 2 Omega v = 1.08 m/s^2 does not change with r, and the centrifugal acceleration Omega^2 r grows
from 0 to 0.15 m/s^2 at the edge of the window."""

import math

from phb.figlib import FULL, figure, style, tint

from _m1_13 import LAB_WIN, Frame, lab_record

ALT = ("A simulated run, not a measurement. "
       "Two panels. Left: the frame of the turntable seen from above, with a cross at the axis, a grey disc of "
       "4 centimetres around it and a curved arrow Omega, anticlockwise. The path of the marble passes over the "
       "axis from left to right and bends to the right, clockwise. At the axis the velocity v points right, the "
       "Coriolis acceleration 2 Omega v points down, at right angles to it, toward the centre of the circle of the "
       "path, and a dashed line of length 1 over kappa, equal to v over 2 Omega, 7.3 centimetres, joins them. "
       "Right: a graph of the accelerations against the distance from the axis, from 0 to 4 centimetres. The "
       "Coriolis acceleration is a level line at 1.08 metres per second squared; the centrifugal acceleration, "
       "Omega squared r, rises from 0 to 0.15.")

W, V, _K, _SK, KAPPA = lab_record()[3]
W, V = round(W, 2), round(V, 2)          # the values of the table: 1.92 rad/s and 0.28 m/s
RHO = 100 / (2 * W / V)                  # cm, the radius 1/kappa
COR = 2 * W * V                          # m/s^2
CF_EDGE = W ** 2 * LAB_WIN               # m/s^2 at the edge of the window
assert (W, V) == (1.92, 0.28) and round(KAPPA, 1) == 13.7 and abs(2 * W / V - 13.7) < 0.05
assert abs(RHO - 7.3) < 0.05 and abs(COR - 1.08) < 0.005 and abs(CF_EDGE - 0.15) < 0.005


@figure("m1-13-marble-coriolis-balance", size=(FULL, 2.6), panels=2, share=False, ratios=(1, 1.15), alt=ALT)
def balance(a, b):
    # (a) to scale in cm
    a.circle((0, 0), 100 * LAB_WIN, color=None, fill=tint("muted", 0.8))
    a.label((0, 0), "\\times", pos="center", size="footnotesize")
    a.arc((0, 0), 5.0, 100, 160, color="ink", width=style.CTRL, arrow="->")
    a.label((5.0 * math.cos(math.radians(130)), 5.0 * math.sin(math.radians(130))), "\\boldsymbol{\\Omega}",
            pos="above left")
    cen = (0.0, -RHO)
    th = math.degrees(math.asin(5.6 / RHO))
    a.arc(cen, RHO, 90 - th, 90 + th, color="accent", width=style.CURVE)
    t = math.radians(90 - th)
    e = (RHO * math.cos(t), -RHO + RHO * math.sin(t))
    a.arrow((e[0] - 0.3 * math.sin(t), e[1] + 0.3 * math.cos(t)), (e[0] + 0.3 * math.sin(t), e[1] - 0.3 * math.cos(t)),
            color="accent", width=style.CURVE)
    a.point(cen, r=1.8)
    a.segment((0, -3.0), cen, color="ink", width=style.CTRL, dash="dashed")
    a.label((0, -RHO / 2 - 1.8), f"1/\\kappa = v/2\\Omega = {RHO:.1f}\\ \\mathrm{{cm}}", pos="right", gap=4)
    a.arrow((0, 0), (3.2, 0), color="ink", width=1.2, label="\\mathbf{v}", pos="above")
    a.arrow((0, 0), (0, -3.0), color="accent", width=1.2)
    a.label((0, -2.2), "2\\Omega v", pos="left", gap=3)
    a.right_angle((0, 0), (1, 0), (0, -1), s=5)
    a.caption = "frame of the turntable"
    # (b) the two accelerations inside the window
    f = Frame(b, (0, 4), (0, 1.2), (0.0, 0.0, 3.6, 2.6))
    f.axes(xlabel="r\\,(\\mathrm{cm})", ylabel="a\\,(\\mathrm{m/s^2})", xticks=[0, 1, 2, 3, 4],
           yticks=[0.4, 0.8, 1.2])
    b.path([f(0, COR), f(4, COR)], color="accent", width=style.CURVE)
    b.label(f(2, COR), "\\text{Coriolis } 2\\Omega v", pos="below", gap=4, color="accent")
    b.path([f(0, 0), f(4, CF_EDGE * 1)], color="ink", width=style.CURVE, dash="dashed")
    b.label(f(2.6, W ** 2 * 0.026), "\\text{centrifugal } \\Omega^2 r", pos="above left", gap=4)
    b.caption = "inside the window"
