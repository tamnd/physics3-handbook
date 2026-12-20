"""M2, Chapter 7, fig:trw-dashpot-end. A string that ends in a dashpot.

The ring at the end slides on a smooth pole and is held back by a dashpot of constant b, which pushes on it with the
force -b u. The pulse has come in from the left and has met the end. Each row shows the string after the meeting: the
reflected pulse has R = (Z - b)/(Z + b) of the height (sims/M2/join: 0.6, 2.8e-16 and -0.6). With b = Z the
dashpot behaves like more string and nothing comes back. The dashed grey pulse is the incident pulse before it met
the end, for scale. The dashpot takes the fraction 1 - R^2 of the energy: 0.64, 1 and 0.64.
"""

import numpy as np

from _m2_07 import r_coef

from phb.figlib import FULL, figure, style

ALT = ("Three rows, each a string on the left that ends at a ring on a pole, with a dashpot under the ring. A dashed "
       "grey pulse shows the size of the pulse that came in. Top, with a weak dashpot: an upright pulse of 0.6 of "
       "the height goes back to the left. Middle, with b equal to Z: the string is flat and nothing comes back. "
       "Bottom, with a strong dashpot: a pulse upside down, 0.6 of the height, goes back.")

H, W, ROW = 0.4, 0.3, 1.05
BS = (0.25, 1.0, 4.0)
LABS = ("b = Z/4", "b = Z", "b = 4Z")


def dashpot(c, x, y_top, y_bot):
    """A dashpot under the point (x, y_top): a rod down to a piston in a cylinder open at the top."""
    c.segment((x, y_top), (x, y_bot + 0.16), color="ink", width=0.8)
    c.segment((x - 0.09, y_bot + 0.16), (x + 0.09, y_bot + 0.16), color="ink", width=1.6)
    c.path([(x - 0.14, y_bot + 0.3), (x - 0.14, y_bot), (x + 0.14, y_bot), (x + 0.14, y_bot + 0.3)], color="ink",
           width=0.8)
    c.segment((x - 0.25, y_bot), (x + 0.25, y_bot), color="ink", width=0.8)


@figure("m2-07-dashpot-end", size=(FULL, 3.0), alt=ALT)
def dashpot_end(c):
    xs = np.linspace(-3.2, 0, 400)
    for i, (bz, lab) in enumerate(zip(BS, LABS)):
        y0 = -i * ROW
        r = r_coef(1.0, bz)
        g = np.exp(-((xs + 0.9) / W) ** 2)
        c.path([(x, y0 + H * v) for x, v in zip(xs, g) if v > 0.01], color="muted", width=style.CTRL,
               dash="dashed")
        c.path(list(zip(xs, y0 + r * H * np.exp(-((xs + 2.2) / W) ** 2))), color="ink", width=1.4)
        c.segment((0.06, y0 - 0.45), (0.06, y0 + 0.5), color="ink", width=1.6)
        c.circle((0.06, y0), 0.06, color="ink", width=0.8)
        dashpot(c, 0.3, y0, y0 - 0.42)
        c.segment((0.12, y0), (0.3, y0), color="ink", width=0.8)
        c.label((0.55, y0 - 0.15), lab, pos="right")
        c.arrow((-2.2 + 0.1, y0 + 0.5), (-2.2 - 0.4, y0 + 0.5))
        c.label((-3.25, y0), "\\mathcal{R} = %s" % ("0.6" if r > 0.1 else ("0" if abs(r) < 0.1 else "-0.6")),
                pos="left")
