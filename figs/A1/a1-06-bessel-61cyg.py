"""A1, Chapter 6, fig:dst-bessel. The parallax of 61 Cygni: Bessel's values with his mean errors, against Gaia DR3.

Bessel measured 61 Cygni against two faint stars, a at 8 arcminutes and b at 12 arcminutes, and found 0.3690" +-
0.0283" from a, 0.2605" +- 0.0278" from b, and 0.3136" +- 0.0202" from the two together (Bessel 1838, as Hoeg 2011
gives them); two years later he gave 0.3483" +- 0.0141" (Bessel 1840, from Hoeg 2011). Gaia DR3 gives the parallaxes
of the two stars of 61 Cygni, A and B, from data/A1/gaia-dr3-sky-counts/extract/stars.csv; their standard
uncertainties, near 0.03 mas, are far smaller than the dots. Bessel's errors are mean errors, the standard
uncertainties of his time. The bars are 1 sigma.
"""

import _a1_06 as k
from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

S = k.gaia_stars()
GA, GB = (float(S[n]["parallax_mas"]) / 1000 for n in ("61 Cygni A", "61 Cygni B"))
EA, EB = (float(S[n]["parallax_error_mas"]) / 1000 for n in ("61 Cygni A", "61 Cygni B"))
assert abs(GA - 0.286) < 0.001 and abs(GB - 0.286) < 0.001 and max(EA, EB) < 0.0001
GAIA = (GA + GB) / 2
ROWS = (("Bessel 1838, from a", 0.3690, 0.0283), ("Bessel 1838, from b", 0.2605, 0.0278),
        ("Bessel 1838, a and b", 0.3136, 0.0202), ("Bessel 1840", 0.3483, 0.0141),
        ("Gaia DR3, 61 Cyg A", GA, EA), ("Gaia DR3, 61 Cyg B", GB, EB))
OFF = [(p - GAIA) / e for _, p, e in ROWS[:4]]
assert abs(OFF[2] - 1.37) < 0.02 and abs(OFF[3] - 4.4) < 0.05

ALT = ("A plot of the parallax of 61 Cygni in arcseconds, from 0.22 to 0.42, with one row for each value and a dot "
       "with a horizontal error bar. Bessel in 1838: 0.369 plus or minus 0.028 from his star a, 0.261 plus or minus "
       "0.028 from star b, and 0.314 plus or minus 0.020 from the two together. Bessel in 1840: 0.348 plus or minus "
       "0.014. Gaia DR3: 0.286 for star A and 0.286 for star B, with error bars too small to see. A dashed vertical "
       "line marks the value of Gaia.")


@figure("a1-06-bessel-61cyg", size=(WIDE, 1.95), aspect="auto", alt=ALT)
def bessel(c):
    n = len(ROWS)
    f = ph.Frame(c, (0.22, 0.42), (-0.5, n - 0.5), box=(0, 0, 2.6, 1.7))
    f.axes("", "", xticks=[0.25, 0.30, 0.35, 0.40], yticks=[], grid=False, over=(0.12, 0.0))
    for t in (0.25, 0.30, 0.35, 0.40):
        c.path([f(t, -0.5), f(t, n - 0.5)], color="light", width=style.GRID)
    c.path([f(GAIA, -0.5), f(GAIA, n - 0.5)], color="muted", width=style.CTRL, dash="dashed")
    for i, (name, p, e) in enumerate(ROWS):
        y = n - 1 - i
        col = "accent" if i < 4 else "ink"
        f.errorbars([p], [y], xerr=[e], color=col)
        c.text(f(0.22, y), name, pos="left", gap=4)
    c.text(f(0.32, -0.5), "parallax (″)", pos="below", gap=14)
