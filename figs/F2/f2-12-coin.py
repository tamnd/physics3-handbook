"""F2, Chapter 12, fig:sys-coin. The density of the coin of Chapter 7 by two methods and the alloy (sec:sys-finding).

The stack as a cylinder (the lab of Chapter 7, CN_CYL_RHO with CN_CYL_U) and the coins in water (ex:sys-coin, CN_RHO
with CN_U), each with +-2 standard uncertainties, both from simulated readings, and the density of the alloy CN_ALLOY
as a dashed line. The asserts check the numbers of the caption.
"""

from _f2_12 import CN_ALLOY, CN_CYL_RHO, CN_CYL_U, CN_RHO, CN_U, hbar, numline

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

assert (f"{CN_CYL_RHO:.3f}", f"{2 * CN_CYL_U:.3f}") == ("7.256", "0.051")
assert (f"{CN_RHO:.3f}", f"{2 * CN_U:.3f}") == ("8.912", "0.092")
assert CN_ALLOY == 8.9

ALT = ("A number line of the density in g/cm^3 from 7.0 to 9.2. A dot with a short bar at 7.256, labelled cylinder. A "
       "second dot with a short bar at 8.912, labelled water. A dashed vertical line at 8.9, labelled alloy, passes "
       "through the bar of the second dot.")


@figure("f2-12-coin", size=(FULL, 1.4), aspect="auto", alt=ALT)
def coin(c):
    f = ph.Frame(c, (7.0, 9.2), (0, 1), box=(0, 0, 4.2, 0.95))
    numline(c, f, (7.0, 7.5, 8.0, 8.5, 9.0), r"\rho\;(\mathrm{g/cm^3})")
    c.segment(f(CN_ALLOY, 0), f(CN_ALLOY, 1), color="muted", width=style.CTRL, dash="dashed")
    c.label(f(CN_ALLOY, 1), r"\text{alloy}", pos="above", color="muted")
    for rho, u, name, y, col in ((CN_CYL_RHO, CN_CYL_U, r"\text{cylinder}", 0.45, "ink"),
                                 (CN_RHO, CN_U, r"\text{water}", 0.45, "accent")):
        hbar(c, f, rho - 2 * u, rho + 2 * u, y, color=col)
        f.point(rho, y, r=2.0, color=col)
        c.label(f(rho - 2 * u, y), name, pos="left", color=col)
