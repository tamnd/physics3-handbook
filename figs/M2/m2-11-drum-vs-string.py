"""M2, Chapter 11, fig:wsp-drum-vs-string. The frequencies of the modes as multiples of the lowest one: a string fixed
at both ends (1, 2, 3, 4: harmonics) against an ideal circular drum head (j_mn/j_01 = 1, 1.593, 2.136, 2.295, 2.653,
2.917, 3.155, 3.500, 3.598, 3.647 up to 4). Dotted lines mark the whole numbers, where a harmonic would sit."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_11d import drum_ratios

DRUM = drum_ratios(4.0)
assert len(DRUM) == 10 and [k for k, _ in DRUM[:6]] == [(0, 1), (1, 1), (2, 1), (0, 2), (3, 1), (1, 2)]
assert f"{DRUM[-1][1]:.3f}" == "3.647"

ALT = ("Two rows of spikes on one scale of frequency divided by the lowest frequency, from 0 to 4. Top row, a string: "
       "spikes at exactly 1, 2, 3 and 4, on the dotted lines of the whole numbers. Bottom row, a drum: spikes at 1, "
       "1.59, 2.14, 2.30, 2.65, 2.92, 3.16, 3.50, 3.60 and 3.65. Only the first sits on a whole number, and above 3 "
       "the spikes crowd together.")


@figure("m2-11-drum-vs-string", size=(FULL, 1.9), alt=ALT)
def drum_vs_string(c):
    f = ph.Frame(c, (0, 4.3), (0, 2.4), box=(0, 0, 5.2, 2.0))
    f.axes("f/f_1", "", xticks=(0, 1, 2, 3, 4), yticks=(), grid=False)
    for x in (1, 2, 3, 4):
        c.path([f(x, 0), f(x, 2.4)], color="mutedtext", width=style.CONSTR, dash="dotted", layer=0)
    for x in (1, 2, 3, 4):
        c.path([f(x, 1.35), f(x, 2.15)], color="ink", width=1.6)
    c.path([f(0, 1.35), f(4.3, 1.35)], color="muted", width=style.CONSTR)
    for (m, n), x in DRUM:
        c.path([f(x, 0), f(x, 0.85)], color="accent", width=1.6)
    for (m, n), x in DRUM[:6]:
        c.label(f(x, 0.85), f"{m}{n}", pos="above", size="footnotesize", gap=1.5, color="accent")
    c.text(f(0.1, 1.75), "string", pos="right")
    c.text(f(0.1, 0.45), "drum", pos="right", color="accent")
