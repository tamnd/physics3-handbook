"""B1, Chapter 2, fig:jmp-exr-leg-angle, for exr:jmp-faster-run. One contact of the runner of the exercise, drawn to
scale: legs of L_0 = 0.90 m, a speed of 7.0 m/s and a contact time of 0.16 s, so the hip moves 1.12 m while the
foot stays still. The leg is drawn at touch-down, in the middle of the contact and at take-off. The hip drops by the
Delta y of eq:jmp-drop, found from the two times of the exercise with the half-sine force of eq:jmp-fmax. The dashed
arc has the rest length L_0 about the foot. The asserts check the angle at touch-down, the drop and the shortening
of the leg that the solution prints."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

G, M, L0, V, TC, TA = 9.81, 70.0, 0.90, 7.0, 0.16, 0.14
F = math.pi / 2 * M * G * (1 + TA / TC)
DY = F * TC ** 2 / (M * math.pi ** 2) - G * TC ** 2 / 8
HALF = V * TC / 2
Y0 = math.sqrt(L0 ** 2 - HALF ** 2)          # the height of the hip at touch-down
DL = L0 - Y0 + DY
THETA = math.degrees(math.asin(HALF / L0))
assert abs(THETA - 38.5) < 0.05 and abs(DY - 0.0436) < 5e-5 and abs(DL - 0.239) < 5e-4
assert abs(F / DY - 46.4e3) < 50 and abs(F / DL - 8.46e3) < 5


def hip(x):
    """The path of the hip: down by DY in the middle, on a cosine, for the drawing."""
    return Y0 - DY * math.cos(math.pi * x / (2 * HALF)) ** 2


ALT = ("A drawing to scale of one contact of a runner, seen from the side, with the ground at the bottom. The foot "
       "is a point on the ground. Three straight legs go from the foot to the hip: one leaning back at touch-down, "
       "one upright in the middle of the contact and one leaning forward at take-off. The angle between the leg at "
       "touch-down and the vertical through the foot is marked theta 0. A curve through the three hip points dips "
       "a little in the middle. A dashed arc about the foot passes through the hip at touch-down and at take-off and "
       "lies above the upright leg; the gap between the arc and the top of the upright leg is marked Delta L. A "
       "dimension line above the hips marks the distance v t c between touch-down and take-off.")


@figure("b1-02-exr-leg-angle", size=(3.2, 2.2), alt=ALT)
def leg_angle(c):
    ph.ground(c, -0.8, 0.8)
    a0 = math.pi / 2 + math.radians(THETA)
    arc = [(L0 * math.cos(a0 - k * 2 * math.radians(THETA) / 60), L0 * math.sin(a0 - k * 2 * math.radians(THETA) / 60))
           for k in range(61)]
    c.curve(arc, color="muted", dash="dashed")
    c.curve([(x, hip(x)) for x in [-HALF + 2 * HALF * k / 80 for k in range(81)]], color="muted")
    for x in (-HALF, 0.0, HALF):
        c.segment((0, 0), (x, hip(x)), color="accent", width=1.6)
        c.point((x, hip(x)), color="accent", r=2.4)
    c.point((0, 0), color="ink", r=2.0)
    c.segment((0, 0), (0, L0 + 0.05), color="muted", dash="dotted")
    c.angle((0, 0), (0, 1), (-HALF, Y0), label="\\theta_0", r=22.0)
    ph.dimension(c, (0.03, Y0 - DY), (0.03, L0), "\\Delta L")
    ph.dimension(c, (-HALF, L0 + 0.12), (HALF, L0 + 0.12), "v t_\\mathrm{c}")
    c.text((-HALF, Y0), "touch-down", pos="left")
    c.text((HALF, Y0), "take-off", pos="right")
