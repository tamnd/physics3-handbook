"""S14, Chapter 4, fig:ffa-moon-earth (moving figure ffa-moon-earth). The same drop of APOLLO_H = 1.131 m from rest on
the Earth (g = 9.81 m/s^2) and on the Moon (g_M = 1.62 m/s^2, NASA Moon Fact Sheet), side by side.

Each panel is a strobe spread along the time axis: a ball at the height y = h - g t^2 / 2 every 0.1 s, on the same
scales, with the faint curve of the motion. The ball lands at t = sqrt(2h/g): 0.480 s on the Earth and 1.18 s on the
Moon, a ratio of sqrt(9.81/1.62) = 2.46. The moving version lets the reader set the height.
"""

import math

from _s14_04b import APOLLO_H, EARTH_T, G_EARTH, G_MOON, MOON_T

from phb.figlib import figure, style
from phb.figlib import physics as ph

assert f"{EARTH_T:.3f} {MOON_T:.2f} {MOON_T / EARTH_T:.2f}" == "0.480 1.18 2.46"

ALT = ("Two graphs side by side with the same scales: the height y in metres, from 0 to 1.2, against the time t in "
       "seconds, from 0 to 1.3. Each shows a ball every 0.1 s, starting at 1.13 m. (a) On the Earth the balls drop "
       "fast and the ball lands at 0.480 s, after five images. (b) On the Moon the balls drop slowly and the ball "
       "lands at 1.18 s, after twelve images.")


def drop(c, g, t_end, words, label):
    f = ph.Frame(c, (0, 1.45), (0, 1.25))
    f.axes("t", "y", "s", "m", xticks=[0, 0.5, 1.0], yticks=[0, 0.5, 1.0], xticklabels=["0", "0.5", "1.0"],
           yticklabels=["0", "0.5", "1.0"], over=(0.08, 0.08))
    f.curve(lambda t: APOLLO_H - 0.5 * g * t * t, 0, t_end, color="muted", width=style.CTRL)
    k = 0
    while k * 0.1 < t_end:
        t = k * 0.1
        c.point(f(t, APOLLO_H - 0.5 * g * t * t), color="accent", r=3.0)
        k += 1
    c.point(f(t_end, 0.0), color="accent", r=3.0, hollow=True)
    c.label(f(t_end, 0.0), label, pos="above right", gap=4)
    c.text(f(1.25, 1.2), words, pos="left", gap=0)
    return f


@figure("s14-04-moon-earth", size=(5.1, 2.3), panels=2, aspect="auto", alt=ALT)
def moon_earth(a, b):
    drop(a, G_EARTH, math.sqrt(2 * APOLLO_H / G_EARTH), "Earth", r"0.480\,\mathrm{s}")
    drop(b, G_MOON, math.sqrt(2 * APOLLO_H / G_MOON), "Moon", r"1.18\,\mathrm{s}")
