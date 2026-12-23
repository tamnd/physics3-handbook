"""F2, Chapter 12, fig:sys-lab-sound. Part B of lab:sys-corrections: the time of fall read by the phone against the
height of the phone, simulated readings.

The ten simulated times LB_T at each phone height LB_HP (the floor, half way, the table of Chapter 8) as small grey
dots, spread sideways to the left, their means LB_M with the standard uncertainties LB_UM as coloured dots with bars, and the
weighted line t = a + b h_p. Its slope is 2/c_s. The dashed vertical line marks h_p = H/2, where the sound of the
release and that of the impact travel equally far, so the line there gives the time of fall t_f.
"""

import numpy as np

from _f2_12 import LB_A, LB_B, LB_H, LB_HP, LB_M, LB_T, LB_TF, LB_UM

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert all(443 < 1e3 * t < 458 for v in LB_T for t in v)
assert [f"{1e3 * m:.1f}" for m in LB_M] == ["447.1", "451.2", "454.3"] and f"{1e3 * LB_TF:.1f}" == "450.9"

ALT = ("Time in milliseconds, from 440 to 460, against the height of the phone in metres, from 0 to 1. At each of "
       "the heights 0, 0.5 and 1 ten small grey dots to the left spread over a few milliseconds, and a coloured dot with a short "
       "bar marks their mean: 447.1, 451.2 and 454.3. A straight line rises through the three means. A dashed "
       "vertical line at 0.5 is labelled H over 2, and a hollow circle on the line there marks 450.9.")


def bar(c, f, x, lo, hi, color="accent"):
    p, q = f(x, lo), f(x, hi)
    c.segment(p, q, color=color, width=style.VECTOR)
    for y in (p[1], q[1]):
        c.segment((p[0] - 0.035, y), (p[0] + 0.035, y), color=color, width=style.VECTOR)


@figure("f2-12-lab-sound", size=(FULL, 2.4), aspect="auto", alt=ALT)
def sound(c):
    f = ph.Frame(c, (-0.22, 1.1), (440, 460), box=(0, 0, 4.0, 1.9))
    f.axes(r"h_\mathrm{p}", r"\bar{t}", r"\mathrm{m}", r"\mathrm{ms}", xticks=(0, 0.5, 1.0),
           yticks=(440, 445, 450, 455, 460), grid=False, over=0.1)
    c.segment(f(LB_H / 2, 440), f(LB_H / 2, 460), color="muted", width=style.CTRL, dash="dashed")
    c.label(f(LB_H / 2, 459), r"H/2", pos="right", gap=3)
    c.segment(f(-0.05, 1e3 * (LB_A - 0.05 * LB_B)), f(1.08, 1e3 * (LB_A + 1.08 * LB_B)), color="accent",
              width=style.CURVE)
    for h, v, m, u in zip(LB_HP, LB_T, LB_M, LB_UM):
        for k, t in enumerate(v):
            f.point(h - 0.19 + 0.014 * k, 1e3 * t, color="muted", r=1.0)
        bar(c, f, h, 1e3 * (m - u), 1e3 * (m + u))
        f.point(h, 1e3 * m, color="accent", r=1.8)
    c.point(f(LB_H / 2, 1e3 * LB_TF), color="ink", hollow=True, r=2.4)
