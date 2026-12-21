"""M2, Chapter 9, fig:fou-lab-whistle-string. Simulated readings of lab:fou-voice-spectrum, not a measurement. (a) The
full width at half height of the Hann peak of the model whistle (_m2_09) against one over the length of the piece,
for pieces of 0.02 to 0.5 s, with the line f_w = 2/t_w of a steady tone (dashed). (b) The levels of the harmonics 1
to 10 of the plucked string, in dB below the strongest (bars), and the ideal levels |sin(n pi/4)|/n of a pluck at a
quarter of the length (hollow dots), with the missing harmonics 4 and 8 at the bottom."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_09 import LAB_WINDOWS, lab_string, lab_width

ALT = ("(a) Five dots of the width of the whistle peak against one over the length of the piece, from 2 to 50 per "
       "second, rising from about 4.6 to 100 hertz. A dashed line through the origin with the slope 2 passes "
       "through four of them; the dot at 2 per second sits a little above it. (b) Ten bars, the levels of the "
       "harmonics 1 to 10 of the string, from 0 decibels for the first down to about minus 20. The bars of the "
       "harmonics 4 and 8 are much shorter than their neighbours, near minus 32 and minus 35 decibels. Hollow dots "
       "for the ideal levels sit close to the tops of the other bars, and at the bottom for 4 and 8.")


@figure("m2-09-lab-whistle-string", size=(FULL, 2.6), panels=2, share=False, alt=ALT)
def lab_whistle_string(a, b):
    fa = ph.Frame(a, (0, 55), (0, 110), box=(0, 0, 4.2, 3.4))
    fa.axes("1/t_w", "f_w", "s^{-1}", "Hz", xticks=[0, 10, 20, 30, 40, 50], yticks=[0, 25, 50, 75, 100], grid=True)
    fa.curve(lambda u: 2 * u, 0, 55, color="ink", width=style.CONSTR, dash="dashed")
    for tw in LAB_WINDOWS:
        fa.point(1 / tw, lab_width(tw), color="accent", r=1.9)
    a.label(fa(46, 92), "f_w = 2/t_w", pos="left", gap=4)
    a.caption = "the whistle"
    fb = ph.Frame(b, (0.3, 10.7), (-40, 2), box=(0, 0, 4.2, 3.4))
    fb.axes("n", "\\text{level}", "", "dB", xticks=list(range(1, 11)), yticks=[-40, -30, -20, -10, 0], grid=True)
    for n, v in enumerate(lab_string(), start=1):
        b.segment(fb(n, -40), fb(n, v), color="accent", width=style.VECTOR * 2.2)
        s = abs(math.sin(n * math.pi / 4)) / n
        ideal = 20 * math.log10(s / math.sin(math.pi / 4)) if s > 1e-9 else -40
        fb.point(n, max(ideal, -40), color="ink", hollow=True, r=1.7)
    b.caption = "the string"
