"""T1, Chapter 4, fig:cal-lab-setup. The kit of part 1 of lab:cal-kettle, not to scale.

An electric kettle on its base is plugged into a plug-in energy meter in the wall socket, so that the meter counts the
energy that the kettle draws. A DS18B20 probe on a cable to an Arduino reaches through the open lid into the water. A
kitchen scale weighs the kettle with and without the water. A drawing, with no numbers to assert.
"""

from phb.figlib import WIDE, figure, style, tint

ALT = ("A drawing of the kit. On the left, a box on the wall, the energy meter, with a display; the kettle's cable "
       "runs from it to the base of the kettle. The kettle stands on its base and holds water up to about two thirds "
       "of its height. A thin probe goes down through the open lid into the water, and its cable leads to a small "
       "board, the Arduino. On the right stands a kitchen scale.")


def kx(y, side):
    """The x of the wall of the kettle at height y, for side -1 (left) or +1 (right)."""
    return 1.8 + side * (0.5 - 0.12 * (y - 0.15) / 1.3)


@figure("t1-04-lab-setup", size=(WIDE, 2.3), alt=ALT)
def lab_setup(c):
    # the wall and the meter
    c.path([(0, -0.05), (0, 2.3)], color="ink", width=style.CURVE)
    c.rounded_rect(0.02, 1.15, 0.72, 1.95, 0.08, color="ink", width=style.VECTOR, fill=tint("muted", 0.8))
    c.polygon([(0.14, 1.55), (0.6, 1.55), (0.6, 1.8), (0.14, 1.8)], fill="white", color="ink", width=style.CONSTR)
    c.text((0.37, 1.95), "energy meter", pos="above", gap=4)
    # the cable to the base, and the base
    c.path([(0.37, 1.15), (0.45, 0.55), (0.9, 0.12), (1.2, 0.08)], color="ink", width=style.VECTOR, smooth=True)
    c.polygon([(1.2, 0.0), (2.4, 0.0), (2.4, 0.15), (1.2, 0.15)], fill=tint("muted", 0.6), color="ink",
              width=style.VECTOR)
    # the kettle, its water, spout and handle
    ys = (0.15, 1.45)
    c.polygon([(kx(0.9, -1), 0.9), (kx(0.9, 1), 0.9), (kx(0.17, 1) - 0.02, 0.17), (kx(0.17, -1) + 0.02, 0.17)],
              fill=tint("accent", 0.85), color=None)
    c.polygon([(kx(ys[0], -1), ys[0]), (kx(ys[0], 1), ys[0]), (kx(ys[1], 1), ys[1]), (kx(ys[1], -1), ys[1])],
              color="ink", width=style.CURVE)
    c.path([(kx(1.1, -1), 1.1), (1.05, 1.5), (1.0, 1.52)], color="ink", width=style.CURVE)
    c.path([(kx(1.25, -1), 1.25), (1.12, 1.56)], color="ink", width=style.CURVE)
    c.path([(kx(0.45, 1), 0.45), (2.55, 0.6), (2.6, 1.2), (kx(1.35, 1), 1.35)], color="ink", width=style.CURVE,
           smooth=True)
    c.path([(kx(1.45, -1), 1.45), (1.55, 1.7)], color="ink", width=style.VECTOR)
    # the probe and the Arduino
    c.path([(1.95, 2.05), (1.95, 0.45)], color="ink", width=2.2)
    c.path([(1.95, 2.05), (2.2, 2.2), (2.75, 2.2)], color="ink", width=style.VECTOR, smooth=True)
    c.rounded_rect(2.75, 2.0, 3.45, 2.4, 0.05, color="ink", width=style.VECTOR, fill=tint("accent", 0.7))
    c.text((3.1, 2.0), "Arduino", pos="below", gap=4)
    c.text((1.95, 0.6), "probe", pos="right", gap=4)
    c.text((1.8, 0.65), "water", pos="left", gap=4)
    c.text((1.8, 0.0), "kettle", pos="below", gap=4)
    # the scale
    c.polygon([(2.9, 0.0), (3.8, 0.0), (3.8, 0.2), (2.9, 0.2)], fill=tint("muted", 0.8), color="ink",
              width=style.VECTOR)
    c.polygon([(2.95, 0.2), (3.75, 0.2), (3.75, 0.26), (2.95, 0.26)], color="ink", width=style.VECTOR)
    c.polygon([(3.2, 0.05), (3.5, 0.05), (3.5, 0.15), (3.2, 0.15)], fill="white", color="ink", width=style.CONSTR)
    c.text((3.35, 0.26), "scale", pos="above", gap=4)
