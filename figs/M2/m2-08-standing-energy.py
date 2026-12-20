"""M2, Chapter 8, fig:stw-standing-energy. The standing wave y = 2A sin(k x) sin(w t) over one wavelength, at
w t = 0 (passing the line of rest), pi/4 and pi/2 (at rest). Below each: u_K = 2 mu w^2 A^2 sin^2 kx cos^2 wt
(accent) and u_U = 2 mu w^2 A^2 cos^2 kx sin^2 wt (grey), in units of 2 mu w^2 A^2. Nodes at x = 0, 1/2, 1,
antinodes at 1/4, 3/4. The string at w t = 0 is flat, so its curve is drawn with the velocity arrows."""

import numpy as np

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

from _m2_08 import antinode, node, rest

K = 2 * np.pi
WT = [0.0, np.pi / 4, np.pi / 2]
CAP = ["passing the line of rest", "an eighth of a period later", "a quarter of a period later"]

ALT = ("Three panels side by side, each with a string over one wavelength above a plot of the energy per length. "
       "Left: the string is straight and moving; the kinetic energy has two humps at the antinodes and the potential "
       "energy is zero. Middle: the string is half bent; both energies are present, with the kinetic energy at the "
       "antinodes and the potential energy at the nodes. Right: the string is at rest in its most bent shape; the "
       "kinetic energy is zero and the potential energy has humps at the nodes.")


@figure("m2-08-standing-energy", size=(FULL, 2.4), panels=3, alt=ALT)
def standing_energy(*cs):
    xs = np.linspace(0, 1, 301)
    for c, wt, cap in zip(cs, WT, CAP):
        fs = ph.Frame(c, (0, 1), (-1.1, 1.1), box=(0, 2.1, 3, 3.1))
        rest(c, fs)
        fs.curve((xs, np.sin(K * xs) * np.sin(wt)), color="ink", width=style.CURVE)
        if np.cos(wt) > 1e-9:
            for xv in (0.125, 0.25, 0.375, 0.625, 0.75, 0.875):
                v = np.sin(K * xv) * np.cos(wt) * 0.8
                c.arrow(fs(xv, np.sin(K * xv) * np.sin(wt)), fs(xv, np.sin(K * xv) * np.sin(wt) + v),
                        color="accent", width=style.CTRL)
        for xn in (0, 0.5, 1):
            node(c, fs(xn, 0))
        for xa in (0.25, 0.75):
            antinode(c, fs(xa, np.sin(K * xa) * np.sin(wt)))
        fe = ph.Frame(c, (0, 1), (0, 1.15), box=(0, 0, 3, 1.7))
        fe.axes("x", "", xticks=[0, 0.5, 1], xticklabels=["0", "\\lambda/2", "\\lambda"], yticks=[], grid=False)
        uk = np.sin(K * xs) ** 2 * np.cos(wt) ** 2
        uu = np.cos(K * xs) ** 2 * np.sin(wt) ** 2
        # the energy in a quarter wavelength is the same at all three times
        q = xs <= 0.25
        assert abs(np.trapezoid((uk + uu)[q], xs[q]) - 0.125) < 1e-4
        fe.curve((xs, uk), color="accent", width=style.CURVE)
        fe.curve((xs, uu), color="muted", width=style.CURVE, dash="dashed")
        c.caption = cap
    fe = ph.Frame(cs[0], (0, 1), (0, 1.15), box=(0, 0, 3, 1.7))
    cs[0].label(fe(0.25, 1.0), "u_K", pos="above", color="accent")
    fe = ph.Frame(cs[2], (0, 1), (0, 1.15), box=(0, 0, 3, 1.7))
    cs[2].label(fe(0.5, 1.0), "u_U", pos="above", color="mutedtext")
