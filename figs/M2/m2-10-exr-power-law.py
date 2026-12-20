"""M2, Chapter 10, fig:dsp-exr-power-law, for exr:dsp-power-law. The family omega = omega_1 (k/k_1)^n for
n = 1/2, 1, 3/2 and 2. All four curves pass through the point (k_1, omega_1), so they have the same phase velocity
there, omega_1/k_1; their slopes there, the group velocities, are n omega_1/k_1."""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

NS = ((0.5, "1/2", "ink", "dotted"), (1.0, "1", "ink", "dashed"), (1.5, "3/2", "accent", "solid"),
      (2.0, "2", "ink", "dash dot"))
assert [round(2 ** n, 2) for n, *_ in NS] == [1.41, 2.0, 2.83, 4.0]

ALT = ("A graph of the angular frequency against the wave number for four power laws, with the powers one half, "
       "one, three halves and two. All four curves pass through one marked point, k one and omega one. To the "
       "left of the point the curve with the power one half is the highest; to the right of it, the curve with the "
       "power two is the highest.")


@figure("m2-10-exr-power-law", size=(0.62 * FULL, 2.5), alt=ALT)
def power_law(c):
    f = ph.Frame(c, (0, 2), (0, 4.2), box=(0, 0, 5.0, 3.7))
    f.axes("k", "\\omega", xticks=[1], xticklabels=["k_1"], yticks=[1], yticklabels=["\\omega_1"], grid=False,
           over=0.3)
    c.path([f(1, 0), f(1, 1)], color="mutedtext", width=style.CONSTR, dash="dotted")
    c.path([f(0, 1), f(1, 1)], color="mutedtext", width=style.CONSTR, dash="dotted")
    for n, name, col, dash in NS:
        f.curve(lambda k, n=n: k ** n, 0, 2, color=col, width=style.CURVE if n == 1.5 else style.VECTOR, dash=dash)
        c.label(f(2, 2 ** n), f"n = {name}", pos="right", color=col, gap=3)
    f.point(1, 1, color="ink")
