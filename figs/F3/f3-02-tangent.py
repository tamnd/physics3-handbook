"""F3, Chapter 2, fig:ser-tangent. A chord turns into the tangent as Delta t shrinks.

The car is at x = 2t + 0.5t^2 m. From t = 2 s, the chord with Delta t = 2 s has the slope 5 m/s and the lighter chord
with Delta t = 1 s the slope 4.5 m/s; the tangent at t = 2 s (accent) has the slope v = 4 m/s, the limit of the
chords (asserted, with the chord for Delta t = 1e-6 s).
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

T0, DT1, DT2 = 2.0, 2.0, 1.0


def x(t: float) -> float:
    return 2 * t + 0.5 * t ** 2


def chord(dt: float) -> float:
    return (x(T0 + dt) - x(T0)) / dt


V = 2 + T0                                  # dx/dt at T0
assert abs(chord(DT1) - 5.0) < 1e-12 and abs(chord(DT2) - 4.5) < 1e-12 and V == 4.0
assert abs(chord(1e-6) - V) < 1e-5

ALT = ("A graph of the position x in metres against the time t in seconds, from 0 to 6 seconds: a curve that rises "
       "faster and faster. Two points on it, at t = 2 and t = 4 seconds, are joined by a chord labelled slope delta x "
       "over delta t; a dashed step under the chord marks delta t across and delta x up. A lighter chord joins t = 2 "
       "to t = 3 seconds and is less steep. The tangent at t = 2 seconds is a straight line that touches the curve "
       "there; it is labelled slope v of t.")


@figure("f3-02-tangent", size=(4.0, 2.7), alt=ALT)
def tangent(c):
    f = ph.Frame(c, (0, 6), (0, 32), box=(0, 0, 7.2, 4.8))
    f.axes("t", "x", "s", "m", xticks=range(7), yticks=[0, 10, 20, 30])
    f.curve(x, 0, 6, color="ink")
    t1, t2 = T0 + DT1, T0 + DT2
    c.segment(f(T0, x(T0)), f(t1, x(t1)), color="ink", width=style.VECTOR)
    c.segment(f(T0, x(T0)), f(t2, x(t2)), color="muted", width=style.VECTOR)
    c.segment(f(0.6, x(T0) + V * (0.6 - T0)), f(5.6, x(T0) + V * (5.6 - T0)), color="accent", width=style.CURVE)
    c.segment(f(T0, x(T0)), f(t1, x(T0)), color="muted", width=style.CTRL, dash="dashed")
    c.segment(f(t1, x(T0)), f(t1, x(t1)), color="muted", width=style.CTRL, dash="dashed")
    c.label(f((T0 + t1) / 2, x(T0)), "\\Delta t", pos="below", gap=2)
    c.label(f(t1, (x(T0) + x(t1)) / 2), "\\Delta x", pos="right", gap=2)
    for t in (T0, t2, t1):
        f.point(t, x(t), r=2.0)
    c.text(f(3.0, 13.0), "slope $\\Delta x/\\Delta t$", pos="left")
    c.text(f(5.0, 14.0), "slope $v(t)$", pos="right", color="accent")
