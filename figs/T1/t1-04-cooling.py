"""T1, Chapter 4, fig:cal-cooling. The cooling correction, on a model of the aluminium block of fig:cal-mixture in a
cup that leaks heat.

A model, not measurements. A block of 1 kg of aluminium at 100 °C (C_b = 897 J/K) goes at t = 60 s into 1 kg of
water at 20 °C (C_w = 4186 J/K), in a room at 20 °C. The block passes heat to the water with the time constant
C_b C_w/(G (C_b + C_w)) = 15 s, and the water loses heat to the room with the time constant (C_b + C_w)/h = 1000 s.
The water temperature is found by small steps of 0.05 s. A straight line fitted to the readings from 150 s to 400 s
(one each 10 s) is drawn back to the moment of mixing. Asserted: the highest reading 33.2 °C at about 120 s, the
line at 34.0 °C at t = 60 s, and the value with no loss 34.1 °C.
"""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

C_B, C_W, T_B, T_W, ROOM = 897.0, 4186.0, 100.0, 20.0, 20.0
G = C_B * C_W / (C_B + C_W) / 15.0
H = (C_B + C_W) / 1000.0
T0, DT = 60.0, 0.05
IDEAL = (C_B * T_B + C_W * T_W) / (C_B + C_W)


def run():
    tb, tw, out = T_B, T_W, {0: T_W, 30: T_W, 60: T_W}
    for n in range(1, int((600 - T0) / DT) + 1):
        q = G * (tb - tw) * DT
        tb -= q / C_B
        tw += (q - H * (tw - ROOM) * DT) / C_W
        if n % 20 == 0:
            out[T0 + n * DT] = tw
    return out


CURVE = run()
PEAK_T, PEAK = max(CURVE.items(), key=lambda p: p[1])
FIT = [(t, v) for t, v in CURVE.items() if 150 <= t <= 400 and round(t) % 10 == 0]
MX, MY = sum(t for t, _ in FIT) / len(FIT), sum(v for _, v in FIT) / len(FIT)
SLOPE = sum((t - MX) * (v - MY) for t, v in FIT) / sum((t - MX) ** 2 for t, _ in FIT)
LINE = lambda t: MY + SLOPE * (t - MX)
assert len(FIT) == 26 and round(PEAK, 1) == 33.2 and 110 <= PEAK_T <= 130
assert round(LINE(T0), 1) == 34.0 and round(IDEAL, 1) == 34.1

ALT = ("A graph of the temperature of the water, from 18 to 38 degrees Celsius, against the time from 0 to 600 "
       "seconds. The water stays at 20 degrees until the block goes in at 60 seconds. It then rises fast to a highest "
       "reading of 33.2 degrees at about 120 seconds, and after that it falls slowly along a nearly straight line. "
       "A dashed line drawn back along this fall meets the moment of mixing at 34.0 degrees, close to the 34.1 "
       "degrees that the water would reach with no heat lost.")


@figure("t1-04-cooling", size=(FULL, 2.5), alt=ALT)
def cooling(c):
    f = ph.Frame(c, (0, 600), (18, 38), box=(0, 0, 3.6, 2.2))
    f.axes("t", "T", "s", "^\\circ\\mathrm{C}", xticks=[0, 100, 200, 300, 400, 500, 600],
           yticks=[20, 24, 28, 32, 36], grid=True, over=0.12)
    c.path([f(t, v) for t, v in sorted(CURVE.items())], color="accent", width=style.CURVE)
    c.segment(f(T0, 18), f(T0, 38), color="muted", width=style.CTRL, dash="dotted")
    c.segment(f(T0, LINE(T0)), f(560, LINE(560)), color="ink", width=style.VECTOR, dash="dashed")
    f.point(PEAK_T, PEAK, color="ink", r=1.8)
    f.point(T0, LINE(T0), color="ink", r=1.8)
    c.label(f(PEAK_T, PEAK) + (0.08, -0.05), f"{PEAK:.1f}\\,^\\circ\\mathrm{{C}}", pos="below right",
            size="footnotesize")
    c.label(f(T0, LINE(T0)) + (0.06, 0.02), f"{LINE(T0):.1f}\\,^\\circ\\mathrm{{C}}", pos="above right",
            size="footnotesize")
    c.text(f(T0, 37.2), "corrected", pos="right", size="footnotesize", gap=4)
    c.text(f(T0, 22), "block in", pos="right", size="footnotesize", gap=4)
    c.text(f(480, LINE(480)), "drawn back", pos="above", size="footnotesize", gap=10)
