"""Q1, Chapter 8, fig:bhr-rydberg-mass. The share by which every line of an atom with one electron is longer than for
a nucleus at rest, (lambda_M - lambda_inf)/lambda_inf = m_e/M (eq:bhr-rm), against M/m_e on log axes. The dots are
positronium (M = m_e), muonium (the positive muon, 206.7682827 m_e), and the nuclei of H, D and T (1836.152673426,
3670.482967655 and 5496.92153573 m_e), all CODATA 2022.
"""

import math

from _q1_01 import log_ticks

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A plot on logarithmic axes. The horizontal axis is the mass of the nucleus over the electron mass, from 1 to"
       " one million. The vertical axis is the relative shift of a line from the value for a nucleus at rest, from "
       "ten to the minus 6 to 1. A straight line falls with slope minus 1. Dots on the line are labelled Ps at 1, Mu "
       "near 207, H near 1836, D near 3670 and T near 5497.")

MASS = [("Ps", 1.0, "right"), ("Mu", 206.7682827, "above right"), ("H", 1836.152673426, "below left"),
        ("D", 3670.482967655, "above right"), ("T", 5496.92153573, "above right")]
assert [round(m) for _, m, _ in MASS] == [1, 207, 1836, 3670, 5497]


@figure("q1-08-rydberg-mass", size=(FULL, 2.9), alt=ALT)
def rydberg_mass(c):
    g = ph.Frame(c, (0, 6), (-6, 0), box=(0, 0, 7.2, 4.6))
    c.path([g(0, -6), g(6, -6) + (0.3, 0)], color="ink", width=style.AXIS, arrow="->")
    c.path([g(0, -6), g(0, 0) + (0, 0.3)], color="ink", width=style.AXIS, arrow="->")
    dec = {0: "1", 1: "10"}
    log_ticks(c, g, 0, 6, -6, labels=dec)
    log_ticks(c, g, -6, 0, 0, which="y", labels=dec)
    c.label(g(6, -6) + (0.3, 0), r"M/m_\mathrm{e}", pos="right", gap=3)
    c.label(g(0, 0) + (0.12, 0.3), r"(\lambda_M - \lambda_\infty)/\lambda_\infty", pos="right", gap=4)
    c.segment(g(0, 0), g(6, -6), color="ink", width=style.CURVE)
    for name, m, pos in MASS:
        x = math.log10(m)
        g.point(x, -x, color="accent", r=2.2)
        c.label(g(x, -x), rf"\mathrm{{{name}}}", pos=pos, size="footnotesize", gap=3)
    c.label(g(4.6, -4.6), r"m_\mathrm{e}/M", pos="above right", size="footnotesize", gap=4)
