"""F6, Chapter 3, fig:nlf-lorentz. The simulated resonance of a glass and its fit.

The 41 readings from 860 to 900 Hz (H = 1, f0 = 880 Hz, Gamma = 4 Hz, u = 0.02, rounded to 0.001) with their error
bars, and the curve H / (1 + (2(f - f0)/Gamma)^2) fitted by LM: H = 0.9991, f0 = 880.018 Hz, Gamma = 3.991 Hz. The
dotted line marks f0; the bar at half the height spans Gamma, the full width at half maximum.
"""
from _f6_03 import F, LOR_Y, PL, U, lorentz

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

H, F0, G = PL

ALT = ("A graph of the amplitude, from 0 to 1.1, against frequency from 860 to 900 Hz. Readings with short error "
       "bars lie near zero on both sides and rise to a sharp peak of height 1 at 880 Hz. A solid curve passes "
       "through them. A dotted vertical line marks the centre, and a horizontal bar at half the height, labelled "
       "Gamma, spans the width of the peak there, about 4 Hz.")


@figure("f6-03-lorentz", size=(FULL, 2.3), aspect="auto", alt=ALT)
def lor(c):
    f = ph.Frame(c, (860, 900), (-0.05, 1.1), box=(0, 0, 5.0, 1.9))
    f.axes("f", "y", "Hz", "", xticks=[860, 870, 880, 890, 900], yticks=[0, 0.5, 1], grid=False, over=0.1)
    c.segment(f(860, 0), f(900, 0), color="light", width=style.GRID)
    f.curve(lambda x: lorentz(x, PL), color="accent", n=600)
    c.segment(f(F0, 0), f(F0, H), color="ink", width=style.CTRL, dash="dotted")
    c.segment(f(F0 - G / 2, H / 2), f(F0 + G / 2, H / 2), color="ink", width=style.VECTOR)
    for x in (F0 - G / 2, F0 + G / 2):
        c.tick(f(x, H / 2), (1, 0), length=4)
    c.label(f(F0 + G / 2, H / 2), "\\Gamma", pos="right", gap=4)
    f.errorbars(F, LOR_Y, yerr=U, r=1.2, cap=2.0)
