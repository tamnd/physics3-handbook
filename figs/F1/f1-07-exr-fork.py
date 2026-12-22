"""F1, Chapter 7, fig:scl-exr-fork. Two tuning forks of the same thickness, with prongs of different length, for
exr:scl-tuning-fork. The left fork has prongs of 80 mm and sounds at 440 Hz; the right fork has prongs of length L
and sounds at 523.25 Hz. A prong is a cantilever, so the frequency goes as 1/L^2 and the right prongs are shorter.
"""

import math

from phb.figlib import FULL, figure, tint

F_A, F_C, L_A = 440.0, 523.25, 80.0                # Hz, Hz, mm
L_C = L_A * math.sqrt(F_A / F_C)                   # mm, the shorter prongs of the right fork
PX = 0.018                                         # in per mm on the page
W, GAP = 0.09, 0.16                                # the width of a prong and the gap between the prongs
Y0 = 1.25                                          # the base of the prongs (the bend of the U)
STEM = 0.75

ALT = ("Two tuning forks of the same thickness, each a U shape on a stem. The left fork has prongs marked 80 mm and "
       "the label 440 Hz. The right fork has shorter prongs marked L and the label 523.25 Hz.")


def fork(c, cx, length):
    top = Y0 + length * PX
    ri, ro = GAP / 2, GAP / 2 + W
    n = 24
    outer = [(cx + ro * math.cos(math.pi + math.pi * i / n), Y0 + ro * math.sin(math.pi + math.pi * i / n))
             for i in range(n + 1)]
    inner = [(cx + ri * math.cos(-math.pi * i / n), Y0 + ri * math.sin(-math.pi * i / n)) for i in range(n + 1)]
    pts = [(cx - ro, top)] + outer + [(cx + ro, top), (cx + ri, top)] + inner + [(cx - ri, top)]
    c.path(pts, color="ink", width=0.7, closed=True, fill=tint("ink", 0.8))
    c.path([(cx - 0.04, Y0 - ro), (cx + 0.04, Y0 - ro), (cx + 0.04, Y0 - ro - STEM), (cx - 0.04, Y0 - ro - STEM)],
           color="ink", width=0.7, closed=True, fill=tint("ink", 0.8))
    return top


@figure("f1-07-exr-fork", size=(FULL, 3.0), alt=ALT)
def forks(c):
    xl, xr = 1.3, 3.8
    top = fork(c, xl, L_A)
    xa = xl - GAP / 2 - W - 0.2
    c.arrow((xa, Y0), (xa, top), both=True, width=0.7)
    c.text((xa, (Y0 + top) / 2), "80 mm", pos="left", gap=4)
    c.text((xl, Y0 - GAP / 2 - W - STEM), "440 Hz", pos="below", gap=5)
    top = fork(c, xr, L_C)
    xa = xr - GAP / 2 - W - 0.2
    c.arrow((xa, Y0), (xa, top), both=True, width=0.7)
    c.label((xa, (Y0 + top) / 2), "L", pos="left", gap=4)
    c.text((xr, Y0 - GAP / 2 - W - STEM), "523.25 Hz", pos="below", gap=5)
