"""M1, Chapter 13, fig:electron-speed. The speed of an electron against its kinetic energy K, from 1 keV to 100 MeV
on a log scale. Newton: v = sqrt(2K/m), which passes c at K = mc^2/2 = 255 keV. Relativity: gamma = 1 + K/mc^2 and
v = c sqrt(1 - 1/gamma^2), below c at each energy. The marks: 25 keV (a television tube) and 0.5 MeV and 15 MeV
(two energies of Bertozzi, 1964)."""

import math

from phb.figlib import figure, style

from _m1_13 import Frame

ALT = ("A graph of the speed of an electron, as a part of the speed of light, against its kinetic energy on a "
       "logarithmic scale from 1 kiloelectronvolt to 100 megaelectronvolts. A dashed horizontal line marks the speed "
       "of light. Newton's curve rises steeply, crosses the line at 255 kiloelectronvolts and leaves the top of the "
       "graph. The curve of relativity follows it at low energy, then bends over and comes ever closer to the line "
       "without crossing it. Marks at 25 kiloelectronvolts, at 0.5 and at 15 megaelectronvolts show the two speeds.")

MC2 = 511.0      # keV, the rest energy of the electron


def newton(k):
    return math.sqrt(2 * k / MC2)


def rel(k):
    g = 1 + k / MC2
    return math.sqrt(1 - 1 / g ** 2)


assert abs(MC2 / 2 - 255) < 1
assert abs(newton(25) - 0.313) < 0.0005 and abs(rel(25) - 0.302) < 0.0005
assert abs(newton(500) - 1.40) < 0.005 and abs(newton(15000) - 7.66) < 0.005
assert abs(rel(500) - 0.86) < 0.005 and rel(15000) > 0.999
# Newton and relativity differ by 1 percent at 6.8 keV.
_k = 6.8
assert abs(newton(_k) / rel(_k) - 1.01) < 0.0005

YMAX = 2.0


@figure("m1-13-electron-speed", size=(3.7, 2.4), alt=ALT)
def speed(c):
    f = Frame(c, (0, 5), (0, YMAX), (0.0, 0.0, 6.0, 3.6))
    f.axes(xlabel="K", ylabel="v/c", xticks=[0, 1, 2, 3, 4, 5],
           xticklabels=["1\\ \\mathrm{keV}", "10\\ \\mathrm{keV}", "100\\ \\mathrm{keV}", "1\\ \\mathrm{MeV}",
                        "10\\ \\mathrm{MeV}", "100\\ \\mathrm{MeV}"],
           yticks=[0.5, 1.0, 1.5, 2.0], yticklabels=["0.5", "1", "1.5", "2"])
    c.path([f(0, 1), f(5, 1)], color="ink", dash="dashed", width=style.CTRL)
    c.label(f(0.15, 1), "c", pos="above")
    xmax = math.log10(MC2 / 2 * YMAX ** 2)
    c.curve(f.fn(lambda x: newton(10 ** x), 0, xmax, 300), color="ink", width=style.VECTOR, dash="dashed")
    c.curve(f.fn(lambda x: rel(10 ** x), 0, 5, 300))
    c.label(f(2.1, newton(10 ** 2.1)), "\\text{Newton}", pos="left", gap=4)
    c.label(f(4.0, rel(1e4)), "\\text{relativity}", pos="below", gap=4)
    for k in (25, 500, 15000):
        x = math.log10(k)
        c.path([f(x, 0), f(x, YMAX)], color="muted", width=style.CONSTR, dash="dotted", layer=0)
        c.point(f(x, rel(k)), color="accent", r=2.0)
        if newton(k) < YMAX:
            c.point(f(x, newton(k)), color="ink", r=2.0)
    c.label(f(math.log10(25), 1.55), "\\text{TV tube}", pos="left", gap=2)
    c.label(f((math.log10(500) + math.log10(15000)) / 2, 1.55), "\\text{Bertozzi}", pos="center")
