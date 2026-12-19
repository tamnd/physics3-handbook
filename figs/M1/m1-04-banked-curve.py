"""M1, Chapter 4, fig:banked-curve. A car of 1200 kg on a curve banked at 10 degrees with the radius 200 m, seen from
behind with the centre of the curve to the left, at three speeds.

The forces on the car are the weight, the normal force at right angles to the bank and the static friction along
the bank. Along the horizontal toward the centre and the vertical, Newton's second law gives
  F_N = m (g cos(theta) + (v^2/r) sin(theta)),   F_f = m ((v^2/r) cos(theta) - g sin(theta)),
with F_f positive down the bank. The design speed is v_d = sqrt(g r tan(theta)) = 18.6 m/s, where F_f = 0.
(a) v = 10 m/s: F_f = -1450 N, up the bank. (b) v = v_d: no friction. (c) v = 25 m/s: F_f = +1650 N, down the bank.
The weight and the normal force are to scale, 1 unit of the drawing for 6000 N; the friction is drawn at twice
that scale, so that its small size can be seen.
"""

import math

from _m1_04 import BODY, FRICTION, G, NORMAL, WEIGHT, add, block_on, force, ground, mul, polar, rot, slope_line

from phb.figlib import FULL, figure, style

M, R, TH = 1200.0, 200.0, 10.0
S = 1 / 6000.0
VD = math.sqrt(G * R * math.tan(math.radians(TH)))


def forces(v):
    c, s = math.cos(math.radians(TH)), math.sin(math.radians(TH))
    a = v * v / R
    return M * (G * c + a * s), M * (a * c - G * s)


assert abs(VD - 18.60) < 0.005
assert abs(forces(10)[1] + 1453.3) < 0.1 and abs(forces(10)[0] - 11697) < 1
assert abs(forces(VD)[1]) < 1e-6
assert abs(forces(25)[1] - 1648.8) < 0.1 and abs(forces(25)[0] - 12244) < 1

ALT = ("Three drawings of a car on a road banked at 10 degrees, seen from behind, with the centre of the curve to the "
       "left. In each, the weight points down and the normal force points away from the road at right angles to it. "
       "At 10 metres per second the friction points up the bank. At the design speed, 18.6 metres per second, there "
       "is no friction. At 25 metres per second the friction points down the bank.")

CASES = ((10.0, "v = 10\\,\\mathrm{m/s}"), (VD, "v = 18.6\\,\\mathrm{m/s}"), (25.0, "v = 25\\,\\mathrm{m/s}"))


@figure("m1-04-banked-curve", size=(FULL, 2.5), panels=3, share=False, alt=ALT)
def banked(*panels):
    u = polar(1, TH)
    n = rot(u, 90)
    for c, (v, title) in zip(panels, CASES):
        p0 = (-1.6, -0.3)
        slope_line(c, p0, 3.2, TH)
        foot = add(p0, mul(1.6, u))
        centre = block_on(c, foot, 1.0, 0.45, TH)
        FN, f = forces(v)
        force(c, centre, (0, -M * G * S), "\\mathbf{F}_g", color=WEIGHT, pos="right")
        force(c, centre, mul(FN * S, n), "\\mathbf{F}_N", color=NORMAL, pos="right")
        if abs(f) > 1:
            force(c, add(foot, mul(0.5 * math.copysign(1, -f), u)), mul(-f * S * 2, u), "\\mathbf{F}_{f,s}",
                  color=FRICTION, pos="below right" if f < 0 else "above left")
        c.label((0, 2.55), title, pos="center")
        c.arrow((-0.4, -2.0), (-1.4, -2.0), color="muted", width=style.CTRL)
        c.text((-0.9, -2.0), "to the centre", pos="below", size="footnotesize", color="muted")
