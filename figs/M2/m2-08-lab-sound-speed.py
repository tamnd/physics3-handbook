"""M2, Chapter 8, fig:stw-lab-sound-speed. The speed of sound in air at 101325 Pa from the data set
speed-of-sound-air (the formula of Cramer 1993, computed by its fetch.py), from 0 to 30 C: dry air (ink), 50 percent
humidity (grey) and 100 percent (accent). The point at 22 C is the fit of part two of lab:stw-string-tube,
345.5(20) m/s, from simulated readings (_m2_08_lab). Its error bar spans all three curves (344.52, 345.24 and
345.95 m/s at 22 C)."""

from _m2_08_lab import DV_TUBE, SPEED, V_TUBE

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

T = SPEED["t_C"]
CURVES = [("c_dry", "ink", "dry air"), ("c_rh50", "muted", "50 percent"), ("c_rh100", "accent", "100 percent")]
assert V_TUBE - DV_TUBE < 344.52 and V_TUBE + DV_TUBE > 345.95

ALT = ("A graph of the speed of sound in metres per second, from 330 to 352, against the temperature in degrees "
       "Celsius, from 0 to 30. Three rising curves, nearly straight, run from about 331.5 at 0 degrees to about "
       "349 to 351.5 at 30 degrees: dry air lowest, air at 50 percent humidity in the middle and saturated air "
       "highest. The gap between them grows with the temperature. A dot at 22 degrees and 345.5 metres per second "
       "has an error bar of 2 metres per second each way, which covers all three curves.")


@figure("m2-08-lab-sound-speed", size=(0.9 * FULL, 2.6), alt=ALT)
def lab_sound_speed(c):
    f = ph.Frame(c, (0, 30), (330, 352), box=(0, 0, 3.4, 2.2))
    f.axes(r"\text{temperature}", "v", r"^\circ\mathrm{C}", "m/s", xticks=[0, 5, 10, 15, 20, 25, 30],
           yticks=[330, 335, 340, 345, 350])
    for key, col, _ in CURVES:
        f.curve((T, SPEED[key]), color=col, width=style.CURVE)
    f.errorbars([22], [V_TUBE], yerr=[DV_TUBE], color="ink", r=2.0)
    c.text(f(22, V_TUBE) + (0.12, -0.12), "lab", pos="right", size="small")
    for k, (_, col, word) in enumerate(CURVES):
        y = 340.5 - 2.6 * k
        c.segment(f(17, y), f(20, y), color=col, width=style.CURVE)
        c.text(f(20.5, y), word, pos="right", size="small")
