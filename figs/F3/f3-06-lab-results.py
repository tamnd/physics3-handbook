"""F3, Chapter 6, fig:dvc-lab-results. The divergence and the curl of lab:dvc-magnet-map at the nine inner points.

The estimates of lab_estimates() and their errors from lab_sigma() for the simulated readings of magnet_lab(), in
uT/cm, against x, for the rows y = 0 (filled dots), y = -2 cm (open dots, drawn 0.2 cm to the left) and y = 2 cm (open
dots, drawn 0.2 cm to the right). The lines are the same stencil applied to the exact field of the dipole, lab_model():
the error of the grid, the same for y = 2 and y = -2 in the divergence and of opposite signs in the curl. The values
of the table of the lab, rounded to 0.1 uT/cm, are asserted. Each measured value lies within 1.1 (divergence) and 1.3
(curl) of its error of the line (asserted).
"""

import numpy as np
from _f3_06 import lab_estimates, lab_model, lab_sigma, magnet_lab

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

G, _ = magnet_lab()
DXX, _, _, DIV, CURL = lab_estimates(G)
_, SDIV, SCURL = lab_sigma(G)
XS, YS = (10.0, 12.0, 14.0), (-2.0, 0.0, 2.0)
MDIV = np.array([[lab_model(x, y)[0] for x in XS] for y in YS])
MCURL = np.array([[lab_model(x, y)[1] for x in XS] for y in YS])
TABLE = {  # (x, y): dBx/dx, div, sigma, grid error, curl, sigma, model curl
    (10, -2): (-23.9, -1.4, 2.1, -2.3, 2.1, 0.9, 2.9), (12, -2): (-13.0, -1.3, 1.2, -1.0, 1.3, 0.5, 0.9),
    (14, -2): (-6.9, -0.1, 0.7, -0.4, 0.4, 0.3, 0.3), (10, 0): (-28.9, -1.9, 2.4, -4.3, 0.4, 1.1, 0.0),
    (12, 0): (-15.6, -2.0, 1.4, -1.5, 0.8, 0.6, 0.0), (14, 0): (-7.9, -0.5, 0.8, -0.6, -0.1, 0.3, 0.0),
    (10, 2): (-24.7, -2.4, 2.1, -2.3, -2.2, 0.9, -2.9), (12, 2): (-12.2, -0.7, 1.1, -1.0, -0.6, 0.5, -0.9),
    (14, 2): (-6.9, -0.4, 0.7, -0.4, -0.6, 0.3, -0.3)}
for j, y in enumerate(YS):
    for i, x in enumerate(XS):
        got = [DXX[j, i], DIV[j, i], SDIV[j, i], MDIV[j, i], CURL[j, i], SCURL[j, i], MCURL[j, i]]
        want = TABLE[(int(x), int(y))]
        assert all(abs(g - w) <= 0.05 + 1e-9 for g, w in zip(got, want)), ((x, y), np.round(got, 3))
assert np.abs((DIV - MDIV) / SDIV).max() < 1.1 and np.abs((CURL - MCURL) / SCURL).max() < 1.3
assert abs(DIV[1, 1] / DXX[1, 1]) < 0.13

ALT = ("Simulated results, two graphs against x from 9 to 15 centimetres, each with nine points and their error "
       "bars. (a) The divergence, in microtesla per centimetre from minus 6 to 2: all points are a little below "
       "zero, from about minus 2.4 near the magnet to about minus 0.1 at the far side, and they lie close to two "
       "lines that rise from minus 4.3 and minus 2.3 toward zero. The error bars are largest near the magnet. "
       "(b) The curl, from minus 4 to 4: the points of the middle row lie near zero, the points of the row below "
       "lie above zero and those of the row above below zero, by up to about 2, close to lines that approach "
       "zero far from the magnet.")


def plot(f, Y, S, M, row):
    for j, (y, dx) in enumerate(zip(YS, (-0.2, 0.0, 0.2))):
        f.errorbars(np.array(XS) + dx, Y[j], yerr=S[j], cap=2.0, r=1.8, hollow=(y != 0.0))
    for y, dash in ((0.0, "solid"), (-2.0, "dashed"), (2.0, "dashed")):
        f.curve(lambda x: lab_model(x, y)[row], 9.6, 14.8, color="ink", width=style.CTRL, dash=dash)


@figure("f3-06-lab-results", size=(FULL, 2.3), panels=2, share=False, alt=ALT)
def results(a, b):
    f = ph.Frame(a, (9.0, 15.0), (-6.0, 2.0), box=(0, 0, 2.5, 1.9))
    f.axes("x", r"\nabla \cdot \mathbf{B}\ (\mu\mathrm{T/cm})", "cm", "", xticks=[10, 12, 14], yticks=[-6, -4, -2, 0, 2],
           over=0.2)
    a.segment(f(9.0, 0.0), f(15.0, 0.0), color="muted", width=style.GRID)
    plot(f, DIV, SDIV, MDIV, 0)
    a.text(f(9.2, 1.6), "simulated readings", pos="right", size="footnotesize", gap=0)
    a.caption = "the divergence"

    g = ph.Frame(b, (9.0, 15.0), (-4.0, 4.0), box=(0, 0, 2.5, 1.9))
    g.axes("x", r"(\nabla \times \mathbf{B})_z\ (\mu\mathrm{T/cm})", "cm", "", xticks=[10, 12, 14],
           yticks=[-4, -2, 0, 2, 4], over=0.2)
    plot(g, CURL, SCURL, MCURL, 1)
    b.caption = "the curl"
