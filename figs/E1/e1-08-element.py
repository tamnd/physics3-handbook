"""E1, Chapter 8, fig:bsv-element. (a) The Biot-Savart law for one current element: an element I dl on a curved
wire, the vector r from the element to the point P, the angle theta between dl and r, and dB at P, into the page
(dl x r points into the page for this geometry: dl up and to the right, r to the lower right). (b) The size of dB at
a fixed distance against theta: dB is proportional to sin(theta), largest at 90 degrees and zero along the wire."""

import math

import numpy as np
from _e1_02 import Frame
from _e1_08 import field_in

from phb.figlib import FULL, figure, style

T = np.linspace(-1.2, 1.4, 80)
WIRE = np.stack([T, 0.35 * T**2 - 0.2 * T], axis=1)
S = np.array([0.2, 0.35 * 0.04 - 0.04])
D = np.array([1.0, 0.7 * 0.2 - 0.2])
D = D / np.linalg.norm(D)
P = np.array([1.5, -1.0])
R = P - S
assert D[0] * R[1] - D[1] * R[0] < 0  # dl x r along -z: into the page
TH = math.degrees(math.acos(float(D @ R) / np.linalg.norm(R)))
TS = np.linspace(0, 180, 181)

ALT = ("(a) A curved wire with a short accent arrow on it labelled I dl. A vector r goes from the arrow to a point P "
       "below and to the right. The angle theta is marked between the arrow and r. At P a cross in a circle shows "
       "the field dB into the page. (b) A graph of dB against theta from 0 to 180 degrees: half a sine wave, zero at "
       "both ends and largest at 90 degrees.")


@figure("e1-08-element", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def element(a, b):
    a.path(WIRE, color="ink", width=style.CURVE)
    a.arrow(S - 0.05 * D, S + 0.45 * D, color="accent", width=1.2)
    a.label(S + 0.3 * D, r"I\,\mathrm{d}\boldsymbol{\ell}", pos="above left", color="accent", gap=4)
    a.arrow(S, P, color="ink", width=style.VECTOR, label=r"\mathbf{r}", pos="above right", at=0.55)
    a.angle(S, P, S + D, r"\theta", r=14)
    field_in(a, P, r=0.11)
    a.label(P, r"\mathrm{d}\mathbf{B}", pos="right", color="accent", gap=7)
    a.label(P, "P", pos="below", gap=7)
    a.caption = "one current element"

    f = Frame(b, (0, 180), (0, 1.1), (0, 0, 3.6, 2.0))
    f.axes(r"\theta", r"\mathrm{d}B/\mathrm{d}B_\mathrm{max}", xticks=(0, 45, 90, 135, 180),
           xticklabels=("0", r"45^\circ", r"90^\circ", r"135^\circ", r"180^\circ"), yticks=(0, 0.5, 1))
    f.curve(TS, np.sin(np.radians(TS)), color="accent")
    f.mark(TH, math.sin(math.radians(TH)), color="ink")
    b.label(f(TH, math.sin(math.radians(TH))), r"\sin\theta", pos="below right", color="accent", gap=5)
    b.caption = "the size against the angle"
