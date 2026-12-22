"""F1, Chapter 8, fig:bio-exponents. The exponent of the metabolic rate of mammals in several studies, each with its
95 % interval: Kleiber's 13 groups and the 422 mammals of AnAge, both fitted in this chapter; the 391 species of
Heusner as Dodds et al. (2001, Table I) fit them, all of them and those below 10 kg; Savage et al. (2004); and
Kolokotrones et al. (2010). The dashed lines are 2/3 and 3/4.
"""

from phb.figlib import FULL, figure

from _f1_01 import Frame
from _f1_08 import EXPONENTS

XR = (0.62, 0.80)
N = len(EXPONENTS)

ALT = ("A chart of the exponent from 0.62 to 0.80 across, with six rows. Each row has a dot with a horizontal bar "
       "and a label at the left: Kleiber 1932 at about 0.74 with a bar from 0.72 to 0.75; Heusner 1991 "
       "at 0.71; Heusner, below 10 kg, at 0.67; Savage 2004 at 0.71; Kolokotrones 2010 at 0.72; AnAge 2023 at 0.71, "
       "all with short bars. Two dashed vertical lines mark 2/3 and 3/4. Only the row for the species below 10 kg "
       "covers 2/3, and only the row of Kleiber covers 3/4.")


@figure("f1-08-exponents", size=(FULL, 2.4), alt=ALT)
def exponents(c):
    f = Frame(c, XR, (0.4, N + 0.6), (1.5, 0, 4.9, 2.0))
    f.axes(xlabel=r"exponent", xticks=[0.64, 0.68, 0.72, 0.76, 0.80], yticks=[],
           xticklabels=["0.64", "0.68", "0.72", "0.76", "0.80"], grid=False)
    for v, lab in ((2 / 3, "$2/3$"), (3 / 4, "$3/4$")):
        f.vline(v, color="muted", width=0.8, dash="dashed")
        c.label(f(v, N + 0.6), lab, pos="above", gap=3)
    for i, (name, b, lo, hi, n) in enumerate(EXPONENTS):
        y = N - i
        col = "accent" if name.startswith(("Kleiber", "AnAge")) else "ink"
        c.path([f(lo, y), f(hi, y)], color=col, width=1.0)
        f.mark(b, y, color=col, r=2.2)
        c.text(f(XR[0], y), name, pos="left", gap=8)
