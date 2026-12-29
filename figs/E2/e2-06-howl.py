"""E2, Chapter 6, fig:fbk-howl. The loop gain of eq:fbk-howl, the gain K = 1.05 at 1 m and the peak of the band
(2.5 kHz, Q = 1.5), the level that falls as 1/d and the delay d/c, at the pitches where its phase is a whole number of
turns (_e2_06.allowed), on the curve of the band. (a) d = 1.0 m: pitches about 320 Hz apart, 2407 Hz wins with |L| =
1.043, and 2730 Hz has 1.015. (b) d = 0.50 m: 2717 Hz wins with 2.04.
"""

from _e2_06 import K_HOWL, allowed, band, howl_loop, winner

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LO, HI = 1000.0, 4500.0
CASES = []
for _d in (1.0, 0.5):
    _w, _lw = winner(_d)
    CASES.append((_d, [f for f in allowed(_d) if LO <= f <= HI], _w, _lw))
assert abs(CASES[0][2] - 2407) < 1 and abs(CASES[1][2] - 2717) < 1 and abs(CASES[1][3] - 2.04) < 0.005
assert [round(f) for f in CASES[0][1] if 1700 < f < 3100] == [1760, 2085, 2407, 2730, 3057]
assert [round(f) for f in CASES[1][1] if f < 3400] == [1484, 2110, 2717, 3351]
assert abs(abs(howl_loop(2730.0, 1.0)) - 1.015) < 0.001

ALT = ("Two graphs of the size of the loop gain against the pitch from 1 to 4.5 kilohertz. In each a dashed hump, "
       "the band, peaks at 2.5 kilohertz, and a dashed level line marks 1. Thin stems end in dots at the allowed "
       "pitches. In the first, for 1.0 metre, the hump peaks just above 1 and the dots lie about 320 hertz apart; the "
       "dot at 2407 hertz, the highest, is coloured and marked 1.043. In the second, for 0.50 metre, the hump peaks "
       "near 2.1, the dots lie about 630 hertz apart, and the dot at 2717 hertz is coloured and marked 2.04.")


@figure("e2-06-howl", size=(FULL, 2.1), panels=2, alt=ALT)
def howl(a, b):
    for c, (d, pitches, w, lw), name in zip((a, b), CASES, ("at 1.0 m", "at 0.50 m")):
        f = ph.Frame(c, (1, 4.5), (0, 2.4), box=(0, 0, 2.1, 1.5))
        f.axes("f", "|L|", "kHz", "", xticks=[1, 2, 3, 4], xticklabels=["1", "2", "3", "4"], yticks=[0, 1, 2],
               yticklabels=["0", "1", "2"], grid=False)
        c.path([f(1, 1), f(4.5, 1)], color="muted", dash="dashed", width=style.CTRL)
        f.curve(lambda x, d=d: K_HOWL / d * abs(band(1e3 * x)), 1, 4.5, n=300, color="ink", dash="dashed",
                width=style.CTRL)
        for p in pitches:
            lp = abs(howl_loop(p, d))
            win = abs(p - w) < 1e-6
            c.path([f(p / 1e3, 0), f(p / 1e3, lp)], color="accent" if win else "ink", width=style.CTRL)
            f.point(p / 1e3, lp, r=1.8 if win else 1.3, color="accent" if win else "ink")
        c.label(f(w / 1e3, lw), rf"{w:.0f}\ \mathrm{{Hz}},\ {lw:.{3 if lw < 1.5 else 2}f}", pos="above",
                size="footnotesize", color="accent", gap=3)
        c.caption = name
