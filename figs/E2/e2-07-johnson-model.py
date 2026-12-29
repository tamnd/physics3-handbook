"""E2, Chapter 7, fig:nse-johnson-model. (a) A real resistor R at the temperature T between two terminals. (b)
Thevenin's model: a noiseless R in series with a noise voltage of spectral density 4 k_B T R. (c) Norton's model: a
noiseless R in parallel with a noise current of spectral density 4 k_B T / R. For 10 kohm at 293.15 K the roots are
12.7 nV/sqrt Hz and 1.27 pA/sqrt Hz.
"""

import math

from _e2_01 import terminal
from _e2_07 import johnson, noise_source

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

assert abs(math.sqrt(johnson(1e4)) - 12.7e-9) < 0.05e-9 and abs(math.sqrt(johnson(1e4) / 1e8) - 1.27e-12) < 0.005e-12

ALT = ("Three small circuits, each between two terminals at the top and the bottom. The first is a resistor R at "
       "the temperature T, marked noisy. The second is a source of noise, a circle with a ragged line, marked 4 k B "
       "T R, in series with a resistor R. The third is a noise current source with an arrow, marked 4 k B T "
       "over R, in parallel with a resistor R.")


@figure("e2-07-johnson-model", size=(FULL, 1.8), panels=3, alt=ALT)
def model(a, b, c):
    yt, yb = 1.4, 0.0
    terminal(a, (0, yt))
    terminal(a, (0, yb))
    ph.resistor(a, (0, yt), (0, yb), r"R,\ T", size=0.7, side=-1)
    a.text((0.3, 0.7), "noisy", pos="right", size="scriptsize", color="muted")
    a.caption = "a real resistor"
    terminal(b, (0, yt))
    terminal(b, (0, yb))
    ph.resistor(b, (0, yt), (0, 0.75), "R", size=0.45, side=-1)
    noise_source(b, (0, 0.75), (0, yb), r"4k_\mathrm{B}TR", r=0.2, side=-1)
    b.caption = "a voltage source in series"
    terminal(c, (0.35, yt))
    terminal(c, (0.35, yb))
    ph.wire(c, [(0.35, yt), (0.35, 1.1), (0, 1.1)])
    ph.wire(c, [(0.35, yb), (0.35, 0.3), (0, 0.3)])
    ph.wire(c, [(0.35, 1.1), (0.7, 1.1)])
    ph.wire(c, [(0.35, 0.3), (0.7, 0.3)])
    for p in ((0.35, 1.1), (0.35, 0.3)):
        ph.junction(c, p)
    ph.resistor(c, (0.7, 1.1), (0.7, 0.3), "R", size=0.5, side=-1)
    noise_source(c, (0, 0.3), (0, 1.1), r"4k_\mathrm{B}T/R", r=0.2, current=True, side=1)
    c.caption = "a current source in parallel"
