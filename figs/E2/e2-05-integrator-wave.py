"""E2, Chapter 5, fig:opa-integrator-wave. The integrator of ex:opa-slope (R = 10 kohm, C = 100 nF, RC = 1.0 ms) on one
supply of 5.0 V with V_ref = 2.5 V.

(a) Two periods of 100 Hz in the steady state, with no offset: the square wave of +-0.20 V in, and the triangle out,
slope -+200 V/s, 1.0 V from peak to peak, from 2.0 V to 3.0 V about V_ref; the output falls while the input is
positive.
(b) What the worst offset of the MCP6002, V_OS = 4.5 mV [microchip2020mcp6002], adds to the output, from the start.
Without R_p the output is V_OS (1 + t / RC): 4.5 V/s, until it stops 25 mV from the supply, 2.475 V above V_ref, at
t = 0.549 s. With R_p = 1 Mohm, Kirchhoff at the inverting input, C du/dt = V_OS / R - u / R_p with u = v_out - V_OS,
gives v_out = V_OS + V_OS (R_p / R) (1 - exp(-t / (R_p C))): it settles at V_OS (1 + R_p / R) = 0.4545 V with the time
constant R_p C = 0.10 s.
"""

import math

from _e2_05 import V_HI, V_OS_MAX, V_REF

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

R, C, R_P, V_SQ, F = 10e3, 100e-9, 1e6, 0.20, 100.0
RC, TAU = R * C, R_P * C
SLOPE = V_SQ / RC
LIMIT = V_HI - V_REF
T_STOP = (LIMIT / V_OS_MAX - 1) * RC
SETTLE = V_OS_MAX * (1 + R_P / R)
assert abs(SLOPE - 200) < 1e-9 and abs(SLOPE / (2 * F) - 1.0) < 1e-9
assert abs(T_STOP - 0.549) < 0.001 and abs(SETTLE - 0.4545) < 1e-9 and abs(TAU - 0.1) < 1e-12

ALT = ("Two panels. (a) Over 20 milliseconds, a square wave in, plus and minus 0.20 volts, drawn above a triangle out "
       "that runs between 2.0 and 3.0 volts about a dashed line at V ref, 2.5 volts. The triangle falls while the "
       "square is high and rises while it is low. (b) Over 1 second, the voltage that an offset of 4.5 millivolts "
       "adds to the output. A dashed straight line rises at 4.5 volts a second and stops flat at 2.475 volts, the "
       "supply, after 0.55 seconds. A solid curve rises quickly and levels off at 0.45 volts.")


def square(t: float) -> float:
    return V_SQ if (t * F) % 1 < 0.5 else -V_SQ


def triangle(t: float) -> float:
    """The steady triangle about V_ref: it starts at its top, 3.0 V, and falls while the input is positive."""
    ph_ = (t * F) % 1
    return V_REF + 0.5 - SLOPE * ph_ / F if ph_ < 0.5 else V_REF - 0.5 + SLOPE * (ph_ - 0.5) / F


assert abs(triangle(0) - 3.0) < 1e-9 and abs(triangle(0.005) - 2.0) < 1e-9


@figure("e2-05-integrator-wave", size=(FULL, 2.4), panels=2, alt=ALT)
def integrator_wave(a, b):
    # (a) the square wave above and the triangle below, against the time in ms
    top = ph.Frame(a, (0, 20), (-0.3, 0.3), box=(0, 1.38, 2.0, 1.9))
    top.axes("", r"v_\mathrm{in}", "", "V", xticks=[0, 10, 20], xticklabels=["", "", ""], yticks=[-0.2, 0, 0.2],
             yticklabels=["-0.2", "0", "0.2"], grid=False, xat=0)
    xs, ys = [], []
    for k in range(4):
        t0 = 5 * k
        xs += [t0, t0 + 5]
        ys += [square(t0 / 1e3)] * 2
    top.curve((xs, ys), color="ink")
    for k in range(1, 4):
        a.path([top(5 * k, -V_SQ), top(5 * k, V_SQ)], color="ink", width=style.CURVE)
    bot = ph.Frame(a, (0, 20), (1.8, 3.2), box=(0, 0, 2.0, 0.95))
    bot.axes("t", r"v_\mathrm{out}", "ms", "V", xticks=[0, 10, 20], yticks=[2.0, 2.5, 3.0],
             yticklabels=["2.0", "2.5", "3.0"], grid=False)
    a.path([bot(0, V_REF), bot(20, V_REF)], color="ink", width=style.CTRL, dash="dashed")
    a.label(bot(20, V_REF), r"V_\mathrm{ref}", pos="right", size="footnotesize")
    bot.curve(lambda t: triangle(t / 1e3), 0, 20, n=401)
    a.caption = "two periods, no offset"
    # (b) what the offset adds, over 1 s
    f = ph.Frame(b, (0, 1), (0, 2.8), box=(0, 0, 2.0, 1.9))
    f.axes("t", r"v_\mathrm{out} - V_\mathrm{ref}", "s", "V", xticks=[0, 0.5, 1], xticklabels=["0", "0.5", "1"],
           yticks=[0, 0.45, 2.475], yticklabels=["0", "0.45", "2.475"], grid=False)
    f.curve(lambda t: min(LIMIT, V_OS_MAX * (1 + t / RC)), 0, 1, n=400, dash="dashed")
    f.curve(lambda t: V_OS_MAX + V_OS_MAX * R_P / R * (1 - math.exp(-t / TAU)), 0, 1, n=400)
    b.label(f(T_STOP, LIMIT), r"\mathrm{no}\ R_\mathrm{p}", pos="below right", size="footnotesize", gap=4)
    b.label(f(0.6, SETTLE), r"R_\mathrm{p} = 1\ \mathrm{M}\Omega", pos="above", size="footnotesize", gap=4)
    b.caption = r"the offset of 4.5 mV, over 1 s"
