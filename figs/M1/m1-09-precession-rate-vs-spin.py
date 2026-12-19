"""M1, Chapter 9, fig:precession-rate-vs-spin. Omega = M g d / (I omega) for the wheel of ex:bicycle-wheel-precession
(M = 2.0 kg, k = 0.30 m, d = 0.20 m, g = 9.81 m/s^2). The fast-spin region Omega < omega / 10 begins at
omega = 14.8 rad/s. The example, at f = 10 Hz, has omega = 62.8 rad/s and Omega = 0.347 rad/s."""

import math

from phb.figlib import figure, style, tint

from _m1_09 import Frame

M, K, D, G = 2.0, 0.30, 0.20, 9.81
I = M * K * K
TAU = M * G * D
W_EX = 2 * math.pi * 10
W_FAST = math.sqrt(10 * TAU / I)
assert (round(TAU / (I * W_EX), 3), round(W_FAST, 1)) == (0.347, 14.8)

ALT = ("A graph of the precession rate Omega, 0 to 3 radians per second, against the spin omega, 0 to 80 radians per "
       "second. A hyperbola falls from the top near omega = 7 and flattens toward the omega axis. The region to the "
       "right of omega = 14.8 is tinted and labelled fast spin, Omega less than omega over 10; the curve is solid "
       "there and dashed to its left. A dot at omega = 62.8 and Omega = 0.347 marks the wheel at 10 turns each "
       "second.")


@figure("m1-09-precession-rate-vs-spin", size=(4.77, 2.4), alt=ALT)
def rate(c):
    f = Frame(c, (0, 80), (0, 3), (0, 0, 4.6, 2.4))
    x0, x1 = f(W_FAST, 0), f(80, 3)
    c.region([f(W_FAST, 0), f(80, 0), f(80, 3), f(W_FAST, 3)], color="accent", k=0.9)
    f.axes(xlabel=r"\omega\ (\mathrm{rad/s})", ylabel=r"\Omega\ (\mathrm{rad/s})", xticks=[0, 20, 40, 60, 80],
           yticks=[0, 1, 2, 3])
    c.curve(f.fn(lambda w: TAU / (I * w), TAU / (I * 3), W_FAST), color="accent", dash="dashed")
    c.curve(f.fn(lambda w: TAU / (I * w), W_FAST, 80), color="accent")
    c.text(f(48, 2.45), "fast spin", pos="center", color="mutedtext")
    c.label(f(48, 2.0), r"\Omega < \omega/10", pos="center", color="mutedtext")
    c.point(f(W_EX, TAU / (I * W_EX)), r=2.4)
    c.label(f(W_EX, TAU / (I * W_EX)), r"f = 10\ \mathrm{Hz}", pos="above right", size="footnotesize")
    c.label(f(30, TAU / (I * 30)), r"\Omega = \frac{Mgd}{I\omega}", pos="above right")
