"""F1, Chapter 8, fig:bio-lifespan. The longest recorded life of 1023 mammals of AnAge (data/F1/mammal-bmr) against
the adult mass, on log-log axes. Grey dots are the mammals other than bats and whales, black hollow dots the bats and
black crosses the whales and dolphins (Cetacea). The line in the accent is the fit by least squares to the logarithms
of the grey dots only. The person is marked.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame, log_ticks
from _f1_08 import BATS_WHALES, HUMAN, LG_REST, LONG, lg

XR, YR = (1e-3, 1e6), (1.0, 300.0)


def fitt(m):
    return 10 ** (LG_REST[2] + LG_REST[0] * lg(m))


ALT = ("A graph on log axes of the longest life in years, from 1 to 300 up, against the mass m in kilograms, from "
       "0.001 to one million across. About nine hundred grey dots form a wide band that rises slowly from about 3 "
       "years at a few grams to about 60 years at a few tonnes, with a straight line in the accent through it. "
       "Black hollow dots, marked bats, lie at masses below 1 kg but mostly well above the band, at 10 to 40 years. "
       "Black crosses, marked whales, lie from about 30 kg to more than 100 000 kg, at 17 to about 200 years, around "
       "the line. A dot marked person lies above the band at about 120 years.")


@figure("f1-08-lifespan", size=(FULL, 3.0), alt=ALT)
def lifespan(c):
    f = Frame(c, XR, YR, (0, 0, 4.3, 2.5), logx=True, logy=True)
    xt, xl = log_ticks(-3, 6)
    f.axes(xlabel=r"$m$ (kg)", ylabel=r"longest life (yr)", xticks=xt, yticks=[1, 3, 10, 30, 100, 300],
           xticklabels=xl, yticklabels=["1", "3", "10", "30", "100", "300"])
    for _, _, o, m, t in LONG:
        if o not in BATS_WHALES:
            f.mark(m, t, color="muted", r=0.9)
    for _, _, o, m, t in LONG:
        if o == "Chiroptera":
            f.mark(m, t, color="ink", hollow=True, r=1.6)
        elif o == "Cetacea":
            x, y = f(m, t)
            c.path([(x - 0.035, y - 0.035), (x + 0.035, y + 0.035)], color="ink", width=0.6)
            c.path([(x - 0.035, y + 0.035), (x + 0.035, y - 0.035)], color="ink", width=0.6)
    c.path([f(1.5e-3, fitt(1.5e-3)), f(7e5, fitt(7e5))], color="accent", width=1.1)
    f.mark(HUMAN[3], HUMAN[4], color="accent", r=2.2)
    c.text(f(HUMAN[3], HUMAN[4]), "person", pos="above left", gap=5)
    c.text(f(2e-3, 60), "bats", pos="right", gap=0)
    c.text(f(5e4, 50), "whales", pos="below", gap=2)
