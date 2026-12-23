"""F1, Chapter 11, fig:phe-round. The height of the tallest mountain as a part of the radius of its body, h / R,
against R, on log axes (data/F1/planet-peaks, data/F1/nasa-planets). The line is the bound 3 sigma_y / (4 pi G rho^2
R^2) of eq:phe-h-over-r for strong rock; it crosses h / R = 1 at R_round = 384 km (eq:phe-round). Full dots are bodies
of rock and open dots bodies of ice and rock; bars give the ranges of the heights.
"""

from phb.figlib import WIDE, figure, style

from _f1_01 import Frame
from _f1_11 import ICY, PEAKS, R_ROUND, h_over_r, mass_radius

NAMED = {"Vesta": "left", "Ceres": "right", "Iapetus": "right", "Mars": "below", "Earth": "below right"}

ALT = ("A graph on log axes of the height of the tallest mountain as a part of the radius of its body, from 0.0001 "
       "to 10 up, against the radius in kilometres, from 100 to 10000 across. A straight line in the accent falls "
       "with slope minus 2 and crosses a dashed horizontal line at 1 above a vertical line at 384 km, marked R_round. "
       "Eleven dots lie under the line. The dot of Vesta, at a radius of 261 km and 0.077, is the highest; Iapetus, "
       "Ceres, Mars and the Earth are marked, and the dots fall to near 0.001 for the large bodies.")


@figure("f1-11-round", size=(WIDE, 3.0), alt=ALT)
def round_bodies(c):
    f = Frame(c, (100.0, 10000.0), (1e-4, 10.0), (0.6, 0.35, 3.85, 2.65), logx=True, logy=True)
    f.axes(xlabel=r"$R$ (km)", ylabel=r"$h/R$", xticks=[100, 1000, 10000], yticks=[1e-4, 1e-3, 1e-2, 0.1, 1, 10],
           xticklabels=["100", "1000", "10000"],
           yticklabels=[r"$10^{-4}$", r"$10^{-3}$", r"$10^{-2}$", "0.1", "1", "10"])
    f.hline(1.0, color="muted", width=0.8, dash="dashed")
    f.vline(R_ROUND / 1e3, color="muted", width=0.6, y1=1.0)
    c.label(f(R_ROUND / 1e3, 1e-4), r"R_\mathrm{round}", pos="above right", gap=3)
    r0 = 1e5 * (h_over_r(1e5) / 10) ** 0.5            # where the line leaves the top of the frame
    c.curve([f(r0 / 1e3, 10), f(10000, h_over_r(1e7))])
    for b, (_, h, lo, hi, _, _) in PEAKS.items():
        r = mass_radius(b)[1]
        x = r / 1e3
        if lo is not None:
            c.path([f(x, lo / r), f(x, hi / r)], color="ink", width=style.CTRL)
        f.mark(x, h / r, hollow=b in ICY, r=2.2)
        if b in NAMED:
            c.text(f(x, h / r), b, pos=NAMED[b], gap=4)
