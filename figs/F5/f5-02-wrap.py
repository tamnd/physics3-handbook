"""F5, Chapter 2, fig:flt-wrap. The wrap of a signed integer.

(a) The sixteen values of a signed integer of 4 bits in two's complement, placed round a wheel in the order of
their bit patterns: adding 1 to 7 (0111) gives the pattern 1000, which means -8. (b) A counter of type int16 that
starts at 0 and adds 1 at each step: it climbs to 32767, wraps to -32768 and climbs again, as Example_wrap of
examples/F5/floats shows for one step.
"""

import math

from _f5_02 import wrap16

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert wrap16(32767 + 1) == -32768 and wrap16(65536) == 0

ALT = ("(a) A circle with sixteen numbers round it: 0 at the top, then 1 to 7 going clockwise down the right side, "
       "then -8 at the bottom and -7 to -1 coming back up the left side. The patterns 0000, 0111, 1000 and 1111 are "
       "written inside next to 0, 7, -8 and -1. A curved arrow from 7 to -8 is labelled plus 1. (b) A graph of the "
       "value held against the count, from 0 to 150000. A sawtooth climbs in straight lines from 0 to 32767, drops to "
       "-32768, and climbs again; it drops at 32768 and 98304. Dashed lines mark 32767 and -32768.")

R = 0.62
SHOWN = {0: ("0000", "below right"), 7: ("0111", "above right"), -8: ("1000", "above left"),
         -1: ("1111", "below left")}


@figure("f5-02-wrap", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def wrap(a, b):
    cx, cy = 1.15, 0.95
    a.circle((cx, cy), R, color="ink", width=style.VECTOR)
    for k in range(16):
        v = k if k < 8 else k - 16
        ang = math.pi / 2 - 2 * math.pi * k / 16
        p = (cx + R * math.cos(ang), cy + R * math.sin(ang))
        a.point(p, r=1.4)
        a.label((cx + (R + 0.17) * math.cos(ang), cy + (R + 0.17) * math.sin(ang)), str(v), pos="center")
        if v in SHOWN:
            a.text((cx + (R - 0.16) * math.cos(ang), cy + (R - 0.16) * math.sin(ang)), SHOWN[v][0],
                   pos=SHOWN[v][1], color="accent")
    arc = [math.pi / 2 - 2 * math.pi * (7.15 + 0.7 * j / 20) / 16 for j in range(21)]
    a.path([(cx + (R + 0.36) * math.cos(t), cy + (R + 0.36) * math.sin(t)) for t in arc], color="accent",
           width=style.VECTOR, arrow="->")
    a.label((cx + (R + 0.5) * math.cos(arc[10]), cy + (R + 0.5) * math.sin(arc[10])), "+1", pos="center",
            color="accent")
    a.caption = "4 bits"

    f = ph.Frame(b, (0, 150000), (-42000, 42000), box=(0, 0, 2.3, 1.7))
    f.axes("\\text{count}", "\\text{value}", "", "", xticks=[0, 50000, 100000, 150000],
           xticklabels=["0", "50\\,000", "100\\,000", "150\\,000"], yticks=[-32768, 0, 32767],
           yticklabels=["-32\\,768", "0", "32\\,767"], grid=False, xat=-42000)
    for lo in (0, 32768, 98304):
        hi = min(lo + (32767 if lo == 0 else 65535), 150000)
        b.segment(f(lo, wrap16(lo)), f(hi, wrap16(hi)), color="ink", width=style.VECTOR)
    for x in (32768, 98304):
        b.segment(f(x - 1, 32767), f(x, -32768), color="ink", width=style.CONSTR, dash="dotted")
    b.segment(f(0, 32767), f(150000, 32767), color="accent", width=style.CONSTR, dash="dashed")
    b.segment(f(0, -32768), f(150000, -32768), color="accent", width=style.CONSTR, dash="dashed")
    b.caption = "int16 counter"
