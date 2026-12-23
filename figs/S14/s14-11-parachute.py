"""S14, Chapter 11, fig:drg-parachute (03-drg-raindrops, moving figure drg-parachute). The velocity-time graph of the
skydiver of _s14_11a.py (80 kg, b = 0.25 kg/m, v_t = 56.0 m/s) who opens her parachute at 30 s: b grows evenly to
30 kg/m in 3 s, and the new terminal speed is 5.11 m/s. Computed step by step with steps of 0.001 s (steps()). The two
terminal speeds are dashed lines.
"""

from _s14_11a import PARA_END, PARA_T, PARA_T0, PARA_V, PARA_VT, SKY_VT

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A graph of the speed in metres per second, from 0 to 60, against the time in seconds, from 0 to 45. The curve "
       "rises from zero, bends over, and runs along a dashed line marked parachute closed, near 56. At 30 seconds, "
       "marked the parachute opens, it falls steeply, and within a few seconds it runs along a second dashed line, "
       "marked parachute open, near 5.")


@figure("s14-11-parachute", size=(5.1, 2.4), aspect="auto", alt=ALT)
def parachute(c):
    f = ph.Frame(c, (0, PARA_END), (0, 66), box=(0, 0, 3.6, 1.9))
    f.axes("t", "v", "s", "m/s", xticks=[0, 10, 20, 30, 40], yticks=[0, 20, 40, 60], grid=False, over=(0.15, 0.12))
    for v, words in ((SKY_VT, "parachute closed"), (PARA_VT, "parachute open")):
        c.path([f(0, v), f(PARA_END, v)], color="ink", dash="dashed")
        c.text(f(2.0, v), words, pos="above right", gap=3)
    f.curve((PARA_T[::20], PARA_V[::20]), color="accent")
    c.path([f(PARA_T0, 61), f(PARA_T0, 58)], color="ink", width=0.6, arrow="->")
    c.text(f(PARA_T0, 61), "the parachute opens", pos="above", gap=2)
