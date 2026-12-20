"""M2, Chapter 7, fig:trw-energy-harmonic. The energy per length along a harmonic wave at one time.

(a) The string y = A cos(omega t - kx) at t = 0 over two wavelengths. (b) The kinetic energy per length u_K and the
potential energy per length u_U, both mu omega^2 A^2 sin^2(kx) (eq:trw-energy-equal), in units of mu omega^2 A^2.
The two curves are the same, so they are drawn as one curve with two labels. Both are largest where the string
crosses its line of rest, and zero at the crests, where the piece is at rest and not tilted. The dashed line is the
mean, 1/2.
"""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("Two graphs, one above the other, over two wavelengths. Top: a cosine wave of the string. Bottom: the energy "
       "per length, one curve of the shape sine squared, zero at the crests and the troughs of the string and "
       "largest where the string crosses zero. Labels say that the kinetic and the potential energy per length both "
       "follow this curve. A dashed line marks its mean, one half.")


@figure("m2-07-energy-harmonic", size=(FULL, 2.8), alt=ALT)
def energy(c):
    xs = np.linspace(0, 2, 400)
    f = ph.Frame(c, (0, 2), (-1, 1), box=(0, 1.45, 4.4, 2.45))
    f.axes("x/\\lambda", "y/A", xticks=[0, 0.5, 1, 1.5, 2], yticks=[-1, 0, 1], xat=0, grid=False)
    f.curve((xs, np.cos(2 * np.pi * xs)), color="ink", width=1.4)
    g = ph.Frame(c, (0, 2), (0, 1), box=(0, 0, 4.4, 1.0))
    g.axes("x/\\lambda", "u/(\\mu\\omega^2A^2)", xticks=[0, 0.5, 1, 1.5, 2], yticks=[0, 0.5, 1], grid=False)
    g.curve((xs, np.sin(2 * np.pi * xs) ** 2), color="series1", width=1.4)
    c.segment(g(0, 0.5), g(2, 0.5), color="muted", width=style.CTRL, dash="dashed")
    c.label(g(0.25, 1.0), "u_K = u_U", pos="above", color="series1")
    c.text(g(2.02, 0.5), "mean", pos="right", color="mutedtext")
