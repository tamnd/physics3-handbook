"""M1, Chapter 5, fig:rocket-dv-vs-mass-ratio. The final speed against the mass ratio, for one, two and three
stages. The site makes it a moving figure (interactive=rocket-dv-vs-mass-ratio): the reader sets u, the mass ratio
and the number of stages."""

import math

from phb.figlib import FULL, figure

from _m1_05 import U_EX, Frame, staged_dv

ALT = ("The final speed of a rocket against the ratio of its start mass to its payload, from 1 to 1000 on a log "
       "scale, for an exhaust speed of 2.6 km/s. The dashed straight line is the rocket equation with no tanks. "
       "One stage levels off near 6 km/s; two and three stages climb past the 7.8 km/s of a low orbit.")

YMAX = 13.0


@figure("m1-05-rocket-dv-vs-mass-ratio", size=(FULL, 2.8), aspect="auto", alt=ALT)
def dv(c):
    f = Frame(c, (0, 3), (0, YMAX), (0, 0, 9.0, 4.6))
    f.axes(xlabel="m_0/m_\\text{pay}", ylabel="\\Delta v\\,(\\mathrm{km/s})", xticks=[0, 1, 2, 3],
           xticklabels=["1", "10", "100", "1000"], yticks=[2, 4, 6, 8, 10, 12], xlabelpos="right")
    # the dashed line u ln x, cut at the top of the frame
    lmax = YMAX / U_EX / math.log(10)
    c.curve(f.fn(lambda L: U_EX * L * math.log(10), 0, lmax), color="muted", dash="dashed")
    c.label(f(lmax, YMAX), "u\\ln(m_0/m_\\text{pay})", pos="right", color="muted")
    names = {1: "1 stage", 2: "2 stages", 3: "3 stages"}
    cols = {1: "series1", 2: "series2", 3: "series3"}
    for n in (1, 2, 3):
        c.curve(f.fn(lambda L, n=n: staged_dv(U_EX, 10 ** L, n), 0, 3), color=cols[n])
        c.text(f(3, staged_dv(U_EX, 1000, n)), names[n], pos="right", color=cols[n])
    c.segment(f(0, 7.8), f(3, 7.8), color="ink", dash="dotted")
    c.text(f(0.25, 7.8), "low orbit", pos="above")
