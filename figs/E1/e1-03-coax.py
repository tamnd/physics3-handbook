"""E1, Chapter 3, fig:gau-coax. A coaxial cable: an inner wire of radius a = 1 mm with charge lambda = +5 nC/m and an
outer tube of radius b = 3.5 mm with -lambda, on its inner surface (a Gaussian cylinder in the metal of the
tube encloses zero charge). (a) The cross-section with two Gaussian cylinders (seen end on): the
one between the conductors encloses lambda per length, the one outside encloses nothing. (b) E(r) from Gauss's law:
zero in the wire, lambda/(2 pi eps0 r) between (89.9 kN/C at a, 44.9 kN/C at 2 mm, assert), zero outside. The field
arrows in (a) have lengths in proportion to E."""

import numpy as np
from _e1_03 import EPS0, Frame

from phb.figlib import FULL, figure, style, tint

LAM, A, B = 5e-9, 1.0, 3.5  # C/m, mm, mm


def E(r_mm):
    return 0.0 if r_mm < A or r_mm > B else LAM / (2 * np.pi * EPS0 * r_mm * 1e-3) / 1e3  # kN/C


assert abs(E(1.0) - 89.88) < 0.01 and abs(E(2.0) - 44.94) < 0.01 and E(4.0) == 0
RS = np.linspace(0, 5, 501)

ALT = ("(a) The end view of a coaxial cable: a positive inner wire, a negative outer tube, two dashed circles, one "
       "between the conductors and one outside the tube, and field arrows that point outward from the wire to the "
       "tube and get shorter with distance. (b) A graph of the field against r from 0 to 5 millimetres: zero in the "
       "wire, about 90 kilonewtons per coulomb at its surface, falling as one over r to the tube, and zero outside.")


@figure("e1-03-coax", size=(FULL, 2.3), panels=2, ratios=(1, 1.5), share=False, alt=ALT)
def coax(a, b):
    a.circle((0, 0), B, color="ink", width=1.6, fill=None)
    a.circle((0, 0), A, color="accent", width=style.VECTOR, fill=tint("accent", 0.5))
    a.label((0, 0), r"+\lambda", pos="center")
    for t in np.radians(np.arange(0, 360, 45) + 22.5):   # -lambda sits on the inner surface of the tube
        u = np.array([np.cos(t), np.sin(t)])
        a.label((B - 0.35) * u, "-", pos="center", gap=0)
    for t in np.radians(np.arange(0, 360, 45)):
        u = np.array([np.cos(t), np.sin(t)])
        for r0 in (1.2, 2.4):
            a.arrow(r0 * u, (r0 + 0.012 * E(r0)) * u, width=style.VECTOR)
    a.circle((0, 0), 2.0, color="accent", dash="dashed", width=style.VECTOR)
    a.circle((0, 0), 4.3, color="accent", dash="dashed", width=style.VECTOR)
    a.label((2.0 * 0.707, -2.0 * 0.707), "S_1", pos="below right", color="accent", halo=True)
    a.label((4.3 * 0.707, -4.3 * 0.707), "S_2", pos="below right", color="accent", halo=True)
    a.caption = "the end view"

    f = Frame(b, (0, 5), (0, 100), (0, 0, 3.4, 2.4))
    f.axes(r"r\ (\mathrm{mm})", r"E\ (\mathrm{kN/C})", xticks=(0, 1, 2, 3, 4, 5), yticks=(0, 25, 50, 75, 100))
    f.vline(A, color="muted", width=style.CTRL, dash="dashed")
    f.vline(B, color="muted", width=style.CTRL, dash="dashed")
    for part in (RS[RS < A], RS[(RS >= A) & (RS <= B)], RS[RS > B]):
        f.curve(part, [E(r) for r in part], color="accent")
    b.label(f(2.2, E(2.2)), r"\frac{\lambda}{2\pi\varepsilon_0 r}", pos="above right", color="accent")
    b.text(f(A / 2, 100), "wire", pos="above", color="mutedtext")
    b.text(f(B, 100), "tube", pos="above", color="mutedtext")
    b.caption = "the field"
