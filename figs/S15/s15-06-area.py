"""S15, Chapter 6, fig:imp-area (ex:imp-kick). The force of a kick on a football against time: a triangle that
rises in a straight line from zero to 2000 N at 4.0 ms and falls back to zero at 8.0 ms. The area under it, shaded,
is the impulse J = 8.0 N s. A dashed rectangle at the mean force, 1000 N, over the same 8.0 ms has the same area.
"""

from _s15_06a import KICK_FAVG, KICK_FMAX, KICK_J, KICK_T

from phb.figlib import figure, style
from phb.figlib import physics as ph

T = KICK_T * 1000                     # ms
assert T == 8.0 and KICK_FMAX == 2000 and KICK_FAVG == 1000 and f"{KICK_J:.1f}" == "8.0"

ALT = ("A graph of force F in newtons, from 0 to 2000, against time t in milliseconds, from 0 to 10. The force "
       "rises in a straight line from 0 at 0 ms to 2000 N at 4 ms and falls in a straight line back to 0 at 8 ms. "
       "The triangle under it is shaded and marked area = J. A dashed horizontal line at 1000 N from 0 to 8 ms, "
       "marked F avg, closes a rectangle with the same base.")


@figure("s15-06-area", size=(3.8, 1.9), alt=ALT)
def area(c):
    f = ph.Frame(c, (0, 10), (0, 2400), box=(0, 0, 3.2, 1.6))
    f.axes("t", "F", xunit="ms", yunit="N", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 1000, 2000], grid=False)
    tri = [f(0, 0), f(T / 2, KICK_FMAX), f(T, 0)]
    c.region(tri, color="accent", k=0.8)
    c.path(tri, color="accent", width=style.CURVE)
    c.path([f(0, KICK_FAVG), f(T, KICK_FAVG), f(T, 0)], color="muted", width=style.CTRL, dash="dashed")
    c.label(f(T / 2, 450), r"\text{area} = J", pos="center", gap=0)
    c.label(f(T, KICK_FAVG), r"F_\text{avg}", pos="right", gap=4)
