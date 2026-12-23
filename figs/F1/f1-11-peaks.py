"""F1, Chapter 11, fig:phe-peaks. The tallest mountain from base to peak on eleven bodies (data/F1/planet-peaks)
against one over the gravity at the surface (_f1_11.GRAV, from data/F1/nasa-planets and planet-peaks), on log axes.
Full dots: bodies of rock; open dots: bodies of ice and rock. Bars: the range of the height in the source; an arrow
down: a height given as an upper limit. The line is the bound sigma_y / (rho g) of eq:phe-hmax for strong rock.
"""

from phb.figlib import FULL, figure, style

from _f1_01 import Frame
from _f1_11 import GRAV, ICY, PEAKS, h_max

POS = {"Mercury": "right", "Venus": "right", "Earth": "above left", "Moon": "below", "Mars": "below right", "Vesta": "left",
       "Ceres": "right", "Io": "above left", "Titan": "right", "Iapetus": "right", "Pluto": "right"}

ALT = ("A graph on log axes of the height of the tallest mountain, in kilometres, from 1 to 1000 up, against one over "
       "the gravity at the surface, in seconds squared per metre, from 0.04 to 7 across. A straight line in the accent "
       "of slope 1, marked sigma_y over rho g, rises from about 4 km at the left to nearly 800 km at the right. Eleven dots "
       "lie under it. The Earth, at 10.2 km, and Mars, at 21.9 km with a bar up to 26 km, are close under the line. "
       "Venus, Io, the Moon and Mercury are lower; the arrow at Mercury points down. Further right and far under the "
       "line are the open dots of Titan, Pluto, Ceres and Iapetus and the full dot of Vesta, at 20 km with a short "
       "bar; the arrow at Titan points down.")


@figure("f1-11-peaks", size=(FULL, 3.3), alt=ALT)
def peaks(c):
    f = Frame(c, (0.04, 7.0), (1.0, 1000.0), (0.55, 0.35, 4.75, 2.95), logx=True, logy=True)
    f.axes(xlabel=r"$1/g$ (s$^{2}$/m)", ylabel="height (km)", xticks=[0.1, 0.3, 1, 3],
           yticks=[1, 10, 100, 1000], xticklabels=["0.1", "0.3", "1", "3"], yticklabels=["1", "10", "100", "1000"])
    c.curve([f(0.04, h_max(1 / 0.04) / 1e3), f(7.0, h_max(1 / 7.0) / 1e3)])
    c.label(f(1.6, h_max(1 / 1.6) / 1e3), r"\sigma_\mathrm{y}/(\rho g)", pos="above left", color="accent", gap=4)
    for b, (_, h, lo, hi, kind, _) in PEAKS.items():
        x, y = 1 / GRAV[b], h / 1e3
        if lo is not None:
            p, q = f(x, lo / 1e3), f(x, hi / 1e3)
            c.path([p, q], color="ink", width=style.CTRL)
            c.path([(q[0] - 0.04, q[1]), (q[0] + 0.04, q[1])], color="ink", width=style.CTRL)
        if kind == "upper":
            p = f(x, y)
            c.path([p, (p[0], p[1] - 0.25)], color="ink", width=style.CTRL, arrow="->")
        f.mark(x, y, hollow=b in ICY, r=2.2)
        c.text(f(x, y), b, pos=POS[b], gap=4)
