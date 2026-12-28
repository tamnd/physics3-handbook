"""M3, Chapter 3, fig:act-lab-path. Simulated readings of the lab of @sec:act-thrown-ball-lab, not a measurement: the
tennis ball of _m3_03b (58 g, thrown at (3.0, 4.0) m/s, with drag), filmed at 240 frames a second and tracked with a
scatter of 1.0 mm (seeded). (a) The tracked heights, every fourth frame (dots), and the paths bent by
eps sin(pi t/T) with eps = +-0.10 m (grey), over T = 0.800 s. (b) The rise S_d - S_0 in mJ s against eps, with error
bars of one standard deviation from the scatter of the marks (smaller than the dots), and the curve pi^2 m eps^2/(4T) (accent)."""

import math

import numpy as np

import _m3_03b as kb
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

Q = kb.TRACK[::kb.EVERY]
TS = np.arange(len(Q)) * kb.EVERY / kb.FPS
SINE = np.sin(math.pi * TS / kb.LAB_T)
assert len(Q) == 49 and abs(TS[-1] - kb.LAB_T) < 1e-12
ALT = ("Two panels. (a) A graph of the height in metres, from minus 0.2 to 1, against the time from 0 to 0.8 "
       "seconds. Dots of the readings trace an arch that rises to about 0.8 metres. Two grey arches with the same "
       "ends run 0.1 metres above and below it in the middle. (b) A graph of the rise of the action in millijoule "
       "seconds, from 0 to 2, against epsilon from minus 0.12 to 0.12 metres. Seven dots sit "
       "on an upward parabola with its bottom at zero.")


@figure("m3-03-lab-path", size=(FULL, 2.4), panels=2, alt=ALT)
def lab_path(a, b):
    f = ph.Frame(a, (0, 0.8), (-0.2, 1.0), box=(0, 0, 3.0, 2.0))
    f.axes("t", "z", xunit="s", yunit="m", xticks=[0, 0.2, 0.4, 0.6, 0.8], yticks=[0, 0.5, 1], xat=-0.2)
    for e in (0.10, -0.10):
        f.curve((TS, Q[:, 1] + e * SINE), color="muted", width=style.CTRL)
    for t, z in zip(TS, Q[:, 1]):
        f.point(t, z, color="ink", r=1.3)
    a.label(f(0.4, Q[24, 1] + 0.10), r"+\varepsilon", pos="above", gap=2, color="mutedtext")
    a.label(f(0.4, Q[24, 1] - 0.10), r"-\varepsilon", pos="below", gap=6, color="mutedtext")
    a.caption = "the tracked path"
    g = ph.Frame(b, (-0.12, 0.12), (0, 2.0), box=(0, 0, 3.0, 2.0))
    g.axes(r"\varepsilon", r"S_\mathrm{d} - S_0", xunit="m", yunit=r"mJ\,s", xticks=[-0.1, -0.05, 0, 0.05, 0.1],
           yticks=[0, 0.5, 1, 1.5, 2], yat=-0.12)
    g.curve(lambda e: 1000 * math.pi ** 2 * kb.LAB_M * e * e / (4 * kb.LAB_T), -0.11, 0.11, color="accent",
            width=style.VECTOR)
    g.errorbars(kb.EPS, [1000 * r for r in kb.READ], yerr=[1000 * s for s in kb.READ_SD], color="ink")
    b.caption = "the rise of the action"
