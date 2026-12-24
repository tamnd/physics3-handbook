"""B1, Chapter 10, fig:col-polar, Section 2 (the polarised sky), eq:pol-sky of E3. The degree of polarisation of
light scattered once, sin^2 g / (1 + cos^2 g), against the angle g from the Sun, peak 1 at 90 degrees; and the
largest value measured in a clear sky by Pust and Shaw 2008, 0.66 at 450 nm and 90 degrees."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A graph of the degree of polarisation, from 0 to 1, against the angle from the Sun, from 0 to 180 degrees. "
       "A smooth hump-shaped curve starts at 0, rises to 1 at 90 degrees and falls back to 0 at 180; it is labelled "
       "scattered once. A dot at 90 degrees and 0.66 is labelled measured.")


def p(g):
    s, c = math.sin(math.radians(g)), math.cos(math.radians(g))
    return s * s / (1 + c * c)


assert p(90) == 1.0


@figure("b1-10-polar", size=(4.4, 2.5), aspect="auto", alt=ALT)
def polar(c):
    ph.plot_frame(c, 0, 190, 0, 1.18, x=r"\gamma", xunit=r"^\circ", y="P", xticks=[0, 45, 90, 135, 180],
                  yticks=[0, 0.5, 1], yticklabels=["0", "0.5", "1"], grid=True)
    c.curve([(g, p(g)) for g in range(0, 181, 2)], color="accent", width=1.3)
    c.text((128, 0.78), "scattered once", pos="right", halo=True)
    c.point((90, 0.66), color="ink", r=2.4)
    c.text((90, 0.66), "measured, 0.66", pos="below", halo=True)
