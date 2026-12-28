"""Q1, Chapter 11, fig:dbw-phase-group. The phase velocity c^2/v (eq:dbw-phase-velocity) and the group velocity v
(eq:dbw-group-velocity) of a matter wave, both divided by c, against beta = v/c from 0 to 1. The phase curve is
drawn from beta = 0.2, where it equals 5. The dashed line is the speed of light. The program checks that the two
curves meet at beta = 1 and that the product of the two velocities is c^2.
"""

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

ALT = ("A graph of velocity divided by c, from 0 to 5, against the speed of the particle divided by c, from 0 to "
       "1. A falling curve labelled phase velocity comes down from 5 at 0.2 and reaches 1 at the right end. A "
       "straight rising line from the origin labelled group velocity reaches 1 at the right end. A horizontal dashed "
       "line at 1 is labelled c.")


def phase(b):
    return 1 / b


def group(b):
    return b


assert phase(1.0) == group(1.0) == 1.0
assert all(abs(phase(b) * group(b) - 1) < 1e-12 for b in (0.2, 0.5, 0.9))


@figure("q1-11-phase-group", size=(FULL, 2.3), alt=ALT)
def phase_group(c):
    g = ph.Frame(c, (0, 1), (0, 5), box=(0, 0, 4.2, 2.1))
    g.axes(r"v/c", r"v_\mathrm{p}/c,\ v_\mathrm{g}/c", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1), yticks=(0, 1, 2, 3, 4, 5),
           grid=False)
    g.curve(([0, 1], [1, 1]), color="muted", width=style.VECTOR, dash="dashed")
    c.label(g(0.02, 1), "c", pos="above right", size="footnotesize", gap=2)
    g.curve(phase, 0.2, 1, color="accent", width=style.CURVE)
    c.text(g(0.3, phase(0.3)), "phase velocity", pos="right", size="footnotesize", gap=4)
    g.curve(group, 0, 1, color="ink", width=style.CURVE)
    c.text(g(0.62, 0.62), "group velocity", pos="below right", size="footnotesize", gap=3)
