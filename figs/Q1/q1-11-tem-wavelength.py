"""Q1, Chapter 11, fig:dbw-tem-wavelength. The wavelength of electrons against the accelerating voltage V from 1 kV
to 1 MV, on logarithmic axes: lambda = h/sqrt(2 m_e e V (1 + eV/(2 m_e c^2))) (eq:dbw-relativistic), and dashed
the same without the correction of relativity, h/sqrt(2 m_e e V). Dots mark 100, 200 and 300 kV, the voltages of
ex:dbw-tem-limit and exr:dbw-tem-voltages: 3.70, 2.51 and 1.97 pm. The program checks those values and the ratio of
the two curves at 300 kV, 1.137.
"""

import math

from _q1_01 import C, E, H, M_E, log_ticks

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph on logarithmic axes of the electron wavelength in picometres, from 0.1 to 100, against the "
       "accelerating voltage in volts, from 10 to the 3 to 10 to the 6. A solid line falls from 39 pm at 1 kV to "
       "0.87 pm at 1 MV, bending a little downwards at the right. A dashed line, labelled without relativity, "
       "starts on the solid line and lies above it at high voltages, reaching 1.23 pm at 1 MV. Three dots on the "
       "solid line mark 100, 200 and 300 kV, at 3.70, 2.51 and 1.97 pm.")


def lam(v, rel=True):
    return H / math.sqrt(2 * M_E * E * v * (1 + (E * v / (2 * M_E * C ** 2) if rel else 0))) * 1e12


assert [round(lam(v), 2) for v in (1e5, 2e5, 3e5)] == [3.70, 2.51, 1.97]
assert round(lam(3e5, False) / lam(3e5), 3) == 1.137
assert (round(lam(1e3)), round(lam(1e6), 2), round(lam(1e6, False), 2)) == (39, 0.87, 1.23)


@figure("q1-11-tem-wavelength", size=(FULL, 2.4), alt=ALT)
def tem_wavelength(c):
    g = ph.Frame(c, (3, 6), (-1, 2), box=(0, 0, 5.0, 2.1))
    g.axes("V", r"\lambda", "V", "pm", xticks=[], yticks=[], grid=False)
    log_ticks(c, g, 3, 6, -1, "x")
    log_ticks(c, g, -1, 2, 3, "y", labels={-1: "0.1", 0: "1", 1: "10", 2: "100"})
    g.curve(lambda x: math.log10(lam(10 ** x, False)), 3, 6, color="muted", width=style.VECTOR, dash="dashed", n=200)
    g.curve(lambda x: math.log10(lam(10 ** x)), 3, 6, color="accent", width=style.VECTOR, n=200)
    c.text(g(5.55, math.log10(lam(10 ** 5.55, False))), "without relativity", pos="above right", size="footnotesize",
           gap=3)
    for v, pos in ((1e5, "above right"), (2e5, "above right"), (3e5, "above right")):
        g.point(math.log10(v), math.log10(lam(v)), color="ink", r=2.0)
    c.text(g(5.0, math.log10(lam(1e5))), "100 kV", pos="below left", size="footnotesize", gap=3)
    c.text(g(math.log10(2e5), math.log10(lam(2e5))), "200 kV", pos="below left", size="footnotesize", gap=3)
    c.text(g(math.log10(3e5), math.log10(lam(3e5))), "300 kV", pos="below", size="footnotesize", gap=12)
