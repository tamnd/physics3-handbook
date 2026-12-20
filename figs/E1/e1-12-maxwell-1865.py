"""E1, Chapter 12, fig:mxw-maxwell-1865. The table of Maxwell's paper of 1865 [maxwell1865] as a graph, in units of
1e8 m/s: light by Fizeau (1849) 3.14858, light from the aberration of starlight 3.08, light by Foucault (1862) 2.98,
and the ratio of the units by Weber and Kohlrausch (1856) 3.1074. The 1865 table states no uncertainty; the bar on
the ratio is the standard error 0.044 of the five runs of 1856 (fig:mxw-wk-runs). The dashed line is today's exact
c = 2.99792458e8 m/s."""

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

C = 2.99792458
ROWS = ((r"\text{Fizeau, 1849}", 3.14858, None),
        (r"\text{aberration}", 3.08, None),
        (r"\text{Foucault, 1862}", 2.98, None),
        (r"\text{Weber, Kohlrausch, 1856}", 3.1074, 0.044))

ALT = ("A graph of four speeds in units of 10 to the 8 metres per second, one row each. Three rows are "
       "measurements of light: Fizeau 1849 at 3.15, the aberration of starlight at 3.08, and Foucault 1862 at "
       "2.98. The fourth row, in the accent colour, is the ratio of the units of Weber and Kohlrausch 1856 at "
       "3.11, with an error bar of 0.04 each way. A dashed vertical line marks today's exact value 3.00. The "
       "four values spread over about 6 percent, and the electric value sits among the values for light.")


@figure("e1-12-maxwell-1865", size=(WIDE, 1.9), alt=ALT)
def maxwell_1865(c):
    f = ph.Frame(c, (2.9, 3.2), (0.4, 4.6), box=(0, 0, 4.4, 2.0))
    f.axes("v", "", xunit=r"10^{8}\,\mathrm{m/s}", xticks=[2.9, 3.0, 3.1, 3.2], yticks=[4, 3, 2, 1],
           yticklabels=[r[0] for r in ROWS], grid=False)
    c.path([f(C, 0.4), f(C, 4.6)], color="muted", width=style.VECTOR, dash="dashed")
    c.label(f(C, 4.6), "c", pos="above", color="mutedtext")
    for k, (_, v, u) in enumerate(ROWS):
        y = 4 - k
        if u is None:
            f.point(v, y, color="ink", r=2.2)
        else:
            f.errorbars([v], [y], xerr=[u], color="accent")
