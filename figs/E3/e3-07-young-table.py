"""E3, Chapter 7, fig:ifr-young-table. The wavelengths of Young's table of 1802 (YOUNG_TABLE of _e3_07, his lengths of
an undulation in inches times 2.54e7, in nm) set on the photopic sensitivity of the eye V(lambda) of the CIE (read
from data/E3/cie-vlambda, interpolated between its whole nanometres).

The 15 points sit on the curve: the seven named colours (accent, with their names on leaders) and the intermediate
values between them (small, ink). Young's two extremes, 424.2 and 675.6 nm, are marked by dotted verticals with the
words "Extreme violet" and "Extreme red" on leaders from the empty top corners; the eye's sensitivity there is under 1
percent and 4 percent of its peak.
"""

import numpy as np

from _e3_07 import YOUNG_TABLE, W, vlambda
from phb.figlib import figure, style
from phb.figlib import physics as ph

_V = vlambda()
_L = np.array(sorted(_V))
_Y = np.array([_V[k] for k in _L])


def v(nm):
    return float(np.interp(nm, _L, _Y))


assert v(424.2) < 0.01 and 0.02 < v(675.6) < 0.025 and v(555) == 1.0

# where the name of each colour goes (nm, V), pos "center"
PLACE = {"Violet": (447, 0.45), "Indigo": (472, 0.62), "Blue": (492, 0.80), "Green": (512, 0.97),
         "Yellow": (603, 0.99), "Orange": (636, 0.70), "Red": (664, 0.47)}
EXTREME = {424.2: ("Extreme violet", (419, 0.93)), 675.6: ("Extreme red", (730, 0.62))}
assert [n for n, _ in YOUNG_TABLE if n not in ("Intermediate", "Extreme")] == \
    ["Red", "Orange", "Yellow", "Green", "Blue", "Indigo", "Violet"]

ALT = ("A graph of the sensitivity of the eye, V of lambda, from 0 to 1, against the wavelength from 380 to 780 "
       "nanometres: a hump that peaks at 555 nanometres. Fifteen dots sit on the curve at the wavelengths of Young's "
       "table of 1802. Seven are named: violet at 442, indigo at 469.9, blue at 497.8, green at 535.9, yellow at "
       "576.6, orange at 609.6 and red at 650.2 nanometres, with unnamed intermediate values between them. Dotted "
       "vertical lines at 424.2 and 675.6 nanometres mark Young's extreme violet and extreme red, where the curve is almost "
       "zero.")


@figure("e3-07-young-table", size=(W(1.0), 2.3), alt=ALT)
def young_table(c):
    f = ph.Frame(c, (380, 780), (0, 1), box=(0, 0, 5.0, 2.2))
    f.axes(r"\lambda", r"V", r"\mathrm{nm}", "", xticks=[400, 450, 500, 550, 600, 650, 700, 750],
           yticks=[0, 0.25, 0.5, 0.75, 1])
    xs = np.arange(380, 781, 1.0)
    f.curve((xs, [v(x) for x in xs]), color="ink", width=style.CURVE)
    for lam, (word, (lx, ly)) in EXTREME.items():
        c.segment(f(lam, 0), f(lam, 0.25), color="muted", width=style.CTRL, dash="dotted")
        c.text(f(lx, ly), word, pos="center")
        c.segment(f(lam, 0.27), f(lx, ly) + (0, -0.12), color="muted", width=style.CONSTR)
    for name, lam in YOUNG_TABLE:
        if name == "Intermediate":
            f.point(lam, v(lam), r=1.5)
        elif name == "Extreme":
            f.point(lam, v(lam), r=2.0, color="accent")
        else:
            f.point(lam, v(lam), r=2.2, color="accent")
            lx, ly = PLACE[name]
            q = f(lx, ly)
            c.segment(f(lam, v(lam)), q + (0, -0.11 if ly > v(lam) else 0.11), color="muted", width=style.CONSTR)
            c.text(q, name, pos="center")
