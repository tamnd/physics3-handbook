"""A1, Chapter 7, fig:str-isochron. The lead isochron of Patterson (1956), Table 1: 207Pb/204Pb against 206Pb/204Pb
in three stony meteorites (Nuevo Laredo, Forest City, Modoc) and the troilite of two iron meteorites (Henbury,
Canyon Diablo). The solid line is the least-squares fit to the five points; the dashed lines have the slopes of
eq:str-isochron for ages of 3.0 and 6.0 billion years and pass through the lead of Canyon Diablo. Patterson gives no
error for each point, so the figure has no error bars.

The program checks the numbers of the text: the slope of the fit 0.603 and its age 4.51 billion years with today's
decay constants and k = 137.88 (_a1_07.LAM8, LAM5, K_U).
"""

from phb.figlib import figure, style
from phb.figlib import physics as ph

from _a1_07 import PATTERSON, isochron_age, isochron_slope, line_fit

XS = [p[1] for p in PATTERSON]
YS = [p[2] for p in PATTERSON]
A, B = line_fit(XS, YS)
AGE = isochron_age(B)
assert round(B, 3) == 0.603 and round(AGE / 1e9, 2) == 4.51
X0, Y0 = PATTERSON[4][1], PATTERSON[4][2]
XR, YR = (0.0, 55.0), (0.0, 40.0)

ALT = ("A plot of the ratio of lead-207 to lead-204, from 0 to 40, against the ratio of lead-206 to lead-204, from 0 "
       "to 55, for five meteorites. The two iron meteorites, Canyon Diablo and Henbury, sit together near 9.5 and "
       "10.4. Forest City and Modoc sit together near 19.4 and 15.9, and Nuevo Laredo is far up at 50.3 and 34.9. "
       "A straight line of slope 0.603 runs through all five, the line of an age of 4.5 billion years. A dashed line "
       "for 3.0 billion years is less steep, and one for 6.0 billion years is much steeper.")


@figure("a1-07-isochron", size=(4.25, 2.8), aspect="auto", alt=ALT)
def isochron(c):
    f = ph.Frame(c, XR, YR, box=(0, 0, 5.0, 3.2))
    f.axes(r"{}^{206}\mathrm{Pb}/{}^{204}\mathrm{Pb}", r"{}^{207}\mathrm{Pb}/{}^{204}\mathrm{Pb}",
           xticks=[0, 10, 20, 30, 40, 50], yticks=[0, 10, 20, 30, 40], grid=False)
    f.curve(lambda x: A + B * x, 5.0, 55.0, color="accent")
    s3, s6 = isochron_slope(3.0e9), isochron_slope(6.0e9)
    f.curve(lambda x: Y0 + s3 * (x - X0), X0, 55.0, color="ink", dash="dashed", width=style.VECTOR)
    x6 = X0 + (YR[1] - Y0) / s6
    f.curve(lambda x: Y0 + s6 * (x - X0), X0, x6, color="ink", dash="dashed", width=style.VECTOR)
    c.text(f(40.0, Y0 + s3 * (40.0 - X0) - 2.6), "3.0 billion years", pos="right")
    c.text(f(x6, YR[1]), "6.0 billion years", pos="right")
    c.text(f(33.0, A + B * 33.0), "fit: 4.5 billion years", pos="below right", color="accent")
    for name, x, y in PATTERSON:
        f.point(x, y, color="ink", r=2.0)
    c.text(f(50.28, 34.86), "Nuevo Laredo", pos="right")
    c.path([f(19.6, 15.0), f(21.0, 12.4)], color="muted", width=style.CONSTR)
    c.text(f(21.0, 11.9), "Forest City, Modoc", pos="right", gap=1)
    c.text(f(9.5, 10.36), "Henbury, Canyon Diablo", pos="below right", gap=4)
