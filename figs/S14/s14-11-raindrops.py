"""S14, Chapter 11, fig:drg-raindrops (03-drg-raindrops). The terminal speed of water drops in still air against their
diameter: the 34 rows of Gunn and Kinzer (1949, data/M1/gunn-kinzer-1949), with error bars of 0.7 percent (smaller
than the dots), and the model of a ball with F_D = b v^2 and b = 0.30 kg/m^3 times the cross-section (drop_vt of
_s14_11a.py), which gives v_t in proportion to the square root of d. The model passes 6.60 m/s at 2.0 mm, where the
data give 6.49 m/s.
"""

import numpy as np

from _s14_11a import GK_REL, drop_vt, gunn_kinzer

from phb.figlib import figure
from phb.figlib import physics as ph

ALT = ("A graph of the terminal speed in metres per second, from 0 to 12, against the diameter of the drop in "
       "millimetres, from 0 to 6. Black dots, the measurements of Gunn and Kinzer, rise steeply from near zero at "
       "0.1 millimetres, bend over, and level off near 9 metres per second above 4 millimetres. Their error bars are "
       "smaller than the dots. A red curve, marked ball model, rises from zero, runs above the dots for small drops, "
       "meets them between 2 and 3 millimetres, and runs above them again for large drops, up to about 11.")


@figure("s14-11-raindrops", size=(5.1, 2.6), aspect="auto", alt=ALT)
def raindrops(c):
    f = ph.Frame(c, (0, 6.2), (0, 12.5), box=(0, 0, 3.6, 2.1))
    f.axes("d", "v_t", "mm", "m/s", xticks=[0, 1, 2, 3, 4, 5, 6], yticks=[0, 2, 4, 6, 8, 10, 12], grid=False,
           over=(0.15, 0.12))
    d = np.linspace(0.02, 6.0, 200)
    f.curve((d, [drop_vt(x * 1e-3) for x in d]), color="accent")
    c.text(f(5.6, drop_vt(5.6e-3)), "ball model", pos="above left", gap=4, color="accent")
    xs, ys = gunn_kinzer()
    f.errorbars(xs, ys, yerr=[GK_REL * y for y in ys])
    c.text(f(4.6, 9.03), "Gunn and Kinzer", pos="below", gap=6)
