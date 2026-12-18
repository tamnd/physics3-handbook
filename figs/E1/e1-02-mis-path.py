"""E1, Chapter 2, fig:efl-mis-path. A field line is not the path of a charge. A small positive charge starts at rest
at the point S near the +q end of a dipole (charges +-1 at (0, +-0.5), k = 1, q/m = 1 for the moving charge). Its
path comes from Newton's law m a = qE by RK4 steps; the field line through S comes from dr/ds = E/|E|. At S the
two start in the same direction, since the acceleration is along E. Then the charge gathers speed, and where the line
bends toward -q, the charge goes on outward: its acceleration is along E, its velocity is not."""

import math

import numpy as np

from _e1_02 import charge, draw_lines, field, lines, trace

from phb.figlib import WIDE, figure

ALT = ("The field lines of a dipole in grey, with +q above -q. A point S lies near +q, to its right. A dark field "
       "line through S curves out to the right and back down to -q. The path of a small positive charge that starts "
       "at rest at S, drawn in colour with dots at equal steps of time, leaves along the line at first but then "
       "swings wide, outside the line, and goes off to the right.")

CH = [(1.0, (0.0, 0.5)), (-1.0, (0.0, -0.5))]
S = np.array([0.32, 0.72])
BOX = (-2.6, 2.6, -1.8, 1.8)


def motion(s, dt=0.002, tmax=6.0):
    """Positions of a charge with q/m = 1, from rest at s, by RK4 steps of dr/dt = v, dv/dt = E(r)."""
    def f(y):
        return np.concatenate([y[2:], field(CH, y[:2])])
    y = np.array([s[0], s[1], 0.0, 0.0])
    out, t = [y[:2].copy()], 0.0
    while t < tmax:
        k1 = f(y)
        k2 = f(y + 0.5 * dt * k1)
        k3 = f(y + 0.5 * dt * k2)
        k4 = f(y + dt * k3)
        y = y + dt * (k1 + 2 * k2 + 2 * k3 + k4) / 6
        t += dt
        out.append(y[:2].copy())
        if not (BOX[0] < y[0] < BOX[1] and BOX[2] < y[1] < BOX[3]):
            break
    return np.array(out)


@figure("e1-02-mis-path", size=(WIDE, 2.5), alt=ALT)
def mis_path(c):
    c.view(*BOX)
    draw_lines(c, lines(CH, per_unit=12, box=(-6, 6, -6, 6)), color="light", width=0.5, heads=(), clip=BOX)
    fwd, _ = trace(CH, S, 1.0, (-6, 6, -6, 6))
    back, _ = trace(CH, S, -1.0, (-6, 6, -6, 6))
    line = np.concatenate([back[::-1], fwd[1:]])
    draw_lines(c, [line], color="ink", width=0.9, heads=(0.62,), clip=BOX)
    path = motion(S)
    c.curve(path[::5])
    for i in range(0, len(path), 150):
        c.point(path[i], color="accent", r=1.5)
    charge(c, CH[0][1], 1, r=0.13, label="+q", pos="above left")
    charge(c, CH[1][1], -1, r=0.13, label="-q", pos="below left")
    c.point(S, color="accent", r=2.0, label="S", pos="above")
    c.text(path[-1], "path of the charge", pos="above left", gap=6, color="accent")
    c.text((1.25, -0.2), "field line", pos="right", gap=3)
