"""M2, Chapter 12, fig:itf-predict-loudness. (a) One speaker plays a steady tone of 1.00 kHz; a sound meter at P, 3 m in front of
it, reads the intensity I_1. (b) A second, equal speaker is placed beside the first and plays the same tone in step
with it; the two are 0.5 m apart, and P is now on the line midway between them, 3 m in front. A second meter Q is
1.10 m to the side of P (there r2 - r1 = 0.1716 m, half a wavelength of 1.00 kHz). The question: what do P and Q read?"""

from phb.figlib import FULL, figure, style

from _m2_12a import speaker

ALT = ("Two top views side by side. Left: one loudspeaker, and a dot P three metres in front of it, labelled I sub 1. "
       "Right: two equal loudspeakers half a metre apart that play the same tone, a dot P three metres in front of "
       "the point midway between them, and a dot Q a little to the side of P. Both P and Q carry a question mark.")


@figure("m2-12-predict-loudness", size=(FULL, 2.0), panels=2, alt=ALT)
def predict(a, b):
    for c in (a, b):
        c.path([(-1.6, -0.6), (1.6, -0.6)], color="muted", width=style.CONSTR)
    speaker(a, (0, 0), size=0.32)
    a.path([(0, 0.15), (0, 3)], color="muted", width=style.CTRL, dash="dashed")
    a.point((0, 3), "P", pos="left", r=2.2)
    a.label((0, 3), "I_1", pos="right", color="accent")
    a.caption = "one speaker"
    speaker(b, (-0.25, 0), size=0.32)
    speaker(b, (0.25, 0), size=0.32)
    b.path([(0, 0.15), (0, 3)], color="muted", width=style.CTRL, dash="dashed")
    b.point((0, 3), "P", pos="left", r=2.2)
    b.label((0, 3), "?", pos="right", color="accent")
    b.point((1.1, 3), "Q", pos="above", r=2.2)
    b.label((1.1, 3), "?", pos="right", color="accent")
    b.caption = "two speakers, the same tone"
