"""E1, Chapter 6, fig:cur-iv-curves. Current against voltage for three parts, from stated models.

(a) A resistor of 20 ohm: a straight line through the origin. (b) A lamp rated 6 V, 0.3 A, whose tungsten filament
is at 2600 K at the rated point. Model: all the power leaves as radiation, P proportional to T^4 - T_room^4, and the
resistance follows the resistivity of tungsten (resistivity-nist). The cold resistance is 1.34 ohm, 15 times less
than the hot 20 ohm, so the curve starts steep and bends over. (c) A red LED as an ideal diode of Shockley with
ideality factor 2 and 20 mA at 2.0 V: almost no current below 1.6 V, then a fast rise; no current flows the other
way. A real LED adds a series resistance, which makes the rise less steep.
"""

import numpy as np

from _e1_06 import lamp_curve, led_current

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

VL, IL, TL, R_ROOM = lamp_curve()
assert abs(R_ROOM - 1.337) < 0.005
k = int(np.argmin(abs(VL - 6.0)))
assert abs(IL[k] - 0.3) < 0.003 and abs(TL[k] - 2600) < 10
assert led_current(1.6) < 0.0007 and abs(led_current(2.0) - 0.02) < 1e-9
V_TOP = 2.0
while led_current(V_TOP) < 0.03:      # the voltage of 30 mA, the top of the plot
    V_TOP += 1e-4

ALT = ("Three graphs of current against voltage. The first, for a resistor of 20 ohms, is a straight line through "
       "the origin up to 0.3 amperes at 6 volts. The second, for a lamp, starts steeper than the line of the "
       "resistor and bends over, to reach 0.3 amperes at 6 volts; the line of 20 ohms is drawn dashed for "
       "comparison. The third, for a red LED, is flat at zero up to about 1.6 volts and then rises fast to 20 "
       "milliamperes at 2 volts.")


@figure("e1-06-iv-curves", size=(FULL, 1.9), panels=3, share=False, alt=ALT)
def iv(a, b, c):
    for p, title in ((a, "resistor, 20 Ω"), (b, "lamp, 6 V 0.3 A")):
        f = ph.Frame(p, (0, 7), (0, 0.35), box=(0, 0, 2.2, 2.0))
        f.axes("V", "I", "V", "A", xticks=[0, 2, 4, 6], yticks=[0, 0.1, 0.2, 0.3])
        if p is a:
            f.curve(lambda v: v / 20, 0, 7, color="accent")
        else:
            f.curve(lambda v: v / 20, 0, 7, color="muted", width=style.CTRL, dash="dashed")
            f.curve((VL[VL <= 7], IL[VL <= 7]), color="accent")
            p.label(f(6.3, 6.3 / 20), r"20\ \Omega", pos="below right", size="footnotesize", color="mutedtext")
        p.caption = title
    g = ph.Frame(c, (0, 2.2), (0, 0.03), box=(0, 0, 2.2, 2.0))
    g.axes("V", "I", "V", "A", xticks=[0, 1, 2], yticks=[0, 0.01, 0.02, 0.03])
    g.curve(led_current, 0, V_TOP, color="accent", n=400)
    c.caption = "red LED"
