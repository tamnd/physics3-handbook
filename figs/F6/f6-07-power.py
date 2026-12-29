"""F6, Chapter 7, fig:hyp-power. The power of the count test against the signal.

The probability that a count on 4.2 + s reaches the critical count, for s from 0 to 25, from
sims/F6/higgs4l/out/power.csv, for the tests at the level 0.05 (c = 9), at 3 sigma (c = 13) and at 5 sigma
(c = 19). At s = 0 each curve starts at the size of its test. The dots mark s = 8: 0.858, 0.447 and 0.043.
"""
from _f6_07 import CRIT, B, tail, table

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = table("power.csv")
SS = list(T["s"])
assert SS[32] == 8 and [round(T[k][32], 3) for k in ("power05", "power3", "power5")] == [0.858, 0.447, 0.043]
assert abs(T["power3"][48] - tail(13, B + 12)) < 1e-5 and abs(T["power5"][60] - 0.54864) < 1e-5
assert CRIT["power_5sigma"] == 0.0428

ALT = ("Three S-shaped curves of the power from 0 to 1 against the signal from 0 to 25 events. The curve of the "
       "level 0.05 rises first and reaches 0.5 near s of 4.5; the curve of 3 sigma reaches 0.5 near 8.5; the curve "
       "of 5 sigma reaches 0.5 near 14.5 and 0.88 at 20. Dots at s of 8 mark 0.86, 0.45 and 0.04.")


@figure("f6-07-power", size=(FULL, 2.1), aspect="auto", alt=ALT)
def power(c):
    f = ph.Frame(c, (0, 25), (0, 1), box=(0, 0, 4.3, 1.7))
    f.axes("s", "1 - \\beta", "", "", xticks=[0, 5, 10, 15, 20, 25], yticks=[0, 0.5, 1], grid=False, over=0.1)
    c.segment(f(8, 0), f(8, 1), color="light", width=style.GRID)
    for key, color, name, at in (("power05", "muted", "0.05", 2.2), ("power3", "accent", "3\\sigma", 9.5),
                                 ("power5", "ink", "5\\sigma", 17)):
        f.curve((SS, list(T[key])), color=color, width=style.VECTOR)
        f.point(8, float(T[key][32]), r=1.3, color=color)
        y = float(T[key][int(at * 4)])
        if key == "power05":
            c.label(f(at - 0.3, y + 0.05), name, pos="left", size="footnotesize", color=color)
        else:
            c.label(f(at + 0.5, y - 0.04), name, pos="right", size="footnotesize", color=color)
