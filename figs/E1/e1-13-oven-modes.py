"""E1, Chapter 13, fig:emw-oven-modes. Standing waves in a microwave oven.

(a) Between two metal walls a distance 2.5 wavelengths apart: E = 2 E0 sin(kx) cos(wt), zero at the walls. The
heavy curve is the envelope |sin kx|; the thin curves are E at a few times. The largest values are lambda/2 apart.
(b) One pattern of a box a = 33.0 cm by b = 32.6 cm (E vertical, no change with height): the mean of E^2 is
proportional to sin^2(l pi x/a) sin^2(m pi y/b) with l = 5, m = 2, which fits the frequency
f = (c/2) sqrt((l/a)^2 + (m/b)^2) = 2.45 GHz to 0.2 percent. The spots are a/l = 6.6 cm apart along x and
b/m = 16.3 cm along y, against lambda/2 = 6.12 cm.
"""

import math

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C = 299792458.0
F = 2.45e9
A, B, L, M = 0.330, 0.326, 5, 2
F_MODE = C / 2 * math.hypot(L / A, M / B)
assert abs(F_MODE / F - 1) < 0.002
HALF = C / F / 2
assert abs(HALF - 0.06118) < 1e-4 and abs(A / L - 0.066) < 1e-9 and abs(B / M - 0.163) < 1e-9

ALT = ("Two panels. In the first, two thick vertical walls with a curve between them made of five equal humps, zero "
       "at each wall, for the largest value of the field; thin curves inside it show the field at a few times. Dots "
       "mark the tops of the humps, and a brace between two neighbouring tops is labelled lambda over 2. In the "
       "second, a square map of the floor of the oven, 0 to 33 centimetres across and 0 to 32.6 centimetres deep, "
       "with a grid of dark spots, five across and two deep. A brace along the top marks 6.6 centimetres between "
       "two spots, and one along the right side marks 16.3 centimetres.")


@figure("e1-13-oven-modes", size=(FULL, 2.4), panels=2, alt=ALT)
def oven_modes(a, b):
    a.view(-0.4, 2.9, -1.35, 1.6)
    wl = 1.0
    w = 2.5 * wl
    for x in (0, w):
        a.region([(x, -1.1), (x + (0.1 if x else -0.1), -1.1), (x + (0.1 if x else -0.1), 1.1), (x, 1.1)],
                 color="ink", k=0.45)
    xs = np.linspace(0, w, 300)
    env = np.abs(np.sin(2 * math.pi * xs / wl))
    for t in (0.3, 0.6, -0.5):
        a.curve(np.stack([xs, np.sin(2 * math.pi * xs / wl) * t], axis=1), color="muted", width=style.CONSTR)
    a.curve(np.stack([xs, env], axis=1), color="series1")
    a.curve(np.stack([xs, -env], axis=1), color="series1", dash="dashed", width=style.VECTOR)
    tops = [(n + 0.5) * wl / 2 for n in range(5)]
    for x in tops:
        a.point((x, 1.0), r=2.0)
    a.brace((tops[1], 1.12), (tops[2], 1.12), "\\lambda/2")
    a.caption = "two walls"

    b.view(-0.8, 3.6, -0.6, 2.95)
    fr = ph.Frame(b, (0, 33.0), (0, 32.6), box=(0, 0, 2.4, 2.4 * 32.6 / 33.0))

    def heat(x, y):
        return (math.sin(L * math.pi * x / 33.0) * math.sin(M * math.pi * y / 32.6)) ** 2

    for lv, k in ((0.2, 0.8), (0.5, 0.6), (0.8, 0.4)):
        for line in ph.contour(heat, (0, 33.0, 0, 32.6), lv, n=110):
            if len(line) > 4:
                b.region([fr(*p) for p in line], color="series1", k=k)
    fr.axes("x", "y", "cm", "cm", xticks=(0, 10, 20, 30), yticks=(0, 10, 20, 30), grid=False, over=0.2)
    b.polygon([fr(0, 0), fr(33, 0), fr(33, 32.6), fr(0, 32.6)], color="ink", width=style.VECTOR)
    top, right = 32.6 + 1.0, 33.0 + 1.0
    b.brace(fr(100 * A / L * 2.5, top), fr(100 * A / L * 3.5, top), "6.6 cm", math=False)
    b.brace(fr(right, 100 * B / M * 1.5), fr(right, 100 * B / M * 0.5), "16.3 cm", math=False)
    b.caption = "a box, from above"
