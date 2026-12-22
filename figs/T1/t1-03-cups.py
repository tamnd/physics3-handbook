"""T1, Chapter 3, fig:hwk-cups. A heated cup and a stirred cup of tea reach the same state.

Each cup holds 0.25 kg of tea at 20 °C. (a) A hot plate gives it 1.05 kJ of heat. (b) A stirrer does 1.05 kJ of work
on it. With the specific heat of water 4186 J/(kg K), each warms by 1.05 kJ / (0.25 kg x 4186 J/(kg K)) = 1.0 K, to
21 °C. Asserted: the energy for 1 K and the final temperature.
"""

import math

from phb.figlib import FULL, figure, style, tint

C = 4186.0
M = 0.25
E = 1.05e3
assert round(M * C) == 1046 and round(20 + E / (M * C), 1) == 21.0

ALT = ("A sketch in two panels. Each shows a cup of tea that starts at 20 degrees Celsius and ends at 21 degrees "
       "Celsius. (a) The cup stands on a hot plate, and an arrow labelled Q equals 1.05 kilojoules goes up into it. "
       "(b) A motor above the cup turns a stirrer in the tea, and a curved arrow labelled W equals 1.05 kilojoules "
       "shows the turning. The two cups end in the same state.")

CUP = [(0.75, 0.4), (1.65, 0.4), (1.8, 1.7), (0.6, 1.7)]
TEA = [(0.79, 0.45), (1.61, 0.45), (1.71, 1.35), (0.69, 1.35)]


def cup(c):
    c.polygon(CUP, fill="white", color="ink", width=style.CURVE)
    c.polygon(TEA, fill=tint("accent", 0.7), color=tint("accent", 0.7), width=style.CTRL)
    # the handle starts and ends on the wall of the cup
    wall = lambda y: CUP[1][0] + (CUP[2][0] - CUP[1][0]) * (y - CUP[1][1]) / (CUP[2][1] - CUP[1][1])
    arc = [(1.8 + 0.25 * math.cos(math.radians(t)), 1.1 + 0.25 * math.sin(math.radians(t))) for t in range(80, -81, -5)]
    c.path([(wall(arc[0][1]), arc[0][1])] + arc + [(wall(arc[-1][1]), arc[-1][1])], color="ink", width=style.CURVE)
    # the same frame in both panels, so that the cups have the same size
    c.point((0.0, -0.05), color="white", r=0.1)
    c.point((3.6, 2.85), color="white", r=0.1)


def temperatures(c):
    c.label((2.15, 1.25), r"20\,^\circ\mathrm{C} \to 21\,^\circ\mathrm{C}", pos="right")


@figure("t1-03-cups", size=(FULL, 2.4), panels=2, alt=ALT)
def cups(a, b):
    # (a) heated: a hot plate under the cup
    a.polygon([(0.45, 0.1), (1.95, 0.1), (1.95, 0.38), (0.45, 0.38)], fill=tint("accent", 0.35), color="ink",
              width=style.VECTOR)
    cup(a)
    temperatures(a)
    a.arrow((1.2, 0.0), (1.2, 0.85), color="ink", width=style.CURVE)
    a.label((2.15, 0.6), r"Q = 1.05\ \mathrm{kJ}", pos="right")
    a.caption = "heated"
    # (b) stirred: a motor turns a paddle in the tea
    b.path([(0.3, 0.4), (2.1, 0.4)], color="ink", width=style.VECTOR)
    cup(b)
    temperatures(b)
    b.polygon([(0.95, 2.35), (1.45, 2.35), (1.45, 2.8), (0.95, 2.8)], fill=tint("muted", 0.55), color="ink",
              width=style.VECTOR)
    b.path([(1.2, 2.35), (1.2, 0.75)], color="ink", width=style.CURVE)
    b.polygon([(0.95, 0.6), (1.45, 0.6), (1.45, 0.78), (0.95, 0.78)], fill=tint("muted", 0.55), color="ink",
              width=style.CTRL)
    turn = [(1.2 + 0.38 * math.cos(t), 2.0 + 0.11 * math.sin(t)) for t in
            (math.radians(d) for d in range(200, 341, 10))]
    b.path(turn, color="ink", width=style.CURVE, arrow="->")
    b.label((2.15, 0.6), r"W = 1.05\ \mathrm{kJ}", pos="right")
    b.caption = "stirred"
