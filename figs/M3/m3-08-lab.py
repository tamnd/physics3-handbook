"""M3, Chapter 8, fig:gyr-lab. The set-up of the toy-gyroscope lab, seen from the side, in units of 1 cm, not to
scale for the phones. A toy gyroscope, a rotor in a round cage, rests by one end of its axle on the cup on top of its
tower, with the axle level: the pivot O, the centre of mass C at l = 3.5 cm from O, the weight mg at C, the spin
omega3 along the axle and the slow precession Omega about the vertical through O. One phone on a stand looks down on
it and films the turns of the precession; a second phone on the table beside it records the hum of the rotor."""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

L, RC, RR = 3.5, 2.9, 2.3          # the arm, and the radii of the cage and the rotor
TOWER = 5.5
assert abs(L - 3.5) < 1e-12 and RC < L and RR < RC
ALT = ("A side view of the set-up. A toy gyroscope, a disc spinning inside a round cage, rests by one end of its "
       "level axle on the top of a slim tower standing on a table; the point of support is O. The centre of the "
       "disc, C, is 3.5 centimetres from O, marked l. A red arrow m g points down from C. A curved arrow round the "
       "axle marks the spin omega 3, and a curved arrow round the vertical dashed line through O marks the slow "
       "precession Omega. Above, a phone held face down by the arm of a stand films the gyroscope from above; "
       "dashed lines show its view. On the table to the right a second phone stands upright and records the hum, "
       "shown as small arcs of sound.")


def ellipse(cx, cy, a, b, t0=0.0, t1=360.0, n=73):
    t = np.radians(np.linspace(t0, t1, n))
    return np.stack([cx + a * np.cos(t), cy + b * np.sin(t)], axis=1)


@figure("m3-08-lab", size=(WIDE, 3.0), alt=ALT)
def lab(c):
    y0 = -TOWER
    ph.ground(c, -8.5, 13.5, y0)
    # the tower: a foot, a post and a cup at O
    c.polygon([(-1.6, y0), (1.6, y0), (1.2, y0 + 0.5), (-1.2, y0 + 0.5)], fill="ink!12", color="ink", width=style.CTRL)
    c.polygon([(-0.3, y0 + 0.5), (0.3, y0 + 0.5), (0.3, -0.35), (-0.3, -0.35)], fill="ink!12", color="ink",
              width=style.CTRL)
    c.path([(-0.5, 0.05), (-0.45, -0.35), (0.45, -0.35), (0.5, 0.05)], color="ink", width=style.CTRL)
    # the vertical through O and the precession
    c.path([(0, 0.4), (0, 7.4)], color="muted", width=style.CONSTR, dash="dashed")
    c.path(ellipse(0, 6.2, 1.5, 0.4, 200, 340), color="accent", width=style.VECTOR, arrow="->")
    c.label((1.5 * math.cos(math.radians(340)), 6.2 + 0.4 * math.sin(math.radians(340))), r"\Omega", pos="right",
            color="accent", gap=3)
    # the gyroscope: the cage, the rotor edge on, the axle
    cx = L
    c.path(ellipse(cx, 0, RC, RC), color="ink", width=style.VECTOR)
    c.path(ellipse(cx, 0, RC - 0.25, RC - 0.25), color="ink", width=style.CONSTR)
    c.polygon(ellipse(cx, 0, 0.45, RR), fill="accent!25", color="ink", width=style.CTRL)
    c.path([(0, 0), (cx + RC + 0.6, 0)], color="ink", width=1.4)
    # the spin about the axle
    c.path(ellipse(cx + RC + 1.3, 0, 0.35, 1.0, 80, -80), color="accent", width=style.VECTOR, arrow="->")
    c.label((cx + RC + 1.65, 0), r"\omega_3", pos="right", color="accent", gap=3)
    c.point((0, 0), r=1.8)
    c.label((-0.5, 0.05), "O", pos="left", gap=3)
    c.point((cx, 0), r=1.8)
    c.label((cx - 0.45, 0), "C", pos="below left", gap=2)
    c.path([(cx, -0.1), (cx, -3.9)], color="accent", width=style.VECTOR, arrow="->")
    c.label((cx, -3.6), "mg", pos="right", color="accent", gap=3)
    ph.dimension(c, (0, RC + 0.5), (cx, RC + 0.5), "l")
    c.path([(0, RC + 0.3), (0, RC + 0.7)], color="muted", width=style.CONSTR)
    c.path([(cx, RC + 0.3), (cx, RC + 0.7)], color="muted", width=style.CONSTR)
    # the phone on a stand, face down, above the pivot
    ys = 10.2
    c.polygon([(-8.0, y0), (-6.0, y0), (-6.0, y0 + 0.3), (-8.0, y0 + 0.3)], fill="ink!12", color="ink",
              width=style.CTRL)
    c.path([(-7.0, y0 + 0.3), (-7.0, ys + 0.6), (-1.0, ys + 0.6)], color="ink", width=style.VECTOR)
    c.path([(-1.0, ys + 0.6), (-1.0, ys + 0.3)], color="ink", width=style.CTRL)
    c.polygon([(-1.8, ys), (1.8, ys), (1.8, ys + 0.3), (-1.8, ys + 0.3)], fill="ink!35", color="ink",
              width=style.CTRL)
    for x in (-6.5, 6.5):
        c.path([(0, ys - 0.05), (x, 3.6)], color="muted", width=style.CONSTR, dash="dashed")
    c.text((1.9, ys + 0.15), "phone 1 films from above", pos="right", gap=3)
    # the phone that listens, upright on the table
    px = 11.6
    c.polygon([(px - 0.8, y0), (px + 0.8, y0), (px + 0.8, y0 + 3.2), (px - 0.8, y0 + 3.2)], fill="ink!35",
              color="ink", width=style.CTRL)
    c.polygon([(px - 0.6, y0 + 0.35), (px + 0.6, y0 + 0.35), (px + 0.6, y0 + 2.85), (px - 0.6, y0 + 2.85)],
              fill="white", color="ink", width=style.CONSTR)
    for r in (1.2, 1.8, 2.4):
        c.path(ellipse(7.0, -1.5, r, r, -40, 0, n=17), color="muted", width=style.CTRL)
    c.text((px, y0), "phone 2 records the hum", pos="below", gap=4)
