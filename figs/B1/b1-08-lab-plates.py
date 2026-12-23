"""B1, Chapter 8, fig:srf-lab-plates, Section 6 (lab: water between glass plates). The rise h of water between
parallel plates, in cm, against one over the gap d, in 1/mm. The dots are the four simulated readings of the lab
(not measured), for one to four playing cards of 0.30 mm: 4.2 cm at 0.30 mm, 2.0 at 0.60, 1.4 at 0.90 and 1.1 at
1.20. The solid line is the best line through zero, h = s/d with s = 0.1252 cm^2; the dashed line is the model for
clean glass, s = 2 gamma/(rho g) = 2 l_c^2 = 0.1485 cm^2 (eq:srf-plates), 4.95 cm at 0.30 mm."""

from phb.figlib import figure
from phb.figlib import physics as ph

from _b1_08 import LC2

ALT = ("A graph of the rise of the water, from 0 to 5.5 cm, against one over the gap, from 0 to 3.6 per "
       "millimetre. Four dots lie at 0.83, 1.11, 1.67 and 3.33 per millimetre, with the rises 1.1, 1.4, 2.0 and "
       "4.2 cm; they are labelled 4, 3, 2 and 1 card. A solid line labelled fit runs from zero through the dots. "
       "A dashed line labelled model runs from zero above it, to 4.95 cm at 3.33 per millimetre.")

D = [0.30, 0.60, 0.90, 1.20]              # mm
H = [4.2, 2.0, 1.4, 1.1]                  # cm
U = [1 / d for d in D]                    # 1/mm
S_FIT = sum(h * u for h, u in zip(H, U)) / sum(u * u for u in U) / 10    # cm^2
assert round(S_FIT, 4) == 0.1252
S_MODEL = LC2 * 1e4                       # cm^2, LC2 = 2 gamma/(rho g)
assert round(S_MODEL, 4) == 0.1485 and round(S_MODEL * 10 / 0.30, 2) == 4.95
U1 = 3.6


@figure("b1-08-lab-plates", size=(4.4, 2.6), aspect="auto", alt=ALT)
def lab_plates(c):
    ph.plot_frame(c, 0, U1, 0, 5.5, x="1/d", y="h", xunit="mm^{-1}", yunit="cm", xticks=[0, 0.5, 1, 1.5, 2, 2.5,
                  3, 3.5], yticks=range(0, 6), grid=True)
    c.segment((0, 0), (U1, 10 * S_FIT * U1), color="accent", width=1.3)
    assert 10 * S_MODEL * U1 < 5.5
    c.segment((0, 0), (U1, 10 * S_MODEL * U1), color="ink", width=1.0, dash="dashed")
    for k, (u, h) in enumerate(zip(U, H)):
        c.point((u, h), color="ink", r=2.0)
        c.text((u, h), "1 card" if k == 0 else f"{k + 1}", pos="below right")
    c.text((2.55, 10 * S_MODEL * 2.55), "model", pos="above left", halo=True)
    c.text((2.55, 10 * S_FIT * 2.55), "fit", pos="below right", color="accent", halo=True)
