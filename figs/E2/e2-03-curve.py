"""E2, Chapter 3, fig:dio-curve. The forward curve of the 1N4148 at 25 degC on two linear scales.

The points are the typical values of the data sheet [vishay2024diode]: 0.49 V at 0.1 mA, 0.615 V at 1 mA, 0.73 V at
10 mA and 0.87 V at 100 mA. The line is the model of _e2_03, n = 2.0, I_S = 6.8 nA and R_s = 0.2 ohm. (a) Up to
100 mA the current seems to start near 0.65 V. (b) Up to 1 mA it seems to start near 0.45 V.
"""

from _e2_03 import SHEET, i_of_v, v_of_i

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

# the knees that the eye sees, as the text gives them: there the curve is still below 5 percent of the full scale
KNEE_A, KNEE_B = 0.65, 0.45
assert 0.01 < i_of_v(KNEE_A) / 0.1 < 0.05 and 0.01 < i_of_v(KNEE_B) / 1e-3 < 0.05

ALT = ("Two graphs of the forward current of a small diode against its voltage, from 0 to 1 volt. In the first the "
       "current axis goes to 100 milliamperes: the curve lies on the axis up to about 0.65 volts and then rises "
       "almost straight up, through the points 10 milliamperes at 0.73 volts and 100 milliamperes at 0.87 volts. In "
       "the second the current axis goes only to 1 milliampere: the same curve now leaves the axis near 0.45 volts "
       "and passes 0.1 milliamperes at 0.49 volts and 1 milliampere at 0.62 volts.")


def panel(c, top: float, ticks, caption: str, knee: float):
    f = ph.Frame(c, (0, 1.0), (0, top), box=(0, 0, 2.1, 1.5))
    f.axes(r"V_\mathrm{D}", r"I_\mathrm{D}", "V", "mA", xticks=[0, 0.2, 0.4, 0.6, 0.8, 1.0],
           xticklabels=["0", "0.2", "0.4", "0.6", "0.8", "1.0"], yticks=ticks, grid=False)
    vmax = min(v_of_i(top * 1.05e-3), 1.0)
    f.curve(lambda v: 1e3 * i_of_v(v), 0, vmax, n=300)
    for i, v in SHEET:
        if i <= top:
            f.point(v, i, r=1.6, color="ink")
    # the words stand above the dash, from the axis on, where neither scale has the curve; without a grid no line
    # can strike them, and the ticks and the points still give the values
    c.path([f(knee, 0), f(knee, 0.45 * top)], color="muted", width=style.CTRL, dash="dashed")
    c.text(f(0.03, 0.53 * top), "seems to start", pos="right", size="footnotesize", color="muted")
    c.caption = caption


@figure("e2-03-curve", size=(FULL, 2.0), panels=2, share=False, alt=ALT)
def curve(a, b):
    panel(a, 100, [0, 25, 50, 75, 100], "up to 100 mA", KNEE_A)
    panel(b, 1.0, [0, 0.25, 0.5, 0.75, 1.0], "up to 1 mA", KNEE_B)
