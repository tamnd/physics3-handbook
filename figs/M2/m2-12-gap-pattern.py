"""M2, Chapter 12, fig:itf-gap-pattern. The intensity far behind a gap of width a, a plane wave arriving straight on,
against the direction theta from the straight-ahead line: I/I_0 = [sin(Phi/2)/(Phi/2)]^2 with
Phi = k a sin(theta) = 2 pi (a/lambda) sin(theta), for a/lambda = 0.5, 2 and 5. The first zeros are at
sin(theta) = lambda/a: none for a/lambda = 0.5 (the intensity at 90 deg is 0.41 of I_0), 30 deg for 2, 11.5 deg
for 5."""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_12e import gap_rel

ALT = ("A graph of intensity divided by the intensity straight ahead against the angle from minus 90 to 90 degrees, "
       "for three gaps. For a gap half a wavelength wide the dotted curve stays high at all angles and has no zero. "
       "For a gap two wavelengths wide the dashed curve falls to zero at 30 degrees on each side, with low side "
       "peaks beyond. For a gap five wavelengths wide the red curve is a narrow peak with zeros at 11.5 degrees and "
       "several small side peaks.")

assert abs(float(gap_rel(math.pi / 2, 0.5, 1.0)) - 0.405) < 1e-3
assert abs(math.degrees(math.asin(1 / 2)) - 30) < 1e-9 and abs(math.degrees(math.asin(1 / 5)) - 11.54) < 0.01


@figure("m2-12-gap-pattern", size=(0.9 * FULL, 2.6), aspect="auto", alt=ALT)
def gap(c):
    f = ph.Frame(c, (-90, 90), (0, 1), box=(0, 0, 6.0, 3.0))
    f.axes("\\theta\\;(^\\circ)", "I/I_0", xticks=[-90, -60, -30, 0, 30, 60, 90], yticks=[0, 0.5, 1],
           xticklabels=["-90", "-60", "-30", "0", "30", "60", "90"], grid=True)
    th = np.linspace(-90, 90, 1801)
    f.curve((th, gap_rel(np.radians(th), 0.5, 1.0)), color="ink", width=style.VECTOR, dash="dotted")
    f.curve((th, gap_rel(np.radians(th), 2.0, 1.0)), color="ink", width=style.VECTOR, dash="dashed")
    f.curve((th, gap_rel(np.radians(th), 5.0, 1.0)), color="accent", width=style.CURVE)
    c.label(f(62, 0.62), "a = 0.5\\lambda", pos="center")
    c.label(f(15, 0.42), "a = 2\\lambda", pos="right", gap=3)
    c.label(f(-11, 0.55), "a = 5\\lambda", pos="left", color="accent", gap=2)
