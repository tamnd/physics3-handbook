"""B1, Chapter 9, fig:mus-beats, Section 5 (scales). Two pure tones of 440 Hz and 443 Hz, of one amplitude A, over
one second, and their sum. Each wave has far too many cycles to draw, so each is drawn as its envelope: a band between
+A and -A for each tone, and a band between +-2A |cos(pi f_b t)| for the sum, with f_b = 443 - 440 = 3 Hz
(eq:mus-beats). The sum is loudest at t = 0, 1/3, 2/3 and 1 s, and silent at 1/6, 1/2 and 5/6 s."""

import math

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("Three horizontal bands over a time axis from 0 to 1 second. The top band, labelled 440 Hz, and the middle "
       "band, labelled 443 Hz, have the same constant height. The bottom band, labelled sum, is twice as tall at "
       "0, at one third, at two thirds and at 1 second, and pinches to nothing at one sixth, one half and five "
       "sixths of a second.")

F1, F2 = 440.0, 443.0
FB = F2 - F1
A = 0.32
YS = {"a": 2.7, "b": 1.6, "sum": 0.0}
assert FB == 3.0


def env(t):
    return 2 * A * abs(math.cos(math.pi * FB * t))


assert all(env(t) < 1e-9 for t in (1 / 6, 1 / 2, 5 / 6)) and all(abs(env(t) - 2 * A) < 1e-9 for t in (0, 1 / 3, 1))


def band(c, y, half):
    ts = [k / 300 for k in range(301)]
    up = [(t, y + half(t)) for t in ts]
    low = [(t, y - half(t)) for t in ts]
    c.region(up + low[::-1], color="accent", k=0.55)
    c.curve(up, color="accent", width=0.6)
    c.curve(low, color="accent", width=0.6)


@figure("b1-09-beats", size=(4.4, 2.7), aspect="auto", alt=ALT)
def beats(c):
    ph.plot_frame(c, 0, 1.0, -0.8, 3.25, x="t", xunit="s", y="", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0], yticks=[],
                  grid=False)
    band(c, YS["a"], lambda t: A)
    band(c, YS["b"], lambda t: A)
    band(c, YS["sum"], env)
    c.text((1.0, YS["a"] + A), "440 Hz", pos="above left")
    c.text((1.0, YS["b"] + A), "443 Hz", pos="above left")
    c.text((1.0, YS["sum"] + 2 * A), "sum", pos="above left")
