"""Q1, Chapter 12, fig:wpk-gauss-widths. Gaussian packets of three widths, eq:wpk-gauss-widths. (a) The density
|psi|^2 = exp(-x^2/(2 s^2))/(sqrt(2 pi) s) in 1/nm for s = Delta x = 0.5, 1 and 2 nm. (b) The density |phi|^2 against
k - k0 in nm, a normal density with the standard deviation Delta k = 1/(2 s) = 1, 0.5 and 0.25 per nm. One line style
for each packet in both graphs: 0.5 nm accent, 1 nm ink, 2 nm ink dashed. The program checks that each density has
area 1 and that Delta x Delta k = 1/2.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs side by side. Graph a: three bell-shaped curves of the probability density against the position in "
       "nanometres, from minus 6 to 6, a tall narrow one, a middle one and a low wide one. Graph b: three bell-shaped "
       "curves of the probability density against the wave number minus k0 in inverse nanometres, from minus 1.5 to "
       "1.5, in the opposite order: the low wide curve of graph b belongs to the tall narrow curve of graph a. Each "
       "curve carries its width, 0.5, 1 and 2 nm in graph a and 1, 0.5 and 0.25 per nm in graph b.")

WIDTHS = (0.5, 1.0, 2.0)
STYLES = {0.5: ("accent", "solid"), 1.0: ("ink", "solid"), 2.0: ("ink", "dashed")}


def normal(x, s):
    return math.exp(-x * x / (2 * s * s)) / (math.sqrt(2 * math.pi) * s)


for s in WIDTHS:
    area = sum(normal(-12 * s + i * 24 * s / 4000, s) for i in range(4001)) * 24 * s / 4000
    assert abs(area - 1) < 1e-6
    assert abs(s * (1 / (2 * s)) - 0.5) < 1e-12

BOX = (0, 0, 2.3, 1.75)
LAB_A = {0.5: (0.42, "right"), 1.0: (1.05, "right"), 2.0: (2.6, "above right")}
LAB_B = {0.5: (0.8, "above right"), 1.0: (-0.55, "above"), 2.0: (0.2, "right")}


@figure("q1-12-gauss-widths", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def gauss_widths(a, b):
    g = ph.Frame(a, (-6, 6), (0, 0.85), box=BOX)
    g.axes("x", r"|\psi|^2", "nm", r"nm^{-1}", xticks=(-6, -4, -2, 0, 2, 4, 6), yticks=(0, 0.2, 0.4, 0.6, 0.8),
           grid=False)
    for s in WIDTHS:
        col, dash = STYLES[s]
        g.curve(lambda x, s=s: normal(x, s), -6, 6, color=col, width=style.CURVE, dash=dash, n=600)
        x, pos = LAB_A[s]
        a.label(g(x, normal(x, s)), rf"{s:g}\ \mathrm{{nm}}", pos=pos, size="footnotesize", gap=3)
    a.caption = r"$|\psi|^2$ in space"
    h = ph.Frame(b, (-1.5, 1.5), (0, 1.7), box=BOX)
    h.axes(r"k - k_0", r"|\phi|^2", r"nm^{-1}", "nm", xticks=(-1.5, -1, -0.5, 0, 0.5, 1, 1.5),
           yticks=(0, 0.4, 0.8, 1.2, 1.6), grid=False)
    for s in WIDTHS:
        col, dash = STYLES[s]
        dk = 1 / (2 * s)
        h.curve(lambda k, dk=dk: normal(k, dk), -1.5, 1.5, color=col, width=style.CURVE, dash=dash, n=600)
        x, pos = LAB_B[s]
        if s == 1.0:
            b.path([h(-0.9, 0.95), h(x, normal(x, dk))], color="ink", width=style.CONSTR)
            b.label(h(-0.9, 0.95), rf"{dk:g}\ \mathrm{{nm^{{-1}}}}", pos=pos, size="footnotesize", gap=2)
        else:
            b.label(h(x, normal(x, dk)), rf"{dk:g}\ \mathrm{{nm^{{-1}}}}", pos=pos, size="footnotesize",
                    gap=3)
    b.caption = r"$|\phi|^2$ in wave number"
