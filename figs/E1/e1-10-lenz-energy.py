"""E1, Chapter 10, fig:far-lenz-energy. Why the sign in Faraday's law is minus.

A rod of mass m coasts on rails joined by a resistor R in a uniform field B, with the speed v0 at t = 0. The force on
it is F = -B^2 l^2 v / R with the real sign (Lenz's rule), so m dv/dt = -v m / tau with tau = m R / (B^2 l^2), and
v = v0 exp(-t/tau). With the other sign the force would be +B^2 l^2 v / R and v = v0 exp(t/tau), which grows with no
source of energy. Both are drawn in units of v0 and tau, up to t = 2 tau (exp(2) = 7.39).
"""

import math

from phb.figlib import WIDE, figure, style
from phb.figlib import physics as ph

T1 = 2.0
assert abs(math.exp(T1) - 7.39) < 0.005          # the top of the graph

ALT = ("A graph of the speed of the rod, in units of its first speed, against the time in units of tau, from 0 to 2. "
       "A solid curve for Lenz's rule falls from 1 toward zero, to 0.14 at 2 tau. A dashed curve for the other sign "
       "rises from 1 faster and faster, to 7.4 at 2 tau.")


@figure("e1-10-lenz-energy", size=(WIDE, 2.6), aspect="auto", alt=ALT)
def lenz_energy(c):
    f = ph.Frame(c, (0, T1), (0, 7.6), box=(0, 0, 4.0, 2.6))
    f.axes(r"t/\tau", r"v/v_0", xticks=[0, 0.5, 1, 1.5, 2], yticks=range(8))
    lenz = f.curve(lambda t: math.exp(-t), 0, T1, color="accent")
    other = f.curve(lambda t: math.exp(t), 0, T1, color="ink", dash="dashed", width=style.VECTOR)
    assert abs(math.exp(-T1) - 0.135) < 0.001
    c.text(f(1.0, math.exp(-1.0)) + (0, 0.12), "Lenz's rule", pos="above right", gap=2, color="accent")
    c.text(f(1.35, math.exp(1.35)), "the other sign", pos="left", gap=6)
    f.point(0, 1, color="ink")
    assert len(lenz) == len(other)
