"""M1, Chapter 11, fig:newtons-cannon. Newton's cannon on a very high mountain, as in his System of the World: the
paths for launch speeds 0.6, 0.8, 1, 1.1 and 1.5 times the speed of a circular orbit at the top, computed with the
inverse-square law (velocity Verlet, in units with GM = 1 and R = 1). The mountain top is at 1.25 R, far higher than
any real mountain, so that the paths are easy to see. Slow shots fall back; at the circular speed the ball goes round;
faster, the path is an ellipse; above sqrt 2 times the circular speed the ball escapes."""

import math

from _m1_11 import earth, kepler_path

from phb.figlib import WIDE, figure, style, tint

R0 = 1.25
VC = math.sqrt(1.0 / R0)
SPEEDS = [0.6, 0.8, 1.0, 1.1, 1.5]
PATHS = {k: kepler_path(R0, k * VC, R=1.0, tmax=60.0, dt=2e-3, stop=5.0) for k in SPEEDS}
# the circle closes on itself
end = PATHS[1.0][-1]
assert abs(math.hypot(*end) - R0) < 1e-3
assert max(math.hypot(*p) for p in PATHS[1.5]) > 4.9          # escapes
assert all(abs(math.hypot(*PATHS[k][-1]) - 1.0) < 1e-6 for k in (0.6, 0.8))   # hit the ground
# the far point of the ellipse: r_far / r0 = v^2 / (2 - v^2) with v in units of the circular speed
assert abs(max(math.hypot(*p) for p in PATHS[1.1]) - R0 * 1.21 / 0.79) < 1e-3

ALT = ("The Earth with a very tall mountain on top, and a cannon on its peak that fires horizontally. Five paths "
       "start at the peak. At 0.6 and 0.8 times the circular speed the ball curves down and hits the ground. At the "
       "circular speed the path is a circle around the Earth. At 1.1 times it is an ellipse that goes far out and "
       "comes back. At 1.5 times the ball does not come back.")


@figure("m1-11-newtons-cannon", size=(WIDE, 2.9), alt=ALT)
def cannon(c):
    c.view(-2.6, 3.2, -2.2, 1.9)
    earth(c, (0, 0), 1.0)
    c.polygon([(-0.18, 0.984), (0, R0), (0.18, 0.984)], fill=tint("muted", 0.6), color="ink", width=style.VECTOR)
    for k in SPEEDS:
        pts = [p for p in PATHS[k] if -2.6 <= p[0] <= 3.2 and -2.2 <= p[1] <= 1.9]
        c.curve(pts if k != 1.5 else pts, color="accent" if k in (1.0, 1.5) else "ink",
                width=style.CURVE if k in (1.0, 1.5) else style.VECTOR, dash="solid" if k != 1.1 else "dashed")
    labels = {0.6: (PATHS[0.6][-1], "below left"), 0.8: (PATHS[0.8][-1], "below left"),
              1.0: ((-0.884, -0.884), "below left"), 1.1: ((-1.62, -0.6), "left"), 1.5: ((2.3, 1.2), "below left")}
    for k, (p, pos) in labels.items():
        c.label(p, rf"{k:g}\,v_\text{{c}}" if k != 1.0 else r"v_\text{c}", pos=pos, size="small")
    c.text((0, R0), "mountain", pos="above", size="small", gap=4)
