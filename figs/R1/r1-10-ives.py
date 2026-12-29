"""R1, Chapter 10, fig:dop-ives and ex:dop-hbeta. The eight lines of H-beta that H. E. Ives and G. R. Stilwell
measured in 1938, as tabled by Wang (arXiv:2212.13107, Table I) from their Tables I and III; the
same numbers are in data/R1/ives-stilwell-1938. Row 163 is plotted as printed (15.30, 0.0225); see the
note on it in that data set.

Across, the first-order shift beta lambda_0 in nm, computed from the voltage. Up, the measured shift of the mean of the
forward and backward lines in pm. Open circles: atoms from ions H2+; filled: atoms from ions H3+. The accent curve is
the shift of a slow clock, beta^2 lambda_0 / 2 = (beta lambda_0)^2 / (2 lambda_0), eq:dop-mean-shift, with lambda_0 =
486.13 nm. The light line at zero is the shift without time dilation. Measured over predicted lies in 0.911 ... 1.035.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

LAMBDA0 = 486.13  # nm, H-beta
# plate, ion, beta lambda_0 computed (angstrom), measured shift of the mean (angstrom)
ROWS = [(169, "H3", 10.62, 0.011), (160, "H2", 14.04, 0.0185), (163, "H2", 15.30, 0.0225),
        (170, "H2", 16.34, 0.027), (165, "H3", 13.88, 0.0205), (172, "H2", 18.50, 0.0345),
        (172, "H3", 15.05, 0.0215), (177, "H2", 21.55, 0.047)]


def slow_clock(x_nm: float) -> float:
    """The shift of the mean in pm for a first-order shift x_nm in nm."""
    return 1000.0 * x_nm ** 2 / (2.0 * LAMBDA0)


POINTS = [(ion, x / 10.0, d * 100.0) for _, ion, x, d in ROWS]
RATIOS = [y / slow_clock(x) for _, x, y in POINTS]
assert len(POINTS) == 8 and abs(min(RATIOS) - 0.911) < 0.002 and abs(max(RATIOS) - 1.035) < 0.002
assert abs(slow_clock(1.850) - 3.52) < 0.01 and abs(slow_clock(2.4) - 5.92) < 0.01

X0, X1, Y0, Y1 = 0.0, 2.4, 0.0, 6.0
ALT = ("A graph with the first-order shift beta lambda zero across, in nanometres from 0 to 2.4, and the shift of "
       "the mean of the two lines up, in picometres from 0 to 6. An accent curve rises from the origin like a "
       "parabola to 5.9 picometres at the right edge. Eight measured points lie on it or a little below it, between "
       "1.1 and 2.2 nanometres across and 1.1 and 4.7 picometres up: five open circles for the ions H two plus and "
       "three filled ones for H three plus. A light horizontal line at zero marks the shift without time dilation; "
       "no point lies near it. A key at the upper left names the two kinds of point.")


@figure("r1-10-ives", size=(FULL, 2.6), aspect="auto", alt=ALT)
def ives(c):
    f = ph.Frame(c, (X0, X1), (Y0, Y1), box=(0.0, 0.0, 4.2, 2.1))
    f.axes(r"\beta\lambda_0", r"\Delta\lambda", "nm", "pm", xticks=[0, 0.4, 0.8, 1.2, 1.6, 2.0, 2.4],
           yticks=[0, 1, 2, 3, 4, 5, 6], grid=False)
    n = 120
    xs = [X1 * i / n for i in range(n + 1)]
    c.path([f(X0, 0.0), f(X1, 0.0)], color="light", width=style.VECTOR)
    f.curve((xs, [slow_clock(x) for x in xs]), color="accent")
    c.text(f(2.12, slow_clock(2.12)), r"$\beta^2\lambda_0/2$", pos="above left", gap=4, color="accent")
    c.text(f(2.0, 0.0), "no time dilation", pos="above", gap=3, color="ink")
    for ion, x, y in POINTS:
        f.point(x, y, color="ink", r=1.4, hollow=(ion == "H2"))
    key = [(r"$\mathrm{H_2^+}$", True), (r"$\mathrm{H_3^+}$", False)]
    for i, (name, hollow) in enumerate(key):
        y = 5.4 - 0.75 * i
        f.point(0.12, y, color="ink", r=1.4, hollow=hollow)
        c.text(f(0.2, y), name, pos="right", gap=0, color="ink")
