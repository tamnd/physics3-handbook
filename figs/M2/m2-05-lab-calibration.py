"""M2, Chapter 5, fig:chn-lab-calibration (sec:chn-beaded-string). The calibration of the elastic cord, from the
simulated readings of data/M2/chn-beaded-string/extract/calibration.csv, not a measurement: the length l between the end
marks against the weight Mg of the bag, g = 9.81 m/s^2, with the least-squares line l = l0 + Mg/k_b of _m2_05_lab
(k_b = 6.01 N/m, l0 = 0.799 m). The error bars are the 2 mm of each length. The line is drawn from Mg = 0, where it
meets the axis at l0. The arrow marks the tension of the lab, F_T = 2.48 N, at the length D + Delta L = 1.212 m."""

from _m2_05_lab import D, DL, FIT, FT, L0, LENGTH, WEIGHT
from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of simulated readings, not a measurement: the length l between the end marks in metres, from 0.7 to "
       "1.6, against the weight M g of the bag in newtons, from 0 to 4.5. Four dots at 0.98, 1.96, 2.94 and 3.92 "
       "newtons, at 0.96, 1.13, 1.29 and 1.45 metres, lie on a straight line. The line goes on to the left and meets "
       "the axis of l at l 0, 0.80 metres. A dotted line at 1.21 metres, the length in the lab, runs from the axis to "
       "the line, and an arrow from there down to the axis of M g marks F T, 2.48 newtons.")


@figure("m2-05-lab-calibration", size=(FULL * 0.75, 2.4), alt=ALT)
def lab_calibration(c):
    f = ph.Frame(c, (0, 4.5), (0.7, 1.6), box=(0, 0, 3.2, 2.1))
    f.axes("Mg", "l", "N", "m", xticks=[0, 1, 2, 3, 4], yticks=[0.8, 1.0, 1.2, 1.4], grid=True)
    f.fit_line(FIT, 0, 4.4, color="accent", width=style.CURVE)
    lab = D + DL
    c.path([f(0, lab), f(FT, lab)], color="muted", width=style.CONSTR, dash="dotted")
    c.arrow(f(FT, lab), f(FT, 0.7), color="ink", width=style.VECTOR)
    c.label(f(FT, 0.7), r"F_\mathrm{T}", pos="above right", gap=4)
    f.point(0, L0, r=2.0, hollow=True)
    c.label(f(0.08, L0), "l_0", pos="below right", gap=3)
    f.errorbars(WEIGHT, LENGTH, yerr=0.002, r=2.0)
    c.label(f(3.0, 1.55), r"k_\mathrm{b} = 1/\text{slope}", pos="right")
