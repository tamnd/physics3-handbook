"""S15, Chapter 13, fig:flu-tap (sec:flu-continuity). The stream from a tap, drawn to scale in centimetres: 1.0 cm
across at the tap at 0.50 m/s, and 0.58 cm across at 1.49 m/s after a fall of 10 cm (TAP_* of _s15_13b.py). The
width at each level comes from v^2 = v0^2 + 2 g y and A v the same (tap_width).
"""

from _s15_13b import TAP_D, TAP_H, TAP_V, tap_width

from phb.figlib import figure, style

assert (f"{TAP_V:.2f}", f"{100 * TAP_D:.2f}", f"{100 * TAP_H:.0f}") == ("1.49", "0.58", "10")

N = 40
WATER = "series1!25"

ALT = ("A tap at the top, with a stream of water falling from it, drawn to scale. Beside the top of the stream: d 0 "
       "equals 1.0 cm and v 0 equals 0.50 m/s. The stream narrows as it falls, fast at first and then more slowly. "
       "Beside its lower end: d equals 0.58 cm and v equals 1.49 m/s. A double arrow on the left, marked 10 cm, "
       "spans the fall from the tap to the lower end.")


@figure("s15-13-tap", size=(2.5, 2.6), alt=ALT)
def tap_fig(c):
    ys = [100 * TAP_H * i / N for i in range(N + 1)]                 # cm below the tap
    right = [(50 * tap_width(y / 100), -y) for y in ys]              # half the width, in cm
    left = [(-x, y) for x, y in right[::-1]]
    c.path(right + left, color=None, closed=True, fill=WATER)
    c.path(right, color="series1", width=style.CTRL)
    c.path(left, color="series1", width=style.CTRL)
    c.path([(-0.75, 0.0), (0.75, 0.0), (0.75, 0.9), (-0.75, 0.9)], color="ink", width=style.CTRL, closed=True,
           fill="muted!30")
    c.path([(-3.2, 0.9), (0.75, 0.9), (0.75, 1.8), (-3.2, 1.8)], color="ink", width=style.CTRL, closed=True,
           fill="muted!30")
    c.label((0.9, -0.6), r"d_0 = 1.0\,\mathrm{cm}", pos="right", gap=3)
    c.label((0.9, -1.9), r"v_0 = 0.50\,\mathrm{m/s}", pos="right", gap=3)
    c.label((0.6, -8.7), r"d = 0.58\,\mathrm{cm}", pos="right", gap=3)
    c.label((0.6, -10.0), r"v = 1.49\,\mathrm{m/s}", pos="right", gap=3)
    c.path([(-0.8, -10.0), (-1.7, -10.0)], color="muted", width=style.CONSTR, dash="dashed")
    c.path([(-1.5, 0.0), (-1.5, -10.0)], color="muted", width=style.CONSTR, arrow="<->")
    c.label((-1.5, -5.0), r"10\,\mathrm{cm}", pos="left", gap=3)
    c.view(-4.6, 7.0, -10.8, 2.0)
