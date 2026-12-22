"""T1, Chapter 1, fig:tem-not-speed. Temperature does not depend on the motion of the gas as a whole.

Seven molecules of a gas in a box, at the same places in both panels. (a) The box at rest (V = 0 above it): each
molecule has a random velocity (accent arrows), and the seven velocities add up to zero. (b) The same box moving to
the right with the velocity V (grey arrow above the box): each molecule has its random velocity of (a) plus V.
Asserted: the random velocities sum to zero, so their mean is zero and the mean velocity in (b) is V; every arrow
stays inside the box.
"""

from phb.figlib import FULL, figure, style

POS = [(0.35, 0.3), (0.95, 1.0), (1.6, 0.55), (2.15, 1.2), (0.45, 1.4), (1.4, 1.5), (2.3, 0.4)]
VEL = [(0.35, 0.2), (-0.3, 0.25), (0.15, -0.35), (-0.25, -0.2), (0.3, -0.1), (-0.1, 0.3), (-0.15, -0.1)]
V = 0.45                          # the velocity of the box, in the units of the arrows
W, H = 3.0, 2.0                   # the inside of the box
assert abs(sum(v[0] for v in VEL)) < 1e-9 and abs(sum(v[1] for v in VEL)) < 1e-9
assert all(0.1 < px + ux + vx < W - 0.1 and 0.1 < py + uy < H - 0.1
           for (px, py), (ux, uy) in zip(POS, VEL) for vx in (0.0, V))

ALT = ("Two drawings of the same box with seven molecules of gas, each with an arrow for its velocity. (a) The box at "
       "rest: the arrows point every way, and their mean is zero. (b) The box moves to the right, shown by a grey "
       "arrow above it: each arrow is the arrow of (a) with the same rightward velocity added, so all of them lean "
       "to the right.")


def box(c):
    c.path([(0, 0), (W, 0), (W, H), (0, H)], color="ink", width=style.CURVE, closed=True)


def molecules(c, vx):
    for (px, py), (ux, uy) in zip(POS, VEL):
        c.arrow((px, py), (px + ux + vx, py + uy), color="accent", width=style.VECTOR)
        c.point((px, py), color="ink", r=2.2)


@figure("t1-01-not-speed", size=(FULL, 2.0), panels=2, alt=ALT)
def not_speed(a, b):
    box(a)
    molecules(a, 0.0)
    a.label((W / 2, H + 0.25), "V = 0", pos="center", color="muted")
    a.caption = "at rest"

    box(b)
    molecules(b, V)
    b.arrow((W / 2 - 0.45, H + 0.25), (W / 2 + 0.45, H + 0.25), color="muted", width=style.CURVE)
    b.label((W / 2 + 0.45, H + 0.25), "V", pos="right", color="muted")
    b.caption = "moving to the right"
