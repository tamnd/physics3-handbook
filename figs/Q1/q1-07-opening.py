"""Q1, Chapter 7, fig:dcy-opening. Tracks of alpha particles from a point source of radon and its products, as a
cloud chamber shows them, drawn to scale in cm: 24 straight tracks in a fan, eight each of the three ranges in air
that Rutherford and Royds (1909) gave, 4.3 cm, 4.8 cm and 7 cm. In equilibrium the three emitters have the same
activity, so the three lengths are equally common. The directions and the order of the lengths come from a
generator with a fixed seed; the picture is a sketch, not a photograph."""

import math
import random

from phb.figlib import FULL, figure, style

ALT = ("A dark rectangle with many thin white straight tracks that start at a small dot on the left and spread out to "
       "the right in a fan. The tracks come in three lengths, marked 4.3 cm, 4.8 cm and 7.0 cm by arcs centred on the "
       "dot. A scale bar at the bottom is labelled 1 cm.")

RANGES = (4.3, 4.8, 7.0)                 # cm, the ranges in air of rutherford1909
N_TRACK, FAN = 24, 22.0                  # tracks, half-angle of the fan in degrees
RNG = random.Random(1909)
LENGTHS = [RANGES[i % 3] for i in range(N_TRACK)]
RNG.shuffle(LENGTHS)
ANGLES = [-FAN + 2 * FAN * (i + 0.5) / N_TRACK + RNG.uniform(-0.8, 0.8) for i in range(N_TRACK)]
assert sorted(set(LENGTHS)) == [4.3, 4.8, 7.0] and all(LENGTHS.count(r) == 8 for r in RANGES)


@figure("q1-07-opening", size=(FULL, 2.6), alt=ALT)
def opening(c):
    c.region([(-0.7, -4.0), (8.6, -4.0), (8.6, 4.0), (-0.7, 4.0)], color="ink", k=0.08)
    for a, r in zip(ANGLES, LENGTHS, strict=True):
        t = math.radians(a)
        c.segment((0, 0), (r * math.cos(t), r * math.sin(t)), color="white", width=style.CTRL)
    c.point((0, 0), color="white", r=2.6)
    for r, a, pos in ((4.3, -27, "below"), (4.8, 27, "above"), (7.0, 27, "above")):
        c.arc((0, 0), r, -27, 27, color="light", width=style.CTRL, dash="dashed")
        t = math.radians(a)
        c.label((r * math.cos(t), r * math.sin(t)), rf"{r:.1f}\ \mathrm{{cm}}", pos=pos, color="white")
    c.segment((7.3, -3.4), (8.3, -3.4), color="white", width=style.VECTOR)
    for x in (7.3, 8.3):
        c.tick((x, -3.4), (0, 1), color="white", width=style.VECTOR)
    c.label((7.8, -3.4), r"1\ \mathrm{cm}", pos="above", color="white")
