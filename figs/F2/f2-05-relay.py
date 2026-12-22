"""F2, Chapter 5, fig:bdg-relay (ex:bdg-relay). Three timekeepers.

(a) The three legs of the relay on one time axis from 0 to 40 s, as three bars of 12.84 s, 13.07 s and 12.91 s,
each timed by its own stopwatch; a bracket gives the total 38.82 s. (b) The uncertainties in s, as horizontal bars:
one bar of 0.050 s for each leg, the combined standard uncertainty 0.0866 s (accent), the plain sum 0.150 s (dashed
outline) and the error of 0.0019 s that three watches 50 ppm fast would share. The asserts check the printed numbers.
"""

import math

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

LEGS = [12.84, 13.07, 12.91]
U = 0.05
TOTAL = sum(LEGS)
UC = math.sqrt(3 * U ** 2)
SHARED = TOTAL * 50e-6
assert f"{TOTAL:.2f}" == "38.82" and f"{UC:.4f}" == "0.0866" and f"{SHARED:.4f}" == "0.0019"
assert round(3 * U / UC, 3) == round(math.sqrt(3), 3)

ALT = ("Two panels. (a) A time axis from 0 to 40 seconds with three bars end to end, in steps going down, labelled "
       "12.84, 13.07 and 12.91; a bracket below them gives the total, 38.82 seconds. (b) Six horizontal bars on an "
       "axis from 0 to 0.16 seconds: leg 1, leg 2 and leg 3 at 0.050 each, u c at 0.0866, the plain sum as a "
       "dashed outline at 0.150, and a very short bar for a shared clock error at 0.0019.")


@figure("f2-05-relay", size=(FULL, 2.2), panels=2, share=False, ratios=(1.0, 1.0), alt=ALT)
def relay(a, b):
    f = ph.Frame(a, (0, 40), (0, 2), box=(0, 0, 2.6, 1.6))
    a.path([f(0, 0), f(40, 0) + (0.15, 0)], color="ink", width=style.AXIS, arrow="->")
    for t in (0, 10, 20, 30, 40):
        a.tick(f(t, 0), (0, 1))
        a.label(f(t, 0), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    a.label(f(40, 0) + (0.15, 0), r"t\ (\mathrm{s})", pos="right", gap=3)
    t0 = 0.0
    for k, leg in enumerate(LEGS):
        y = 1.6 - 0.45 * k
        a.polygon([f(t0, y - 0.15), f(t0 + leg, y - 0.15), f(t0 + leg, y + 0.15), f(t0, y + 0.15)],
                  color="muted", width=style.CTRL, fill=tint("muted", 0.4 + 0.2 * k))
        a.label(f(t0 + leg / 2, y + 0.15), f"{leg:.2f}", pos="above", gap=2, size="footnotesize", tick=True)
        t0 += leg
    a.arrow(f(0, 0.45), f(TOTAL, 0.45), both=True, color="accent", width=style.VECTOR)
    a.label(f(TOTAL / 2, 0.45), f"{TOTAL:.2f}\\ \\mathrm{{s}}", pos="above", gap=2, color="accent")
    a.caption = "the three legs"
    g = ph.Frame(b, (0, 0.16), (0, 6), box=(0, 0, 2.3, 2.0))
    g.axes("u", "", "s", "", xticks=[0, 0.05, 0.10, 0.15], yticks=[], grid=False, over=0.15)
    rows = [(r"\text{leg 1}", U, "muted", "solid", "0.050"), (r"\text{leg 2}", U, "muted", "solid", "0.050"),
            (r"\text{leg 3}", U, "muted", "solid", "0.050"), (r"u_\mathrm{c}", UC, "accent", "solid", "0.0866"),
            (r"\text{plain sum}", 3 * U, "muted", "dashed", "0.150"),
            (r"\text{shared}", SHARED, "muted", "solid", "0.0019")]
    for j, (name, v, col, dash, txt) in enumerate(rows):
        y = 5.5 - j
        b.polygon([g(0, y - 0.3), g(v, y - 0.3), g(v, y + 0.3), g(0, y + 0.3)], color=col, width=style.CTRL,
                  fill="white" if dash == "dashed" else tint(col, 0.55), dash=dash)
        b.label(g(0, y), name, pos="left", gap=4)
        b.label(g(v, y), txt, pos="right", gap=3, size="footnotesize", tick=True)
    b.caption = "the uncertainties"
