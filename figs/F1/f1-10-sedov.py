"""F1, Chapter 10, fig:ssm-sedov. The flow behind the front of a blast wave in a gas with gamma = 1.4, from the
solution of Sedov in the form of Kamm and Timmes (2007) (_f1_10.SEDOV): the density, the speed and the pressure, each
over its value right behind the front, against xi = r/R.
"""

from phb.figlib import WIDE, figure

from _f1_01 import Frame
from _f1_10 import SEDOV

XI = [r[0] for r in SEDOV]
CURVES = [(1, "series1", "solid", r"\rho/\rho_2", 0.93, "left"),
          (2, "series2", "dashed", r"u/u_2", 0.45, "above left"),
          (3, "accent", "solid", r"p/p_2", 0.25, "above")]


def at(k, xi):
    """The value of column k at xi, by linear interpolation."""
    for a, b in zip(SEDOV, SEDOV[1:]):
        if a[0] <= xi <= b[0]:
            w = (xi - a[0]) / (b[0] - a[0])
            return a[k] + w * (b[k] - a[k])
    return SEDOV[-1][k]


ALT = ("A graph of three curves against xi = r over R, from 0 to 1 across, with values from 0 to 1 up. The density "
       "over its value behind the front, marked rho over rho 2, is near zero over most of the radius and rises "
       "steeply to 1 in the last tenth. The speed over its value behind the front, marked u over u 2, dashed, rises "
       "nearly in a straight line from 0 at the centre to 1 at the front. The pressure over its value behind the "
       "front, marked p over p 2, in the accent, is flat near 0.37 over the inner half and rises to 1 at the front.")


@figure("f1-10-sedov", size=(WIDE, 2.7), alt=ALT)
def sedov_fig(c):
    f = Frame(c, (0, 1), (0, 1.05), (0, 0, 3.6, 2.2))
    f.axes(xlabel=r"$\xi = r/R$", ylabel="", xticks=[0, 0.25, 0.5, 0.75, 1.0], yticks=[0, 0.25, 0.5, 0.75, 1.0],
           xticklabels=["0", "0.25", "0.5", "0.75", "1"], yticklabels=["0", "0.25", "0.5", "0.75", "1"])
    step = max(1, len(SEDOV) // 600)
    rows = SEDOV[::step] + [SEDOV[-1]]
    for k, col, dash, lab, xl, pos in CURVES:
        c.path(f.pts([r[0] for r in rows], [r[k] for r in rows]), color=col, width=1.2, dash=dash)
        c.label(f(xl, at(k, xl)), lab, pos=pos, gap=4, color=col)
