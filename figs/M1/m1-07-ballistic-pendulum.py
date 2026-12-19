"""M1, Chapter 7, fig:ballistic-pendulum. The two stages of ex:ballistic-pendulum: m = 10.0 g, M = 2.00 kg, h = 5.0 cm,
g = g_n, so V = sqrt(2 g h) = 0.990 m/s and v = (m + M) V / m = 199 m/s. The block hangs on two parallel strings, so it
stays level as it swings. The drawing is not to scale, but the angle of the swing in (c) is the one that lifts the
block by h on strings of 0.30 m: cos(theta) = 1 - h/L, theta = 33.6 degrees."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G = 9.80665
m, M, h = 0.0100, 2.00, 0.050                 # kg, kg, m
V = math.sqrt(2 * G * h)
v = (m + M) / m * V
assert f"{V:.3f}" == "0.990" and f"{v:.0f}" == "199" and f"{m / (m + M):.4f}" == "0.0050"

L_REAL = 0.30                                  # m, the length of the strings (a choice of the drawing)
THETA = math.acos(1 - h / L_REAL)
assert abs(math.degrees(THETA) - 33.6) < 0.05

L = 2.0                                        # the strings in the drawing
BW, BH = 0.9, 0.5                              # the block in the drawing
TOP = 2.6                                      # the ceiling
D = 0.32                                       # half the distance between the strings
SPEED = 0.6                                    # the length of the arrows of v and V

ALT = ("Three drawings of a block that hangs from a ceiling on two strings. (a) A bullet of mass m moves at the speed v "
       "toward the block of mass M, which is at rest. (b) After the collision the bullet is in the block, and the "
       "block and the bullet move together at the speed V. The strings are still vertical. (c) The block has swung "
       "up and to the side and stops at the height h above its first position, with the strings at an angle.")


def pendulum(c, theta, bullet_in=False):
    """The ceiling, the two strings at the angle theta from the vertical, and the block. Returns its Body."""
    ph.ceiling(c, -1.0, max(1.0, D + L * math.sin(theta) + 0.6), TOP)
    s = np.array([math.sin(theta), -math.cos(theta)])
    tops = [np.array([x, TOP]) for x in (-D, D)]
    ends = [p + L * s for p in tops]
    for p, q in zip(tops, ends):
        ph.rope(c, [p, q])
    ctr = (ends[0] + ends[1]) / 2 + (0, -BH / 2)
    blk = ph.block(c, ctr, BW, BH, label="M" if not bullet_in else None)
    if bullet_in:
        c.polygon([ctr + (-BW / 2, -0.04), ctr + (-BW / 2 + 0.16, -0.04), ctr + (-BW / 2 + 0.16, 0.04),
                   ctr + (-BW / 2, 0.04)], fill="accent", color="accent", width=style.CTRL)
        c.label(ctr + (0.1, 0), "M + m", pos="center")
    return blk


@figure("m1-07-ballistic-pendulum", size=(FULL, 2.3), panels=3, ratios=(1.25, 1.0, 1.3), alt=ALT)
def ballistic(a, b, c):
    # (a) the bullet flies toward the block at rest
    blk = pendulum(a, 0.0)
    y = blk.center[1]
    xb = -BW / 2 - 1.15
    a.polygon([(xb - 0.12, y - 0.04), (xb + 0.08, y - 0.04), (xb + 0.12, y), (xb + 0.08, y + 0.04),
               (xb - 0.12, y + 0.04)], fill="accent", color="accent", width=style.CTRL)
    a.label((xb, y), "m", pos="below", gap=3)
    a.arrow((xb + 0.2, y), (xb + 0.2 + SPEED, y), color="accent", width=style.CURVE, label="v", pos="above")
    # (b) after the collision: the strings are still vertical, the block moves at V
    blk = pendulum(b, 0.0, bullet_in=True)
    p = blk.side("right") + (0.1, 0)
    b.arrow(p, p + (SPEED, 0), color="accent", width=style.CURVE, label="V", pos="above")
    # (c) the top of the swing: at rest, h above the first position
    blk0_ctr = np.array([0.0, TOP - L - BH / 2])
    c.polygon([blk0_ctr + (sx * BW / 2, sy * BH / 2) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))],
              color="muted", width=style.CTRL, dash="dashed")
    blk = pendulum(c, THETA, bullet_in=True)
    rise = blk.center[1] - blk0_ctr[1]
    assert abs(rise / L - h / L_REAL) < 1e-12
    xr = blk.center[0] + BW / 2 + 0.25
    y0, y1 = blk0_ctr[1] - BH / 2, blk.center[1] - BH / 2
    c.segment((BW / 2 + 0.05, y0), (xr + 0.1, y0), color="muted", width=style.CONSTR)
    c.segment((blk.center[0] + BW / 2 + 0.05, y1), (xr + 0.1, y1), color="muted", width=style.CONSTR)
    ph.dimension(c, (xr, y1), (xr, y0), "h", ext=False)
