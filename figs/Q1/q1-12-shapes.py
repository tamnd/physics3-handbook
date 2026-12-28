"""Q1, Chapter 12, fig:wpk-shapes. Three packets with the same width Delta x = 1 (any unit of length). Gaussian:
psi = (2 pi)^(-1/4) exp(-x^2/4). Triangle: psi = C (1 - |x|/b) on |x| < b with b = sqrt(10), since (Delta x)^2 =
b^2/10, and C^2 = 3/(2b). Square: psi = 1/sqrt(2b) on |x| < b with b = sqrt(3), since Delta x = b/sqrt(3).
(b) |phi|^2 from eq:wpk-fourier in closed form: Gaussian sqrt(2/pi) exp(-2 k^2); triangle (3b/(4 pi)) sinc^4(kb/2);
square sin^2(kb)/(pi b k^2). The program checks the three widths, the normalization of each |phi|^2 on a grid, and
the products 1/2 and sqrt(3/10) = 0.548 from Delta k^2 = integral |psi'|^2.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs side by side. Graph a: three packets against the position, all with the same width: a bell-shaped "
       "Gaussian, a triangle and a flat-topped square with sharp edges. Graph b: their probability densities against "
       "the wave number on one axis: the Gaussian falls smoothly to zero, the triangle has a central peak that falls "
       "almost to zero, and the square has a central peak with side lobes that fall off slowly. A key gives the "
       "products 0.500, 0.548 and infinity for the three shapes.")

BT, BS = math.sqrt(10), math.sqrt(3)
CT2 = 3 / (2 * BT)


def gauss(x):
    return (2 * math.pi) ** -0.25 * math.exp(-x * x / 4)


def tri(x):
    return math.sqrt(CT2) * (1 - abs(x) / BT) if abs(x) < BT else 0.0


def square(x):
    return 1 / math.sqrt(2 * BS) if abs(x) < BS else 0.0


def sinc(u):
    return 1.0 if u == 0 else math.sin(u) / u


def g2(k):
    return math.sqrt(2 / math.pi) * math.exp(-2 * k * k)


def t2(k):
    return 3 * BT / (4 * math.pi) * sinc(k * BT / 2) ** 4


def s2(k):
    return BS / math.pi if k == 0 else math.sin(k * BS) ** 2 / (math.pi * BS * k * k)


def integ(f, a, b, n=20000):
    h = (b - a) / n
    return h * (f(a) / 2 + sum(f(a + i * h) for i in range(1, n)) + f(b) / 2)


for f in (gauss, tri, square):
    assert abs(integ(lambda x, f=f: f(x) ** 2, -12, 12) - 1) < 2e-3
    assert abs(integ(lambda x, f=f: x * x * f(x) ** 2, -12, 12) - 1) < 3e-3
assert abs(integ(g2, -6, 6) - 1) < 1e-6 and abs(integ(t2, -40, 40, 80000) - 1) < 2e-3
assert abs(integ(s2, -400, 400, 400000) - 1) < 5e-3
assert abs(math.sqrt(integ(lambda k: k * k * g2(k), -6, 6)) - 0.5) < 1e-6
assert abs(math.sqrt(CT2 / BT ** 2 * 2 * BT) - math.sqrt(0.3)) < 1e-12 and round(math.sqrt(0.3), 3) == 0.548

BOX = (0, 0, 2.3, 1.75)
SHAPES = ((gauss, g2, "ink", "solid", "Gaussian", "0.500"), (tri, t2, "accent", "solid", "triangle", "0.548"),
          (square, s2, "ink", "dashed", "square", r"\infty"))


@figure("q1-12-shapes", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def shapes(a, b):
    g = ph.Frame(a, (-3.5, 3.5), (0, 0.75), box=BOX)
    g.axes("x", r"\psi", None, None, xticks=(-3, -2, -1, 0, 1, 2, 3), yticks=(0, 0.2, 0.4, 0.6), grid=False)
    for f, _, col, dash, _, _ in SHAPES:
        g.curve(f, -3.5, 3.5, color=col, width=style.CURVE, dash=dash, n=1400)
    a.text(g(3.0, gauss(3.0)), "Gaussian", pos="above right", size="footnotesize", gap=2)
    a.text(g(0.0, tri(0.0)), "triangle", pos="above", size="footnotesize", gap=2)
    a.text(g(-BS, square(0)), "square", pos="above left", size="footnotesize", gap=2)
    a.caption = r"three packets with $\Delta x = 1$"
    h = ph.Frame(b, (-5, 5), (0, 0.85), box=BOX)
    h.axes("k", r"|\phi|^2", None, None, xticks=(-4, -2, 0, 2, 4), yticks=(0, 0.2, 0.4, 0.6, 0.8), grid=False)
    for _, f, col, dash, _, _ in SHAPES:
        h.curve(f, -5, 5, color=col, width=style.CURVE, dash=dash, n=1400)
    for i, (_, _, col, dash, name, prod) in enumerate(SHAPES):
        y = 0.78 - 0.11 * i
        b.path([h(1.4, y), h(2.0, y)], color=col, width=style.CURVE, dash=dash)
        b.label(h(2.0, y), rf"\Delta x\,\Delta k = {prod}", pos="right", size="footnotesize", gap=3)
    b.caption = r"$|\phi|^2$ against $k$"
