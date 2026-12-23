"""F4, Chapter 5, fig:lpl-impedance. The circuit of the opening in time and in s.

(a) In time: a source x(t) drives R, L and C in series. (b) In s: the same loop with the impedances R, sL and 1/(sC)
and the transform X(s) of the source; the capacitor takes the share V_C(s). (c) A capacitor charged to v_0 at t = 0
is the impedance 1/(sC) in series with a source v_0/s. Circuit drawings only; no numbers to check.
"""

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

W, H = 1.7, 1.4

ALT = ("(a) A circuit diagram: a source x of t, a resistor R, a coil L and a capacitor C in one loop. (b) The same "
       "loop with the labels X of s, R, s L and 1 over s C, and the capacitor voltage V C of s marked beside the "
       "capacitor. (c) Two terminals joined by a capacitor marked 1 over s C in series with a source marked v 0 "
       "over s.")


def loop(c, src, r, l, cap):
    ph.battery(c, (0, 0.4), (0, 1.0), label=src)
    ph.wire(c, [(0, 0.4), (0, 0)])
    ph.wire(c, [(0, 1.0), (0, H)])
    ph.resistor(c, (0, H), (W, H), label=r)
    ph.inductor(c, (W, H), (W, 0), label=l)
    ph.capacitor(c, (W, 0), (0, 0), label=cap)


@figure("f4-05-impedance", size=(FULL, 1.9), panels=3, ratios=(1.0, 1.0, 0.6), share=False, alt=ALT)
def impedance(a, b, c):
    a.view(-0.75, 2.35, -0.5, 1.85)
    loop(a, "x(t)", "R", "L", "C")
    a.caption = "in time"

    b.view(-0.75, 2.35, -0.5, 1.85)
    loop(b, "X(s)", "R", "sL", "\\tfrac{1}{sC}")
    b.label((W / 2, 0.22), "V_C(s)", pos="above", size="small")
    b.label((W / 2 - 0.3, 0.12), "+", pos="center", size="footnotesize", gap=0)
    b.label((W / 2 + 0.3, 0.12), "-", pos="center", size="footnotesize", gap=0)
    b.caption = "in $s$"

    c.view(-0.9, 0.9, -0.5, 1.85)
    c.point((0, H), hollow=True, r=1.8)
    c.point((0, 0), hollow=True, r=1.8)
    ph.capacitor(c, (0, H), (0, 0.75), label="\\tfrac{1}{sC}")
    ph.battery(c, (0, 0.05), (0, 0.65), label="\\tfrac{v_0}{s}", side=-1)
    ph.wire(c, [(0, 0.65), (0, 0.75)])
    c.caption = "a charged $C$"
