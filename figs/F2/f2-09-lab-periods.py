"""F2, Chapter 9, fig:lsq-lab-periods. The simulated periods of the lab, minus their means (lab:lsq-pendulum-lengths).

For each of the six lengths PE_L of _f2_09, the PE_NPER = 20 simulated periods PE_PERIODS[i] minus their mean
PE_T[i], in ms, as dots in four narrow columns beside the length, so that equal values do not hide each other. Beside
each column a short bar marks +-PE_UT[i], the standard uncertainty of the mean, about zero. The asserts check the
spread of about +-20 ms that the caption gives and that every dot lies inside the frame.
"""

from _f2_09 import PE_L, PE_NPER, PE_PERIODS, PE_T, PE_UT

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

DEV = [[1000 * (t - m) for t in p] for p, m in zip(PE_PERIODS, PE_T)]
UT = [1000 * u for u in PE_UT]
assert len(DEV) == len(PE_L) == 6 and all(len(d) == PE_NPER == 20 for d in DEV)
assert all(-23 < min(d) < -12 and 12 < max(d) < 23 for d in DEV)       # about +-20 ms at every length
assert all(1.5 < u < 2.5 for u in UT)
Y0, Y1 = -30, 30
assert Y0 < min(min(d) for d in DEV) and max(max(d) for d in DEV) < 25   # the corner above 25 ms stays free
DX = 0.017                                                              # m, between the narrow columns
BAR = 0.075                                                             # m, from the length to its bar

ALT = ("A plot of the period minus its mean, T minus T-bar in ms from -30 to 30, against the length L in m, with "
       "ticks at the six lengths 0.30, 0.54, 0.78, 1.02, 1.26 and 1.50. Above each length a column of 20 dots spreads "
       "from about -20 to +20 ms; the columns look alike. Beside each column a short vertical bar about zero, about "
       "2 ms each way, marks plus or minus u of the mean; the last is labelled. The word simulated stands in the "
       "upper right corner.")


@figure("f2-09-lab-periods", size=(FULL, 2.6), alt=ALT)
def lab_periods(c):
    f = ph.Frame(c, (0.15, 1.85), (Y0, Y1), box=(0, 0, 4.2, 2.2))
    f.axes("L", r"T - \bar{T}", "m", "ms", xticks=PE_L, xticklabels=[f"{x:.2f}" for x in PE_L],
           yticks=(-30, -20, -10, 0, 10, 20, 30), grid=False, over=0.12)
    for x, d, u in zip(PE_L, DEV, UT):
        for k, v in enumerate(d):
            f.point(x + ((k % 4) - 1.5) * DX, v, color="accent", r=1.2)
        a, b = f(x + BAR, -u), f(x + BAR, u)
        c.path([a, b], color="ink", width=style.VECTOR)
        for t in (a, b):
            c.tick(t, (1, 0), length=4.0, color="ink", width=style.VECTOR)
    c.label(f(PE_L[-1] + BAR, 0), r"\pm u(\bar{T})", pos="right", gap=5)
    c.label(f(1.85, 30), r"\text{simulated}", pos="below left", gap=2, color="muted")
