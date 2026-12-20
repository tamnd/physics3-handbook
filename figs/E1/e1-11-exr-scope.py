"""E1, Chapter 11, fig:lac-exr-scope. The screen of an oscilloscope for exr:lac-scope: a coil driven at 500 Hz. The
voltage of the source V = 2.0 V cos(w t) (solid, left scale) and the current I = 40 mA cos(w t - 45 deg) (colour,
right scale), over 4 ms. The grid has a line every 0.25 ms, so a reader can see that each peak of the current comes
0.25 ms after a peak of the voltage. The answers (|Z| = 50 ohm, phi = 45 deg, R = 35 ohm, L = 11 mH) are in the
solutions."""

import math

import numpy as np

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

F, V0, I0, DT = 500.0, 2.0, 40e-3, 0.25e-3
PHI = 2 * math.pi * F * DT
assert round(math.degrees(PHI)) == 45 and round(V0 / I0) == 50
TS = np.linspace(0, 4, 801)                                   # ms
VS = V0 * np.cos(2 * math.pi * F * TS * 1e-3)
IS = I0 * np.cos(2 * math.pi * F * TS * 1e-3 - PHI)
K = V0 / (I0 * 1e3)                                           # volts on the screen per mA

ALT = ("An oscilloscope screen with a fine grid, with time in milliseconds from 0 to 4 across. A solid sine wave, "
       "the voltage, swings between minus 2 and plus 2 volts on the left scale, with peaks at 0, 2 and 4 "
       "milliseconds. A coloured sine wave, the current, swings between minus 40 and plus 40 milliamperes on the right "
       "scale, with peaks a quarter of a millisecond after each peak of the voltage.")


@figure("e1-11-exr-scope", size=(WIDE, 2.3), aspect="auto", alt=ALT)
def exr_scope(c):
    f = ph.Frame(c, (0, 4), (-2.5, 2.5), box=(0, 0, 3.2, 2.0))
    for t in np.arange(0, 4.001, 0.25):
        c.segment(f(t, -2.5), f(t, 2.5), color="light", width=style.GRID if t % 1 else style.CTRL)
    for v in np.arange(-2.5, 2.501, 0.5):
        c.segment(f(0, v), f(4, v), color="light", width=style.GRID if v % 1 else style.CTRL)
    f.axes("t", "V", xunit="ms", yunit="V", xticks=[0, 1, 2, 3, 4], yticks=[-2, -1, 0, 1, 2], grid=False, xat=-2.5,
           over=(0.25, 0.1))
    c.segment(f(4, -2.5), f(4, 2.5), color="ink", width=style.AXIS)
    for i in (-40, -20, 0, 20, 40):
        c.tick(f(4, i * K), (1, 0))
        c.label(f(4, i * K), f"{i}", pos="right", size="footnotesize", tick=True)
    c.label(f(4, 2.5), r"I\;(\mathrm{mA})", pos="above right", color="accent")
    f.curve((TS, VS), color="ink", width=style.VECTOR)
    f.curve((TS, IS * 1e3 * K), color="accent")
