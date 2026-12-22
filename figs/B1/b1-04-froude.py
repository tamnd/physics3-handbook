"""B1, Chapter 4, fig:bdy-froude, Section 3 (efficiency). The preferred speed of the change from a walk to a run
against the level of gravity, g/g_Earth, from Table 1 of Kram, Domingo and Ferris (1997): 9 subjects in a simulator of
low gravity, mean leg length 0.89 m. Dots: the measured mean speeds. Solid curve: constant Froude number through the
value on the Earth, v = 1.98 m/s x sqrt(g/g_Earth) (the predicted speeds of the paper). Dashed curve: the limit Fr = 1
of the inverted pendulum, v = sqrt(g L) with L = 0.89 m. The Moon (0.165 g) is marked on the axis."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

G, L = 9.81, 0.89
DATA = [(1.0, 1.98), (0.8, 1.84), (0.6, 1.65), (0.5, 1.55), (0.4, 1.39), (0.2, 1.18), (0.1, 0.97)]
FR = [0.45, 0.49, 0.53, 0.56, 0.56, 0.83, 1.13]       # as printed in the paper
# v^2/(g L) with the mean leg length gives 0.45 to 0.55 for 1 g to 0.4 g; the paper used each leg length
assert round(1.98 * math.sqrt(0.8), 2) == 1.77 and round(1.98 * math.sqrt(0.1), 2) == 0.63
MOON = 1.62 / G
assert round(MOON, 3) == 0.165

ALT = ("A graph of the speed of the change from a walk to a run, in metres per second, from 0 to 3, against the "
       "level of gravity as a fraction of that on the Earth, from 0 to 1. Seven dots rise from 0.97 at 0.1 to 1.98 "
       "at 1. A solid curve labelled Froude number constant rises from 0 through the dot at 1 and passes below the "
       "dots at 0.2 and 0.1. A dashed curve labelled Froude number 1 rises to 2.95 at 1; it lies above all the dots "
       "except the dot at 0.1, which lies just above it. A "
       "short mark on the horizontal axis at 0.165 is labelled Moon.")


@figure("b1-04-froude", size=(4.2, 2.6), aspect="auto", alt=ALT)
def froude(c):
    ph.plot_frame(c, 0, 1.05, 0, 3.2, x=r"g/g_\mathrm{E}", y="v", yunit="m/s", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1],
                  yticks=[0, 1, 2, 3])
    xs = [k / 100 for k in range(0, 106)]
    c.curve([(x, 1.98 * math.sqrt(x)) for x in xs], color="series1")
    c.curve([(x, math.sqrt(x * G * L)) for x in xs], color="series2", dash="dashed")
    for r, v in DATA:
        c.point((r, v), color="ink", r=2.0)
    c.label((1.0, math.sqrt(G * L)), r"\mathrm{Fr} = 1", pos="above left", color="series2")
    c.label((0.75, 1.98 * math.sqrt(0.75)), r"\mathrm{Fr}\ \text{constant}", pos="below right", color="series1")
    c.segment((MOON, 0), (MOON, 0.15), color="ink", width=0.8)
    c.text((MOON, 0.15), "Moon", pos="above")
