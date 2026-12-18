"""M1, Chapter 6, fig:bungee-force-curve. (a) The set-up of lab:rubber-band-bungee: a chain of rubber bands hangs from
a fixed bar and holds a large bottle that stands on a kitchen scale on a stack of thin books. Taking books away
lowers the scale by s and stretches the chain. (b) A sketch, not a measurement, of the usual shape of a force-stretch
curve of rubber bands, F(s) = 2.2 (1 - exp(-6 s)) + 0.4 s + 2 s^4 in arbitrary units: steep, then softer, then stiff.
Trapezoids under the points at steps of 0.1 show the trapezoid rule."""

import math

from _m1_06 import Frame, ground

from phb.figlib import FULL, figure, style, tint


def F(s):
    return 2.2 * (1 - math.exp(-6 * s)) + 0.4 * s + 2.0 * s ** 4


def dF(s):
    return 13.2 * math.exp(-6 * s) + 0.4 + 8 * s ** 3


assert dF(0) > dF(0.5) < dF(1.0) and dF(0.5) < 0.25 * dF(0)

ALT = ("(a) A drawing of the set-up: a bar at the top, a chain of rubber band loops that hangs from it, and a "
       "large bottle tied to the lower end. The bottle stands on a kitchen scale, which stands on a stack of thin "
       "books on a table. (b) A sketch of force against stretch, without numbers: the curve rises steeply at first, "
       "then more slowly, then steeply again. Dots on the curve at equal steps of the stretch sit on top of shaded "
       "trapezoids that fill the area under the curve.")


@figure("m1-06-bungee-force-curve", size=(FULL, 2.9), alt=ALT)
def setup(c):
    # the fixed bar
    c.segment((0.3, 4.0), (2.3, 4.0), color="ink", width=style.CURVE)
    for x in (0.4, 2.2):
        c.segment((x, 4.0), (x, 4.25), color="ink", width=style.VECTOR)
    # the chain of bands, as linked loops
    top, n, h = 4.0, 5, 0.3
    for i in range(n):
        y = top - h / 2 - i * (h - 0.05)
        c.path([(1.3 + 0.09 * math.cos(t * math.pi / 30), y + h / 2 * math.sin(t * math.pi / 30))
                for t in range(61)], color="series1", width=style.CURVE)
    yb = top - n * (h - 0.05) - 0.05
    # the bottle
    c.segment((1.3, yb + 0.05), (1.3, yb - 0.1), color="ink", width=style.VECTOR)
    neck, body_top, base = yb - 0.1, yb - 0.4, 1.05
    c.polygon([(1.22, neck), (1.38, neck), (1.38, neck - 0.12), (1.58, body_top), (1.58, base), (1.02, base),
               (1.02, body_top), (1.22, neck - 0.12)], fill=tint("series2", 0.6), color="ink", width=style.VECTOR)
    # the scale and the books
    c.polygon([(0.75, 0.9), (1.85, 0.9), (1.85, 1.05), (0.75, 1.05)], fill=tint("muted", 0.7), color="ink",
              width=style.VECTOR)
    for i in range(4):
        y = 0.12 + i * 0.2
        c.polygon([(0.6 + 0.03 * (i % 2), y), (2.0 - 0.03 * (i % 2), y), (2.0 - 0.03 * (i % 2), y + 0.18),
                   (0.6 + 0.03 * (i % 2), y + 0.18)], fill=tint("series3", 0.5), color="ink", width=style.CONSTR)
    ground(c, 0.0, 2.6, 0.1)
    c.text((2.05, 0.97), "scale", pos="right", size="footnotesize")
    c.text((2.05, 0.5), "books", pos="right", size="footnotesize")
    c.text((1.45, 3.3), "bands", pos="right", size="footnotesize")
    c.text((-0.1, 4.4), "(a)", pos="right")
    f = Frame(c, (0, 1.15), (0, 5.2), (4.3, 0.1, 9.3, 4.0))
    f.axes(xlabel="s", ylabel="F", xticks=(), yticks=(), grid=False, xat=0, yat=0)
    ss = [0.1 * i for i in range(11)]
    for i, (a, b) in enumerate(zip(ss, ss[1:])):
        c.polygon([f(a, 0), f(b, 0), f(b, F(b)), f(a, F(a))], fill=tint("series1", 0.75 if i % 2 else 0.6),
                  color="series1", width=style.CONSTR)
    c.curve(f.fn(F, 0, 1.1), color="series1")
    for s in ss:
        c.point(f(s, F(s)), color="ink")
    c.text((3.8, 4.4), "(b)", pos="right")
