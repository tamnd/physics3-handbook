"""B1, Chapter 12, fig:saf-head-drop, Section 3 (helmets). The spring model for a head of 4.7 kg that hits a flat
surface at 5.42 m/s: a half sine of peak v w and duration pi / w, w = sqrt(k / m). With a helmet, k = 253 N/mm
(mills2003): 128 g for 13.5 ms. Without one, the headform with its scalp, k = 2800 N/mm: 427 g for 4.1 ms. The
dashed line is the limit of EN 1078, 250 g. Both pulses have the area 5.42 m/s."""

import math

import numpy as np

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_12 import G, HEAD, V_DROP, half_sine


def pulse(k):
    w = math.sqrt(k / HEAD)
    return V_DROP * w, math.pi / w


HELMET, BARE = pulse(2.53e5), pulse(2.8e6)
assert round(HELMET[0] / G) == 128 and round(HELMET[1] * 1000, 1) == 13.5
assert round(BARE[0] / G) == 427 and round(BARE[1] * 1000, 1) == 4.1

ALT = ("A graph of the deceleration in units of g, 0 to 450, against the time in milliseconds, 0 to 15. A tall "
       "narrow hump labelled no helmet rises to about 427 at 2 ms and ends at about 4 ms. A low wide hump labelled "
       "helmet rises to about 128 near 7 ms and ends at about 13.5 ms. A dashed horizontal line at 250 is "
       "labelled EN 1078 limit.")


@figure("b1-12-head-drop", size=(4.7, 2.5), aspect="auto", alt=ALT)
def head_drop(c):
    ph.plot_frame(c, 0, 15, 0, 460, x="t", y=r"a/g", xunit="ms", xticks=[0, 3, 6, 9, 12, 15],
                  yticks=[0, 100, 200, 300, 400], grid=False)
    c.segment((0, 250), (15, 250), color="muted", width=0.6, dash="dashed")
    c.text((14.8, 250), "EN 1078 limit", pos="above left", halo=True)
    for (peak, dur), name, col, pos in ((BARE, "no helmet", "ink", "right"), (HELMET, "helmet", "accent", "above")):
        t, a = half_sine(peak, dur)
        c.curve(np.stack([t * 1000, a / G], axis=1), color=col, width=1.2)
        x = dur * 500 + (1.0 if name == "no helmet" else 0.0)
        c.text((x, peak / G * (0.85 if name == "no helmet" else 1.0)), name, pos=pos, color=col, halo=True)
