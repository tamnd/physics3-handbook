"""E1, Chapter 3, fig:gau-mis-dipole-flux. Zero flux does not mean zero field. (a) A dipole (+q and -q, 0.8 apart) in a
Gaussian sphere of radius 1.4, cut through its centre, with the field lines of the pair: 16 lines leave +q (the 8 of
the upper half traced, the rest their mirror), all end on -q, and every line that goes out through the sphere comes back in through it (counted, assert). (b) The normal part of the
field on the sphere against the polar angle: positive on the half near +q, negative on the other half. Weighted by the
area of each strip, 2 pi R^2 sin(theta) d(theta), it adds to zero (assert, numerical integral), although the field is
nowhere zero on the sphere (assert)."""

import math

import numpy as np
from _e1_03 import Frame, charge, crossings, draw_lines, lines

from phb.figlib import FULL, figure, style

D, R = 0.4, 1.4
CHARGES = [(1.0, (D, 0.0)), (-1.0, (-D, 0.0))]
BOX = (-2.4, 2.4, -1.9, 1.9)
UPPER = lines(CHARGES, per_unit=16, box=(-40, 40, -40, 40), r0=0.12, h=0.02, offset=0.5, nmax=8000)[:8]
PATHS = UPPER + [p * np.array([1.0, -1.0]) for p in UPPER]   # the lower half is the mirror of the upper half
assert all(np.hypot(*p[-1]) < 0.7 for p in PATHS)            # every line ends on -q
CIRCLE = np.stack([R * np.cos(np.linspace(0, 2 * math.pi, 361)), R * np.sin(np.linspace(0, 2 * math.pi, 361))],
                  axis=1)
OUT, IN, _, _ = crossings(PATHS, CIRCLE)
assert OUT == IN and OUT > 0


def en(th):
    """The normal part of the field (k q = 1) at the polar angle th from the axis of the dipole, in space."""
    p = np.array([R * math.cos(th), R * math.sin(th), 0.0])
    e = np.zeros(3)
    for q, (x, y) in CHARGES:
        r = p - np.array([x, y, 0.0])
        e += q * r / np.linalg.norm(r) ** 3
    return float(e @ p / R), float(np.linalg.norm(e))


TH = np.linspace(0, math.pi, 721)
EN = np.array([en(t)[0] for t in TH])
EMAG = np.array([en(t)[1] for t in TH])
FLUX = float(np.trapezoid(EN * 2 * math.pi * R**2 * np.sin(TH), TH))
assert abs(FLUX) < 1e-4 and EMAG.min() > 0.05

ALT = ("(a) A positive and a negative charge close together inside a dashed circle, the cut through a Gaussian sphere. "
       "Field lines leave the positive charge; some go out through the circle on the right and come back in on the "
       "left to end on the negative charge. As many lines go out as come in. (b) A graph of the normal part of the "
       "field on the sphere against the angle from the axis: positive near 0 degrees, zero at 90 degrees and negative "
       "near 180 degrees. The field is not zero anywhere on the sphere, but the flux is zero.")


@figure("e1-03-mis-dipole-flux", size=(FULL, 2.4), panels=2, ratios=(1.15, 1), share=False, alt=ALT)
def dipole(a, b):
    draw_lines(a, PATHS, width=style.CTRL, heads=(0.3, 0.7), clip=BOX)
    a.path(CIRCLE, color="accent", dash="dashed", width=style.VECTOR)
    charge(a, (D, 0), 1, r=0.12)
    charge(a, (-D, 0), -1, r=0.12)
    a.label((R, 0), "S", pos="right", color="accent", halo=True)
    a.caption = rf"{OUT} lines out, {IN} in"

    f = Frame(b, (0, 180), (-1.5, 1.5), (0, 0, 2.7, 2.2))
    f.axes(r"\theta\ (°)", r"E_n/(kq/R^2)", xticks=(0, 90, 180), yticks=(-1, 0, 1), xaxis_at=0,
           xticklabels=("", "90", "180"))   # the 0 of theta would sit on the E_n axis
    f.curve(np.degrees(TH), EN * R**2, color="accent")
    b.label(f(120, 0.6), r"\Phi_E = 0", pos="right", halo=True)
    b.caption = "the normal field on the sphere"
