"""F7, Chapter 1, fig:rdp-numerals, Section 1 (how numbers change in copying). Six Greek letters used as numbers,
with their values, and three pairs that copyists confused (Peters and Knobel 1915, pages 9 and 10): alpha and delta,
an error of 3; alpha and lambda, 29; epsilon and theta, 4. In a longitude or a latitude the error is in degrees."""

import numpy as np

from phb.figlib import figure

LETTERS = [(r"\mathrm{A}", "alpha", 1), (r"\Delta", "delta", 4), (r"\mathrm{E}", "epsilon", 5),
           (r"\Theta", "theta", 9), (r"\mathrm{K}", "kappa", 20), (r"\Lambda", "lambda", 30)]
PAIRS = [(0, 1, 0.35), (2, 3, 0.35), (0, 5, 0.95)]
X = [0.8 * k for k in range(6)]
assert [LETTERS[b][2] - LETTERS[a][2] for a, b, _ in PAIRS] == [3, 4, 29]

ALT = ("Six Greek capital letters in a row with their values below them: alpha 1, delta 4, epsilon 5, theta 9, "
       "kappa 20 and lambda 30. Curved lines join alpha with delta, labelled 3 degrees, alpha with lambda, labelled "
       "29 degrees, and epsilon with theta, labelled 4 degrees.")


@figure("f7-01-numerals", size=(4.2, 1.9), aspect="equal", alt=ALT)
def numerals(c):
    for x, (sym, name, val) in zip(X, LETTERS):
        c.label((x, 0), sym, pos="center", size="Large")
        c.text((x, -0.3), str(val), pos="center")
        c.text((x, -0.55), name, pos="center", color="muted")
    for a, b, h in PAIRS:
        xa, xb = X[a], X[b]
        t = np.linspace(0, np.pi, 40)
        mid, half = (xa + xb) / 2, (xb - xa) / 2
        pts = np.stack([mid - half * np.cos(t), 0.22 + h * np.sin(t)], axis=1)
        c.curve(pts, color="accent", width=0.8)
        c.label((mid, 0.22 + h), f"{LETTERS[b][2] - LETTERS[a][2]}^\\circ", pos="above", color="accent", gap=1.5)
