"""E1, Chapter 10, fig:far-pipe-rings. The eddy currents in the wall of a pipe round a falling magnet.

Left: the pipe cut open, in units of the radius a of the middle of the wall (the wall is drawn thicker than the lab
pipe, w = a/8, and the magnet smaller, as the point magnet of the text). The magnet, north pole down, falls at v. The
ring of the wall at z = -a/2 below it carries a current counterclockwise seen from above (the flux down through it
grows), the ring at z = +a/2 above it clockwise. Right: the current density in the wall against z, on the same
vertical scale. For a point dipole moving along the axis, E_phi is proportional to v dB_z/dz integrated over the
disc, which gives J(z) = sigma E_phi proportional to -z / (a^2 + z^2)^(5/2), positive counterclockwise seen from
above (z up, the magnet at z = 0, moving down); its extrema are at z = -+a/2. Plotted for -2.5a < z < 2.5a, where
it has fallen to 6 % of its peak.
"""

import numpy as np
from _e1_10 import magnet, ring

from phb.figlib import WIDE, figure, style, tint
from phb.figlib import physics as ph

A = 1.0                        # the radius of the middle of the wall
W = 0.2                        # the wall, drawn thick
ZM = 2.5                       # the pipe and the graph go from -ZM to ZM
XF = (2.2, 4.2)                # the place of the graph


def current_density(z):
    return -z / (A * A + z * z) ** 2.5


Z = np.linspace(-ZM, ZM, 2001)
J = current_density(Z)
J = J / np.abs(J).max()
assert abs(Z[np.argmax(J)] + A / 2) < 0.003 and abs(Z[np.argmin(J)] - A / 2) < 0.003     # extrema at -+a/2
assert J[np.argmin(np.abs(Z + A / 2))] > 0        # below the magnet: counterclockwise, as the ring of sense +1
assert abs(J[-1]) < 0.07

ALT = ("Left, a pipe cut open with a small magnet, north pole down, falling with velocity v at the centre. The radius "
       "a goes from the axis to the middle of the wall, of thickness w. A ring of current half a radius below the "
       "magnet goes counterclockwise seen from above, and one half a radius above it goes clockwise. Right, a graph "
       "of the current density J against the height z: positive below the magnet and negative above it, with its "
       "peaks at minus a over 2 and a over 2.")


@figure("e1-10-pipe-rings", size=(WIDE, 3.4), alt=ALT)
def pipe_rings(c):
    ri, ro = A - W / 2, A + W / 2
    c.region([(-ri, -ZM), (ri, -ZM), (ri, ZM), (-ri, ZM)], color="muted", k=0.88)
    for s in (-1, 1):
        x0, x1 = sorted((s * ri, s * ro))
        c.polygon([(x0, -ZM), (x1, -ZM), (x1, ZM), (x0, ZM)], fill=tint("muted", 0.45), color="ink",
                  width=style.CTRL)
    c.segment((0, -ZM), (0, ZM), color="muted", width=style.CONSTR, dash="dashed")
    magnet(c, (0, 0), length=0.44, width=0.34, angle=-90, letters=False)
    c.label((0.17, 0.0), r"\mu", pos="right", gap=4)
    c.arrow((-ro - 0.3, 0.35), (-ro - 0.3, -0.35), color="ink", label=r"\mathbf{v}", pos="left")
    ring(c, (0, -A / 2), A, axis="y", tilt=0.18, sense=1, label="I", pos="below")
    ring(c, (0, A / 2), A, axis="y", tilt=0.18, sense=-1, label="I", pos="above", at=0.5 * 3.14159 + 0.0)
    ph.dimension(c, (0, -1.7), (A, -1.7), "a", offset=0)
    ph.dimension(c, (ri, 1.7), (ro, 1.7), "w", offset=0)

    f = ph.Frame(c, (-1.1, 1.1), (-ZM, ZM), box=(XF[0], -ZM, XF[1], ZM))
    f.axes("J", "z", xticks=(), yticks=[-A / 2, A / 2], yticklabels=["-a/2", "a/2"], xat=0, yat=0, grid=False)
    f.curve((J, Z), color="ink")
    for z in (-A / 2, A / 2):
        j = current_density(z) / np.abs(current_density(Z)).max()
        c.helper(f(0, z), f(j, z))
