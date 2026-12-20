"""E1, Chapter 11, fig:lac-lc-cycle. One cycle of an LC circuit at t = 0, T/4, T/2 and 3T/4, beside a mass on a
spring. q is the charge on the top plate, and I = dq/dt; the arrow shows the way the current goes. The mass moves as
the charge: x = x0 cos(w0 t) and q = q0 cos(w0 t). The bars are the energy of the capacitor, q^2/(2C), and of the
coil, L I^2 / 2; their sum stays the same (the dashed line)."""

import math

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

PHASES = [0, 0.25, 0.5, 0.75]
CAPS = [r"$t = 0$", r"$t = T/4$", r"$t = T/2$", r"$t = 3T/4$"]
for p in PHASES:
    q, i = math.cos(2 * math.pi * p), -math.sin(2 * math.pi * p)
    assert abs(q * q + i * i - 1) < 1e-12           # the energy stays the same

ALT = ("Four panels for one cycle of an LC circuit. Each shows a capacitor joined to a coil, a mass on a spring below "
       "it, and two energy bars. At t equal to 0 the top plate is positive, there is no current, the spring is "
       "stretched with the mass at rest, and all the energy is in the capacitor. At a quarter period the capacitor is "
       "empty, the current is largest and flows to the right in the top wire, the mass passes the middle moving left, "
       "and all the energy is in the coil. At half a period the top plate is negative and the mass is at rest on the "
       "left. At three quarters the current flows the other way and the mass moves right.")


def panel(c, p):
    q = math.cos(2 * math.pi * p)
    i = -math.sin(2 * math.pi * p)
    c.view(-0.6, 1.75, -0.45, 3.4)                   # the same frame in every panel
    # the circuit
    ph.capacitor(c, (0, 2.0), (0, 3.0), None)
    ph.inductor(c, (1.3, 3.0), (1.3, 2.0), None, size=0.6, loops=4)
    ph.wire(c, [(0, 3.0), (1.3, 3.0)])
    ph.wire(c, [(0, 2.0), (1.3, 2.0)])
    if abs(q) > 0.5:
        top, bot = ("+", "-") if q > 0 else ("-", "+")
        c.label((-0.3, 2.65), top, pos="center", color="accent")
        c.label((-0.3, 2.35), bot, pos="center", color="ink")
    if abs(i) > 0.5:
        if i < 0:
            ph.current(c, (0.3, 3.0), (1.0, 3.0), "I", t=0.5)
        else:
            ph.current(c, (1.0, 3.0), (0.3, 3.0), "I", t=0.5, side=-1)
    # the mass on a spring: x = x0 cos(w0 t)
    ph.wall(c, -0.2, 0.95, 1.55, side="left")
    xb = 0.85 + 0.3 * q
    ph.spring(c, (-0.2, 1.25), (xb - 0.2, 1.25), coils=5, width=0.16, lead=0.08)
    ph.block(c, (xb, 1.25), w=0.4, h=0.3)
    c.segment((-0.2, 0.95), (1.6, 0.95), color="ink", width=style.CTRL)
    if abs(i) > 0.5:
        d = 0.3 if i > 0 else -0.3
        c.arrow((xb, 1.55), (xb + d, 1.55), color="ink", label="v", pos="above")
    # the energy bars
    ph.energy_bars(c, (0.25, 0), [0.7 * q * q, 0.7 * i * i], labels=["U_E", "U_B"], w=0.3, gap=0.25,
                   total=0.7)


@figure("e1-11-lc-cycle", size=(FULL, 3.2), panels=4, alt=ALT)
def lc_cycle(cs):
    for c, p, cap in zip(cs, PHASES, CAPS, strict=True):
        panel(c, p)
        c.caption = cap
