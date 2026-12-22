"""F1, Chapter 8, fig:bio-per-kg. The resting power per kilogram of the 422 mammals of AnAge (data/F1/mammal-bmr)
against the mass, on log-log axes. The line in the accent is the fit by least squares to the logarithms. The dashed
line is Kleiber's law per kilogram, 3.48 W/kg (m/kg)^(-1/4), with a shrew of 10 g and an elephant of 5 t marked on it.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame, log_ticks
from _f1_08 import BMR, BMR_PK, ELEPH_M, KL_C34, SHREW, lg

XR, YR = (1e-3, 1e4), (0.1, 100.0)


def fitk(m):
    return 10 ** (BMR_PK[2] + BMR_PK[0] * lg(m))


def law(m):
    return KL_C34 * m**-0.25


ALT = ("A graph on log axes of the power per kilogram in watts per kilogram, from 0.1 to 100 up, against the mass m "
       "in kilograms, from 0.001 to 10 000 across. About four hundred grey dots form a band that falls from about 20 "
       "at a few grams to about 0.6 at a few tonnes, with a straight line in the accent through it. A dashed grey "
       "line runs close to the accent line. Two black dots on the dashed line are marked shrew, at 0.01 kg, and "
       "elephant, at 5000 kg.")


@figure("f1-08-per-kg", size=(WIDE, 2.6), alt=ALT)
def per_kg(c):
    f = Frame(c, XR, YR, (0, 0, 3.3, 2.1), logx=True, logy=True)
    xt, xl = log_ticks(-3, 4)
    f.axes(xlabel=r"$m$ (kg)", ylabel=r"$P/m$ (W/kg)", xticks=xt, yticks=[0.1, 1, 10, 100], xticklabels=xl,
           yticklabels=["0.1", "1", "10", "100"])
    for _, _, _, m, p in BMR:
        f.mark(m, p / m, color="muted", r=0.9)
    c.path([f(1.3e-3, fitk(1.3e-3)), f(8e3, fitk(8e3))], color="accent", width=1.0)
    c.path([f(1.3e-3, law(1.3e-3)), f(8e3, law(8e3))], color="muted", width=0.8, dash="dashed")
    for m, name in ((SHREW, "shrew"), (ELEPH_M, "elephant")):
        f.mark(m, law(m), color="ink", r=2.2)
        c.text(f(m, law(m)), name, pos="above right", gap=(19 if name == "shrew" else 5), halo=True)
