"""T1, Chapter 6, fig:eng-four-strokes. The four strokes of a petrol engine, in cross-section and not to scale.

Each panel shows the cylinder with its head, the inlet valve on the left and the outlet valve on the right, the spark
plug in the middle, the piston, the connecting rod and the crank. The piston sits where the crank puts it: with the
crank of radius RC at the angle phi from the top, clockwise, and a rod of length LR, the pin of the piston is at
RC cos(phi) + sqrt(LR^2 - RC^2 sin^2(phi)) above the axle. The angles are 100 degrees in the intake stroke (piston
going down, inlet open), 260 in the compression stroke (going up, both closed), 40 in the power stroke (just past
the top, going down, the spark) and 300 in the exhaust stroke (going up, outlet open). Asserted: the piston stays
below the head at the top of its stroke and inside the cylinder at the bottom.
"""

import math

from _t1_06 import METAL, rect

from phb.figlib import FULL, figure, style, tint

RC, LR, AXLE = 0.25, 0.9, 0.3
HEAD, BASE, HALF = 1.75, 0.82, 0.4
PH = 0.22            # the height of the piston


def pin(phi):
    a = math.radians(phi)
    up = AXLE + RC * math.cos(a) + math.sqrt(LR ** 2 - (RC * math.sin(a)) ** 2)
    return (RC * math.sin(a), AXLE + RC * math.cos(a)), up


assert pin(0)[1] + PH / 2 < HEAD - 0.1 and pin(180)[1] - PH / 2 > BASE

STROKES = [("intake", 100, "down", "in", tint("muted", 0.85)), ("compression", 260, "up", "", tint("muted", 0.7)),
           ("power", 40, "down", "", tint("accent", 0.7)), ("exhaust", 300, "up", "out", tint("muted", 0.6))]

ALT = ("Four drawings of one cylinder of a petrol engine, side by side. Each shows the cylinder head with an inlet "
       "valve on the left, an outlet valve on the right and a spark plug in the middle, and below them the piston, "
       "its rod and the crank. (a) Intake: the piston moves down, the inlet valve is open and the fresh mixture "
       "flows in. (b) Compression: the piston moves up with both valves closed. (c) Power: a spark at the plug, the "
       "hot gas fills the cylinder and pushes the piston down. (d) Exhaust: the piston moves up and pushes the burnt "
       "gas out through the open outlet valve.")


def valve(c, x, open_):
    y = HEAD - (0.07 if open_ else 0.0)
    c.path([(x, y), (x, HEAD + 0.42)], color="ink", width=style.VECTOR)
    rect(c, x - 0.09, y - 0.03, x + 0.09, y, "ink", width=style.CTRL)


def stroke(c, name, phi, way, flow, gas):
    (px, py), yp = pin(phi)
    top = yp + PH / 2
    # the gas above the piston, the walls and the head with its two ports
    c.polygon([(-HALF, top), (HALF, top), (HALF, HEAD), (-HALF, HEAD)], fill=gas, color=None)
    c.path([(-HALF, BASE), (-HALF, HEAD), (-0.31, HEAD), (-0.31, HEAD + 0.35)], color="ink", width=style.CURVE)
    c.path([(HALF, BASE), (HALF, HEAD), (0.31, HEAD), (0.31, HEAD + 0.35)], color="ink", width=style.CURVE)
    c.path([(-0.11, HEAD + 0.35), (-0.11, HEAD), (0.11, HEAD), (0.11, HEAD + 0.35)], color="ink", width=style.CURVE)
    valve(c, -0.21, flow == "in")
    valve(c, 0.21, flow == "out")
    # the spark plug
    rect(c, -0.035, HEAD, 0.035, HEAD + 0.3, METAL, width=style.CTRL)
    c.path([(0, HEAD), (0, HEAD - 0.06)], color="ink", width=style.VECTOR)
    if name == "power":
        for a in range(0, 360, 45):
            u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
            c.path([(0.04 * u[0], HEAD - 0.12 + 0.04 * u[1]), (0.09 * u[0], HEAD - 0.12 + 0.09 * u[1])],
                   color="accent", width=style.VECTOR)
    # the piston, the rod and the crank
    rect(c, -HALF + 0.015, yp - PH / 2, HALF - 0.015, top, METAL)
    c.path([(0, yp), (px, py)], color="ink", width=1.6)
    c.circle((0, AXLE), RC, color="muted", width=style.CTRL)
    c.path([(0, AXLE), (px, py)], color="ink", width=1.6)
    c.point((0, AXLE), r=1.6)
    c.point((0, yp), r=1.3, color="white")
    # which way the piston moves, and the flow through an open valve
    s = -1 if way == "down" else 1
    c.arrow((0.6, yp - s * 0.17), (0.6, yp + s * 0.17), color="ink", width=style.CURVE)
    if flow == "in":
        c.arrow((-0.21, HEAD - 0.12), (-0.21, HEAD - 0.32), color="ink", width=style.VECTOR)
        c.text((-0.31, HEAD + 0.35), "inlet", pos="above left", gap=2)
        c.text((0.31, HEAD + 0.35), "outlet", pos="above right", gap=2)
    if flow == "out":
        c.arrow((0.21, HEAD - 0.32), (0.21, HEAD - 0.12), color="ink", width=style.VECTOR)
    if name == "power":
        c.text((0.11, HEAD + 0.3), "spark", pos="above right", gap=2)
    c.caption = name


@figure("t1-06-four-strokes", size=(FULL, 2.4), panels=4, alt=ALT)
def four_strokes(a, b, c, d):
    for cv, s in zip((a, b, c, d), STROKES):
        stroke(cv, *s)
