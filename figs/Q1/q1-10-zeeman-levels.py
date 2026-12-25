"""Q1, Chapter 10, fig:stg-zeeman-levels. The normal Zeeman effect of the red line of cadmium, 643.847 nm (NIST ASD,
kramida2026): the upper level has l = 2 and the lower l = 1, and the spins add to zero. (a) In a field each level
splits into 2l + 1 sublevels E = E0 + m_l mu_B B (eq:stg-zeeman-levels) with the same spacing, drawn 0.32 units for
mu_B B. Of the 15 pairs of sublevels, the 9 with m_l changing by 0 or +-1 give light; they fall into three groups of
one energy each, drawn as solid (no change) and dashed (+-1) arrows. (b) The spectrum: three lines, Delta lambda =
e B lambda^2/(4 pi m_e c) apart (eq:stg-zeeman-dl), labelled with m_l of the upper sublevel minus m_l of the lower one; +1 has
the larger photon energy and the shorter wavelength. The spacing is not to scale. The program checks the counts and
that each group has one energy.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two panels. Panel a: an energy level diagram. On the left, without field, an upper level labelled l = 2 and a "
       "lower level labelled l = 1 joined by one arrow. On the right, in a field, the upper level is split into five "
       "evenly spaced lines labelled m l from 2 to minus 2 and the lower level into three lines labelled 1, 0 and "
       "minus 1, with the same spacing. Nine downward arrows join them: three solid arrows with no change of m l in "
       "the middle, and three dashed arrows on each side for a change of plus or minus one. Panel b: a spectrum with "
       "three vertical lines above a wavelength axis, labelled 0 at the centre, plus one on the left and minus one on "
       "the right, for m l of the upper sublevel minus m l of the lower one. The spacing between neighbouring lines is marked Delta lambda.")

S = 0.32
UP, LOW = 3.0, 0.0
PAIRS = [(mu, ml) for mu in range(-2, 3) for ml in range(-1, 2)]
ALLOWED = [(mu, ml) for mu, ml in PAIRS if abs(mu - ml) <= 1]
assert len(PAIRS) == 15 and len(ALLOWED) == 9
ENERGIES = {d: {round((UP + mu * S) - (LOW + ml * S), 9) for mu, ml in ALLOWED if mu - ml == d} for d in (-1, 0, 1)}
assert all(len(v) == 1 for v in ENERGIES.values())
X0 = 1.7
GROUPS = [(1, X0 + 0.35), (0, X0 + 1.45), (-1, X0 + 2.55)]


@figure("q1-10-zeeman-levels", size=(FULL, 2.5), panels=2, ratios=(1.7, 1), share=False, alt=ALT)
def zeeman_levels(a, b):
    for y, name in ((UP, r"l = 2"), (LOW, r"l = 1")):
        a.segment((0, y), (0.9, y), color="ink", width=style.CURVE)
        a.label((0, y), name, pos="left", size="footnotesize", gap=3)
    a.arrow((0.45, UP - 0.05), (0.45, LOW + 0.05), color="accent", width=style.VECTOR)
    a.text((0.45, UP + 0.9), "no field", pos="center", size="footnotesize")
    a.text((X0 + 1.6, UP + 0.9), "in a field", pos="center", size="footnotesize")
    xe = X0 + 3.2
    for base, ms in ((UP, range(-2, 3)), (LOW, range(-1, 2))):
        for m in ms:
            y = base + m * S
            a.segment((0.9, base), (X0, y), color="muted", width=style.CONSTR)
            a.segment((X0, y), (xe, y), color="ink", width=style.VECTOR)
            a.label((xe, y), str(m), pos="right", size="footnotesize", gap=3)
    a.label((xe + 0.05, UP + 2.6 * S), r"m_l", pos="right", size="footnotesize", gap=3)
    for d, x in GROUPS:
        for i, ml in enumerate((-1, 0, 1)):
            mu = ml + d
            xx = x + 0.28 * i
            a.arrow((xx, UP + mu * S), (xx, LOW + ml * S), color="accent", width=style.VECTOR,
                    dash="solid" if d == 0 else "dashed")
    g = ph.Frame(b, (-2, 2), (0, 2), box=(0, 0, 3.0, 2.4))
    b.arrow(g(-1.9, 0), g(2.0, 0), color="ink", width=style.AXIS)
    b.label(g(2.0, 0), r"\lambda", pos="right", size="footnotesize", gap=3)
    for x, name in ((-1, "+1"), (0, "0"), (1, "-1")):
        b.segment(g(x, 0), g(x, 1.5), color="accent", width=style.CURVE)
        b.label(g(x, 0), name, pos="below", size="footnotesize", gap=3)
    b.arrow(g(0, 1.75), g(1, 1.75), color="ink", width=style.CTRL, both=True)
    b.label(g(0.5, 1.75), r"\Delta\lambda", pos="above", size="footnotesize", gap=2)
