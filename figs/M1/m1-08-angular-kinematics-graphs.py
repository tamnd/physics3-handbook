"""M1, Chapter 8, fig:angular-kinematics-graphs. The fan of ex:fan-stops: it turns at 1200 turns per minute and stops
with a constant angular acceleration in 8.0 s. (a) alpha(t) is constant, -15.7 rad/s^2, then zero. (b) omega(t) falls
on a straight line from 125.7 rad/s to zero. (c) theta(t) is a parabola that levels off at 502.7 rad, 80 turns."""

import math

from _m1_08 import Frame

from phb.figlib import FULL, figure, style

W0 = 1200 * 2 * math.pi / 60
TS = 8.0
AL = -W0 / TS
THETA = W0 * TS / 2
assert abs(W0 - 125.66) < 0.01 and abs(AL + 15.71) < 0.01 and abs(THETA - 502.65) < 0.01
assert abs(THETA / (2 * math.pi) - 80.0) < 1e-9

ALT = ("Three graphs against time from 0 to 10 s. (a) The angular acceleration is a flat line at minus 15.7 rad per "
       "second squared until 8 s, then zero. (b) The angular velocity falls on a straight line from 125.7 rad per "
       "second to zero at 8 s, then stays zero. (c) The angle rises on a curve that bends over and levels off at "
       "502.7 rad, 80 turns, at 8 s.")


def omega(t):
    return W0 + AL * t if t < TS else 0.0


def theta(t):
    return W0 * t + 0.5 * AL * t * t if t < TS else THETA


@figure("m1-08-angular-kinematics-graphs", size=(FULL, 1.9), alt=ALT)
def graphs(c):
    w, h, gap = 2.4, 2.1, 1.75
    fa = Frame(c, (0, 10), (-20, 5), (0, 0, w, h))
    fa.axes(xlabel=r"t\ (\mathrm{s})", ylabel=r"\alpha\ (\mathrm{rad/s^2})", xticks=(4, 8), yticks=(-20, -10),
            xat=0, ticksize="footnotesize")
    c.curve([fa(0, AL), fa(TS, AL)], color="accent")
    c.curve([fa(TS, 0), fa(10, 0)], color="accent")
    c.helper(fa(TS, AL), fa(TS, 0))
    c.text((-0.55, h + 0.55), "(a)", pos="right")
    x0 = w + gap
    fb = Frame(c, (0, 10), (0, 140), (x0, 0, x0 + w, h))
    fb.axes(xlabel=r"t\ (\mathrm{s})", ylabel=r"\omega\ (\mathrm{rad/s})", xticks=(4, 8), yticks=(50, 100),
            ticksize="footnotesize")
    c.curve(fb.fn(omega, 0, 10, n=400), color="accent")
    c.point(fb(0, W0), color="accent")
    c.text((x0 - 0.55, h + 0.55), "(b)", pos="right")
    x1 = 2 * (w + gap)
    fc = Frame(c, (0, 10), (0, 560), (x1, 0, x1 + w, h))
    fc.axes(xlabel=r"t\ (\mathrm{s})", ylabel=r"\theta\ (\mathrm{rad})", xticks=(4, 8), yticks=(200, 400),
            ticksize="footnotesize")
    c.curve(fc.fn(theta, 0, 10, n=400), color="accent")
    c.helper(fc(0, THETA), fc(TS, THETA))
    c.label(fc(0, THETA), f"{THETA:.0f}", pos="left", size="footnotesize")
    c.text((x1 - 0.55, h + 0.55), "(c)", pos="right")
