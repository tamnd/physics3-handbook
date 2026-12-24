"""Q1, Chapter 10, fig:stg-bands. A model of the trace across the middle of the plate, for silver atoms with mu =
mu_B at 0.201 mm from the knife edge, where the gradient G = 1.81 T/mm was measured in 1922; D = 3.5 cm and T = 1323
K. In the beam the number of atoms with the kinetic energy K goes as K exp(-K/kT), and an atom with mu_z = +-mu
lands at z = +-z1 kT/K, with z1 = mu G D^2/(4 kT) (eq:stg-splitting). So each band has the density z^-3 exp(-z1/z).
A classical moment with mu_z = mu cos(theta), cos(theta) spread evenly, gives n(z) ~ 2 - exp(-X)(X^2 + 2X + 2) with X
= z1/|z|. Both are blurred by a slit image 0.08 mm wide (a box) and hold the same number of atoms. The program
checks that the peaks of the two-state curve lie 0.209 mm apart.
"""

import numpy as np
from _q1_01 import K_B, rows

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of the number of atoms, in arbitrary units, against the position across the trace from minus 0.4 to "
       "0.4 mm. A solid curve has two peaks at minus 0.104 and plus 0.104 mm and falls nearly to zero at the centre. "
       "A dashed curve, labelled classical, has one maximum at the centre, higher than the peaks of the solid "
       "curve. Two short vertical lines at minus 0.10 and plus 0.10 mm are labelled b, 1922.")

MU_B = 9.2740100657e-24
T, D, G, W = 1323.0, 0.035, 1.81e3, 0.08
Z1 = MU_B * G * D ** 2 / (4 * K_B * T) * 1e3                  # mm
SETUP = {r["quantity"]: float(r["value"]) for r in rows("gerlach-stern1922", "setup")}
B_MID = SETUP["trace with field width b"]
ZS = np.linspace(-1.5, 1.5, 15001)
DZ = ZS[1] - ZS[0]
BOX = np.ones(int(round(W / DZ)))
BOX /= BOX.sum()
AZ = np.maximum(np.abs(ZS), 1e-9)
TWO = np.where(ZS > 1e-6, AZ ** -3.0 * np.exp(-Z1 / AZ), 0.0)
TWO = TWO + TWO[::-1]
X = Z1 / AZ
CLASS = 2 - np.exp(-X) * (X * X + 2 * X + 2)
TWO = np.convolve(TWO, BOX, mode="same")
CLASS = np.convolve(CLASS, BOX, mode="same")
TWO /= TWO.sum() * DZ
CLASS /= CLASS.sum() * DZ
POS = ZS > 0
PEAK = float(ZS[POS][np.argmax(TWO[POS])])
assert abs(2 * PEAK - 0.209) < 0.0015, 2 * PEAK
assert 1.5 < CLASS.max() / TWO.max() < 1.7 and abs(ZS[np.argmax(CLASS)]) < 0.01
SEL = np.abs(ZS) <= 0.4
SCALE = 1.0 / TWO.max()


@figure("q1-10-bands", size=(FULL * 0.8, 2.3), alt=ALT)
def bands(c):
    g = ph.Frame(c, (-0.4, 0.4), (0, 1.8), box=(0, 0, 4.0, 2.2))
    g.axes("z", "n", "mm", "", xticks=(-0.4, -0.2, 0, 0.2, 0.4), yticks=(0, 0.5, 1, 1.5), grid=False)
    g.curve((ZS[SEL], CLASS[SEL] * SCALE), color="ink", width=style.CURVE, dash="dashed")
    g.curve((ZS[SEL], TWO[SEL] * SCALE), color="accent", width=style.CURVE)
    k = int(np.argmin(np.abs(ZS - 0.05)))
    c.text(g(0.05, float(CLASS[k] * SCALE)), "classical", pos="right", size="footnotesize", gap=4)
    for x in (-B_MID / 2, B_MID / 2):
        g.curve(([x, x], [1.62, 1.74]), color="ink", width=style.VECTOR)
    c.text(g(B_MID / 2, 1.68), "b, 1922", pos="right", size="footnotesize", gap=3)
