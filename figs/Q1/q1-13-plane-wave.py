"""Q1, Chapter 13, fig:sch-plane-wave. The plane wave Psi = A exp(i(kx - omega t)), eq:sch-plane. (a) At t = 0, the
real part A cos(kx) (solid), the imaginary part A sin(kx) (dashed) and |Psi| = A (flat), against x in wavelengths.
(b) The value at x = 0, A exp(-i omega t), as an arrow in the complex plane at t = 0, T/8 and T/4: it keeps the length
A and turns clockwise. The program checks the angles of the three arrows.
"""

import cmath
import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: a graph against the position, from 0 to 2 wavelengths. A solid cosine wave labelled real "
       "part and a dashed wave labelled imaginary part, shifted by a quarter of a wavelength, both between minus A "
       "and A. A flat line at A is labelled absolute value of Psi. Panel b: a complex plane with a real axis across "
       "and an imaginary axis up, and a dashed circle of radius A. Three arrows from the centre end on the circle: "
       "one along the real axis labelled t equals 0, one turned 45 degrees clockwise labelled T over 8, and one "
       "pointing straight down labelled T over 4.")

TIMES = ((0.0, "t = 0"), (1 / 8, "T/8"), (1 / 4, "T/4"))
ENDS = [cmath.exp(-2j * math.pi * f) for f, _ in TIMES]
assert abs(ENDS[0] - 1) < 1e-12 and abs(cmath.phase(ENDS[1]) + math.pi / 4) < 1e-12 and abs(ENDS[2] + 1j) < 1e-12


@figure("q1-13-plane-wave", size=(FULL, 2.3), panels=2, share=False, ratios=(1.6, 1), alt=ALT)
def plane_wave(a, b):
    g = ph.Frame(a, (0, 2), (-1.75, 1.35), box=(0, 0, 3.2, 1.9))
    g.axes(r"x/\lambda", r"\Psi/A", xticks=(0, 0.5, 1, 1.5, 2), yticks=(-1, 0, 1), grid=False, xat=-1.75)
    a.path([g(0, 0), g(2, 0)], color="muted", width=style.CTRL)
    g.curve(lambda x: 1.0, 0, 2, color="accent", width=style.CURVE, n=2)
    g.curve(lambda x: math.cos(2 * math.pi * x), 0, 2, color="ink", width=style.VECTOR, n=400)
    g.curve(lambda x: math.sin(2 * math.pi * x), 0, 2, color="ink", width=style.VECTOR, dash="dashed", n=400)
    a.label(g(1.62, 1.0), r"|\Psi|", pos="above", color="accent", size="footnotesize")
    a.text(g(0.5, -1.0), "real part", pos="below", size="footnotesize", gap=3)
    a.text(g(1.75, -1.0), "imaginary part", pos="below", size="footnotesize", gap=3)
    a.caption = "the wave at one instant"
    h = ph.Frame(b, (-1.4, 1.4), (-1.4, 1.4), box=(0, 0, 1.9, 1.9))
    h.axes(r"\mathrm{Re}\,\Psi", r"\mathrm{Im}\,\Psi", xticks=(), yticks=(), grid=False, xat=0, yat=0)
    circ = [h(math.cos(2 * math.pi * i / 120), math.sin(2 * math.pi * i / 120)) for i in range(121)]
    b.path(circ, color="muted", width=style.CTRL, dash="dashed")
    for z in ENDS:
        b.arrow(h(0, 0), h(z.real, z.imag), color="accent", width=style.VECTOR)
    for z, (_, lab), pos in zip(ENDS, TIMES, ("above right", "below right", "below right"), strict=True):
        b.label(h(z.real, z.imag), lab, pos=pos, size="footnotesize")
    b.label(h(-1.0, 0), "A", pos="above left", size="footnotesize")
    b.caption = "the value at one place"
