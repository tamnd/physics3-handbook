"""Q1, Chapter 11, fig:dbw-lab-record. The SIMULATED record of lab:dbw-hair-mesh, not measured with a real kit.
Model: a hair of width w = 74 um in the beam of a red pointer, lambda = 650 nm, with the wall at L = 2.000 m. By
Babinet's principle the hair gives the pattern of a slit of the same width away from the centre, with dark minima at
y_n = n lambda L/w (small angles), 17.568 mm apart. The marks LEFT and RIGHT are y_0 -/+ n lambda L/w with
y_0 = 203.6 mm on the ruler, plus a reading error of 0.7 mm (random.seed(5), random.gauss), rounded to 1 mm.
(a) The pattern of the model, (sin(u)/u)^2 with u = pi w y/(lambda L), with the minima of order 1 to 5 marked.
(b) The distance D_n = RIGHT - LEFT against n, with the least-squares line through zero, slope S = 35.29 mm, so that
w = 2 lambda L/S = 73.7 um. The program checks the table of the text and the fit.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: the intensity on the wall, from 0 to 1, against the position in mm from minus 100 "
       "to 100. A tall central peak falls to zero at plus and minus 18 mm. Smaller side peaks lie between "
       "zeros spaced evenly by about 18 mm. Small marks sit over the first five zeros on each side, numbered 1 "
       "to 5 on the right. Panel b: the distance D between the two minima of one order, in mm from 0 to 200, "
       "against the order n from 0 to 5. Five dots lie close to a straight line through the origin with slope "
       "35.3 mm.")

LAM, L, W = 650e-9, 2.000, 74e-6
LEFT = (185, 168, 151, 132, 116)
RIGHT = (220, 240, 256, 275, 291)
D = [r - lf for lf, r in zip(LEFT, RIGHT, strict=True)]
N = (1, 2, 3, 4, 5)
S = sum(n * d for n, d in zip(N, D)) / sum(n * n for n in N)
RES = [d - S * n for n, d in zip(N, D)]
SS = math.sqrt(sum(r * r for r in RES) / 4 / sum(n * n for n in N))
WFIT = 2 * LAM * L / (S * 1e-3)
REL = math.sqrt((10 / 650) ** 2 + (0.01 / 2.000) ** 2 + (SS / S) ** 2)
assert D == [35, 72, 105, 143, 175]
assert round(LAM * L / W * 1e3, 3) == 17.568
assert (round(S, 2), round(SS, 2), round(WFIT * 1e6, 1), round(REL * 100, 1)) == (35.29, 0.19, 73.7, 1.7)
assert round(WFIT * REL * 1e6, 1) == 1.3


def inten(y):
    u = math.pi * W * y * 1e-3 / (LAM * L)
    return 1.0 if u == 0 else (math.sin(u) / u) ** 2


@figure("q1-11-lab-record", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def lab_record(a, b):
    g = ph.Frame(a, (-100, 100), (0, 1.1), box=(0, 0, 2.9, 2.1))
    g.axes("y", "I/I_0", "mm", None, xticks=(-100, -50, 0, 50, 100), yticks=(0, 0.5, 1), grid=False)
    g.curve(inten, -100, 100, color="accent", width=style.VECTOR, n=800)
    step = LAM * L / W * 1e3
    for n in N:
        for s in (1, -1):
            g.curve(([s * n * step, s * n * step], [0.12, 0.22]), color="ink", width=style.CTRL)
        a.text(g(n * step, 0.22), f"{n}", pos="above", size="footnotesize", gap=1)
    a.caption = "the pattern of the model"
    h = ph.Frame(b, (0, 5.5), (0, 200), box=(0, 0, 2.9, 2.1))
    h.axes("n", "D", None, "mm", xticks=(0, 1, 2, 3, 4, 5), yticks=(0, 50, 100, 150, 200), grid=False)
    h.curve(([0, 5.5], [0, 5.5 * S]), color="ink", width=style.VECTOR)
    for n, d in zip(N, D):
        h.point(n, d, color="accent", r=2.2)
    b.text(h(2.5, 2.5 * S), r"slope 35.3 mm", pos="below right", size="footnotesize", gap=6)
    b.caption = "distance between the minima"
