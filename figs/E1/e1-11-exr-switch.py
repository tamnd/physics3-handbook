"""E1, Chapter 11, fig:lac-exr-switch (exr:lac-switch). A battery of 9.0 V, a switch S and a resistor R_1 = 10 ohm in
series feed a coil L = 0.20 H (with no resistance) and a resistor R_2 = 30 ohm in parallel. Closing S: the coil
current grows from 0 to 9.0/10 = 0.90 A with tau = L / (R_1 || R_2) = 0.20 / 7.5 = 26.7 ms. Opening S: the coil
current 0.90 A goes round through R_2, 27 V across it, with tau = L / R_2 = 6.67 ms."""

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

E, R1, R2, L = 9.0, 10.0, 30.0, 0.20
assert round(E / (R1 + R2), 3) == 0.225 and round(E / R1, 2) == 0.90
assert round(L / (R1 * R2 / (R1 + R2)) * 1e3, 1) == 26.7 and round(E / R1 * R2) == 27

ALT = ("A circuit. A battery on the left, with a switch S and a resistor R 1 along the top wire. On the right, a "
       "coil L and a resistor R 2 stand side by side between the top wire and the bottom wire, in parallel.")


@figure("e1-11-exr-switch", size=(WIDE, 2.0), alt=ALT)
def exr_switch(c):
    ph.battery(c, (0, 0), (0, 1.8), r"\mathcal{E}", side=1)
    ph.switch(c, (0, 1.8), (1.0, 1.8), "S")
    ph.resistor(c, (1.0, 1.8), (2.4, 1.8), "R_1")
    ph.wire(c, [(2.4, 1.8), (3.8, 1.8)])
    ph.junction(c, (2.8, 1.8))
    ph.inductor(c, (2.8, 1.8), (2.8, 0), "L", size=0.9, loops=4, side=1)
    ph.resistor(c, (3.8, 1.8), (3.8, 0), "R_2", side=-1)
    ph.junction(c, (2.8, 0))
    ph.wire(c, [(3.8, 0), (0, 0)])
