"""M1, Chapter 11, fig:escape-directions. The escape speed does not depend on the direction. (a) Three bodies leave the
ground of a planet of radius R at the escape speed sqrt(2GM/R): straight up, at 45 degrees from the vertical and
sideways. Their paths, from velocity Verlet in the field -GM r/|r|^3 (units GM = R = 1, steps of 1e-4), differ: a
straight line and two parabolas about the centre. (b) The speed on each path against the distance from the centre:
all three lie on v = v_esc(R) sqrt(R/r), because the energy E = mv^2/2 - GMm/r is zero for each (eq:energy-gravity).
For the Earth, v_esc = sqrt(2 GM_E/R) = 11.2 km/s (ex:escape-earth-moon)."""

import math

from _m1_11 import GM_E, R_MEAN, Frame, earth

from phb.figlib import FULL, figure, style

assert round(math.sqrt(2 * GM_E / R_MEAN) / 1e3, 1) == 11.2

VESC = math.sqrt(2.0)                        # the escape speed from R = 1 with GM = 1
ANGLES = (0, 45, 90)                         # degrees from the vertical
RMAX = 3.0
SAMPLES = (1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0)


def fly(angle, dt=1e-4):
    """The path from (0, 1) with the speed VESC at `angle` degrees from the vertical, out to r = RMAX: the points of
    the path, and the speed at each radius of SAMPLES (by linear interpolation between steps)."""
    a = math.radians(angle)
    x, y, vx, vy = 0.0, 1.0, VESC * math.sin(a), VESC * math.cos(a)
    acc = lambda x, y: (-x / math.hypot(x, y) ** 3, -y / math.hypot(x, y) ** 3)
    ax, ay = acc(x, y)
    pts, speeds, k = [(x, y)], {}, 0
    r_old, v_old = 1.0, VESC
    while k < len(SAMPLES):
        vx += 0.5 * dt * ax
        vy += 0.5 * dt * ay
        x += dt * vx
        y += dt * vy
        ax, ay = acc(x, y)
        vx += 0.5 * dt * ax
        vy += 0.5 * dt * ay
        r, v = math.hypot(x, y), math.hypot(vx, vy)
        assert r > r_old                       # the body never comes back
        while k < len(SAMPLES) and r >= SAMPLES[k]:
            s = (SAMPLES[k] - r_old) / (r - r_old)
            speeds[SAMPLES[k]] = v_old + s * (v - v_old)
            k += 1
        r_old, v_old = r, v
        if len(pts) == 0 or math.dist(pts[-1], (x, y)) > 0.01:
            pts.append((x, y))
    pts.append((x, y))
    return pts, speeds


RUNS = {a: fly(a) for a in ANGLES}
for a in ANGLES:
    for r, v in RUNS[a][1].items():
        assert abs(v / VESC - math.sqrt(1 / r)) < 1e-4, (a, r, v)
assert round(RUNS[0][1][3.0] / VESC, 3) == 0.577

ALT = ("(a) A planet as a disc of radius R, and three paths that start at the top of it with the escape speed: one "
       "straight up, one at 45 degrees from the vertical and one sideways. The path straight up is a straight line; "
       "the other two curve to the right and away from the planet. None comes back. (b) A graph of the speed, in "
       "units of the escape speed at the ground, against the distance from the centre, from R to 3 R. The speeds on "
       "the three paths lie on one curve, the square root of R over r, which falls to 0.577 at 3 R.")


@figure("m1-11-escape-directions", size=(FULL, 2.5), panels=2, ratios=(0.95, 1.05), share=False, alt=ALT)
def escape(a, b):
    earth(a, (0, 0), 1.0)
    a.text((0, -0.15), "planet", pos="center", size="small")
    L = (0.0, 1.0)
    for ang in ANGLES:
        pts = RUNS[ang][0]
        a.curve(pts, color="accent")
        t = math.radians(ang)
        a.arrow(L, (0.55 * math.sin(t), 1 + 0.55 * math.cos(t)), color="ink", width=style.VECTOR)
    a.angle(L, (math.sin(math.pi / 4), 1 + math.cos(math.pi / 4)), (0, 2), label=r"45^\circ", r=16)
    a.point(L, color="ink", r=2.2)
    a.text(RUNS[0][0][-1], "up", pos="right", size="small", gap=4)
    a.text(RUNS[90][0][-1], "sideways", pos="below", size="small", gap=4)
    a.label((-0.05, 1.3), r"v_\text{esc}", pos="left", gap=3)
    a.label((0, 0.5), "R", pos="right", gap=3)
    a.helper((0, 0), (0, 1))
    F = Frame(b, (1, 3.2), (0, 1.05), (0, 0, 2.9, 1.9))
    F.axes(xlabel=r"r/R", ylabel=r"v/v_\text{esc}(R)", xticks=[1, 1.5, 2, 2.5, 3], yticks=[0, 0.25, 0.5, 0.75, 1],
           over=0.2)
    b.curve(F.fn(lambda r: math.sqrt(1 / r), 1, 3.1), color="accent")
    b.label(F(2.3, math.sqrt(1 / 2.3)), r"\sqrt{R/r}", pos="above right", color="accent", gap=4)
    for ang, rad, hollow in ((0, 4.2, True), (45, 3.0, True), (90, 1.6, False)):
        for r, v in RUNS[ang][1].items():
            b.point(F(r, v / VESC), color="ink", r=rad, hollow=hollow)
