"""A1, Chapter 5, fig:spc-hydrogen-levels. The levels of hydrogen in the Bohr model of the text, E_n = -13.6 eV/n^2,
to scale on the energy axis, for n = 1 to 6 and n = infinity at 0. The jumps down to n = 1 give the Lyman lines,
down to n = 2 the Balmer lines (drawn in the colour of each line), and down to n = 3 the Paschen lines.

The program checks the levels -13.6, -3.40, -1.51 and -0.85 eV, and that the jump from 3 to 2 gives 656 nm.
"""

from _a1_05 import HC_EV_NM, level
from _a1_05 import wl_colour_b as wl_colour

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

assert [f"{level(n):.2f}" for n in (1, 2, 3, 4)] == ["-13.60", "-3.40", "-1.51", "-0.85"]
assert round(HC_EV_NM / (level(3) - level(2))) == 656

INF = float("inf")
JUMPS = {"Lyman": (1, (2, 3, 4, 5), 1.2), "Balmer": (2, (3, 4, 5, 6), 3.4), "Paschen": (3, (4, 5, 6), 5.6)}

ALT = ("An energy level diagram of hydrogen. A vertical energy axis in electronvolts runs from minus 14 to 0. "
       "Horizontal lines mark the levels n equals 1 at minus 13.6 eV, 2 at minus 3.40 eV, 3 at minus 1.51 eV, 4 at "
       "minus 0.85 eV, then 5 and 6 crowded close below 0, and infinity at 0. Arrows down to level 1 are the Lyman "
       "series, long arrows in the ultraviolet. Shorter arrows down to level 2 are the Balmer series, drawn red, "
       "cyan, blue and violet. The shortest arrows, down to level 3, are the Paschen series in the infrared.")


@figure("a1-05-hydrogen-levels", size=(WIDE, 3.0), alt=ALT)
def hydrogen_levels(c):
    g = ph.Frame(c, (0, 8), (-14.5, 0.6), box=(0, 0, 8.0, 5.6))
    c.path([g(0, -14.5), g(0, 0.6) + (0, 0.2)], color="ink", width=style.AXIS, arrow="->")
    c.label(g(0, 0.6) + (0, 0.2), r"E\ (\mathrm{eV})", pos="right", gap=4)
    for e, lab in ((-13.6, "-13.6"), (-3.4, "-3.40"), (-1.51, "-1.51"), (0, "0")):
        c.tick(g(0, e), (1, 0))
        c.label(g(0, e), lab, pos="left", size="footnotesize", gap=2.6, tick=True)
    for n in (1, 2, 3, 4, 5, 6, INF):
        e = level(n)
        c.segment(g(0.3, e), g(7.0, e), color="ink" if n != INF else "muted", width=style.VECTOR,
                  dash="solid" if n != INF else "dashed")
    for n, lab in ((1, "n = 1"), (2, "n = 2"), (3, "n = 3"), (4, "n = 4"), (INF, r"n = \infty")):
        c.label(g(7.0, level(n)), lab, pos="right", size="footnotesize", gap=3)
    for name, (lo, ups, x) in JUMPS.items():
        for k, n in enumerate(ups):
            xx = x + 0.32 * k
            lam = HC_EV_NM / (level(n) - level(lo))
            col = wl_colour(lam) if name == "Balmer" else "ink"
            c.arrow(g(xx, level(n)), g(xx, level(lo)), color=col, width=style.VECTOR)
        c.text(g(x + 0.16 * (len(ups) - 1), level(lo)), name, pos="below", gap=3)
