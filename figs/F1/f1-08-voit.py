"""F1, Chapter 8, fig:bio-voit. The heat of rest per square metre of the surface per day against the body mass, from
the table of Voit (1901) and from measurements of about 1931, as Kleiber (1947, Table 1) gives them. The values of
1901 are black dots, those of 1931 are hollow dots in the accent. The horse of 1901 has "over 948", so its dot has an
arrow up. The dashed line is Rubner's rule of 1000 kcal per square metre per day.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_08 import VOIT

XR, YR = (1.0, 1000.0), (600.0, 1600.0)
POS = {"horse": "right", "steer": "left", "man": "right", "dog": "right", "hen": "right"}

ALT = ("A graph of the heat per square metre per day in kilocalories, from 600 to 1600 up, against the mass m in "
       "kilograms on a log axis from 1 to 1000. Four black dots marked hen, dog, man and horse lie near a dashed "
       "line at 1000. The dot of the horse, at 441 kg and 948, has a short arrow up. Four hollow dots in the accent "
       "lie lower and rise with the mass: hen 676, dog 776, man 926 and steer 1465 at 342 kg.")


@figure("f1-08-voit", size=(WIDE, 2.5), alt=ALT)
def voit(c):
    f = Frame(c, XR, YR, (0, 0, 3.2, 2.0), logx=True)
    f.axes(xlabel=r"$m$ (kg)", ylabel=r"heat (kcal m$^{-2}$ d$^{-1}$)", xticks=[1, 10, 100, 1000],
           yticks=[600, 800, 1000, 1200, 1400, 1600], xticklabels=["1", "10", "100", "1000"],
           yticklabels=["600", "800", "1000", "1200", "1400", "1600"])
    f.hline(1000, color="muted", width=0.8, dash="dashed")
    for name, m, q1901, q1931 in VOIT:
        if q1901 is not None:
            f.mark(m, q1901, color="ink", r=2.2)
            if name == "horse":
                c.arrow(f(m, q1901 + 25), f(m, q1901 + 110), width=0.6)
        if q1931 is not None:
            f.mark(m, q1931, color="accent", hollow=True, r=2.4)
        q = q1931 if q1931 is not None else q1901
        if name == "horse":
            q = q1901
        c.text(f(m, q), name, pos=POS[name], gap=5)
    c.text(f(1.3, 1500), "1901", pos="right", gap=0)
    c.text(f(1.3, 1400), "1931", pos="right", gap=0, color="accent")
    f.mark(1.18, 1500, color="ink", r=2.2)
    f.mark(1.18, 1400, color="accent", hollow=True, r=2.4)
