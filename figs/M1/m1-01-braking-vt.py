"""M1, Chapter 1, fig:braking-vt. The stopping of a car at 50 km/h, with the same car at 60 km/h dashed.

50 km/h = 13.9 m/s: 1.0 s of reaction (13.9 m) and braking at 7.0 m/s^2 for 1.98 s (13.8 m); stop at 2.98 s.
60 km/h = 16.7 m/s: 16.7 m and 19.8 m; stop at 1.0 + 2.38 = 3.38 s.
"""

from _m1_01 import Frame

from phb.figlib import WIDE, figure, style

TR, B = 1.0, 7.0
V1, V2 = 50 / 3.6, 60 / 3.6
S1, S2 = TR + V1 / B, TR + V2 / B
assert abs(V1 * TR - 13.9) < 0.05 and abs(V1 ** 2 / (2 * B) - 13.8) < 0.05 and abs(S1 - 2.98) < 0.01
assert abs(V2 ** 2 / (2 * B) - 19.8) < 0.05 and abs(S2 - 3.38) < 0.01

ALT = ("A velocity graph from 0 to 3.5 seconds. A solid line stays at 13.9 metres per second for 1 second, then "
       "falls straight to zero at 2.98 seconds. The rectangle under the flat part is marked 13.9 metres, the "
       "triangle under the falling part 13.8 metres. A dashed line for 60 kilometres per hour stays at 16.7 for 1 "
       "second and reaches zero at 3.38 seconds.")


@figure("m1-01-braking-vt", size=(WIDE, 2.5), alt=ALT)
def braking(c):
    f = Frame(c, (0, 3.7), (0, 19.5), (0, 0, 8.0, 4.4))
    f.axes(ylabel="v\\,(\\mathrm{m/s})", xticks=[1, 2, 3], yticks=[13.9, 16.7], yticklabels=["13.9", "16.7"])
    c.region([f(0, 0), f(TR, 0), f(TR, V1), f(0, V1)], color="series1", k=0.85)
    c.region([f(TR, 0), f(S1, 0), f(TR, V1)], color="series2", k=0.75)
    c.curve([f(0, V2), f(TR, V2), f(S2, 0)], color="muted", width=style.VECTOR, dash="dashed")
    c.curve([f(0, V1), f(TR, V1), f(S1, 0)], color="series1")
    c.label(f(TR / 2, V1 / 2), "13.9\\,\\mathrm{m}", pos="center", size="footnotesize")
    c.label(f(TR + (S1 - TR) / 3, V1 / 3), "13.8\\,\\mathrm{m}", pos="center", size="footnotesize")
    c.label(f(2.35, 8.6), "60\\,\\mathrm{km/h}", pos="right", size="footnotesize", color="muted")
