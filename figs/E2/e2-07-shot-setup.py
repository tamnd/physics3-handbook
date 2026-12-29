"""E2, Chapter 7, fig:nse-shot-setup. The circuit of lab:nse-shot-e. On the left, a red LED (TLDR5800) lit from four AA
cells, 6 V, through 220 ohm and a pot of 100 kohm: from (6 - 1.5)/100.2 kohm = 45 uA, where the LED drops about
1.5 V, to (6 - 1.9)/220 ohm = 19 mA. A tube of 3 cm brings about 80 uA to the photodiode at full light. A tube of black tape (dashed) holds the LED and the photodiode (BPW34) face to face. The anode of the
photodiode goes to -4.5 V of the split supply, its cathode to the load R_L = 10 kohm and to the input of the amplifier
of fig:nse-lab-setup (gain 1111), whose output goes to the card. The photocurrent I flows up through R_L, so the input
sits at -I R_L, at most -0.5 V, inside the input range of the OPA2134 (-2.0 V to +1.0 V on +-4.5 V). The meter reads
that DC voltage before and after each record; it is off during the record.
"""

from _e2_01 import diode, ground, terminal
from _e2_07 import amplifier
from _e2_07lab import RL_READ

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

I_MIN, I_MAX = (6 - 1.5) / 100.22e3, (6 - 1.9) / 220
assert abs(I_MIN - 45e-6) < 0.5e-6 and abs(I_MAX - 18.6e-3) < 0.1e-3 and I_MAX < 50e-3
assert 50e-6 * RL_READ < 0.5 + 0.01 and -2.0 < -50e-6 * RL_READ

ALT = ("A circuit. On the left, a battery of 6 volts drives a resistor of 220 ohms, a variable resistor of 100 kilohms "
       "and a red LED in a loop. Two arrows of light go from the LED to a photodiode beside it; a dashed box around "
       "the two is marked black tube. The anode of the photodiode goes down to a terminal marked minus 4.5 volts. "
       "Its cathode goes up to a wire that runs right to a load resistor R L to the ground, a voltmeter to the "
       "ground beside it, and on to the input of an amplifier marked gain 1111, whose output goes to a terminal "
       "marked card.")
SS = "scriptsize"


@figure("e2-07-shot-setup", size=(FULL, 2.1), alt=ALT)
def shot_setup(c):
    # the LED and its supply
    yt, yb = 1.5, 0.3
    ph.battery(c, (0.0, yb + 0.1), (0.0, 1.1), r"6\ \mathrm{V}", size=0.14, plate=0.24, side=1)
    ph.wire(c, [(0.0, 1.1), (0.0, yt), (0.15, yt)])
    ph.resistor(c, (0.15, yt), (0.7, yt), r"220\ \Omega", size=0.35, side=1)
    ph.wire(c, [(0.7, yt), (0.85, yt)])
    ph.resistor(c, (0.85, yt), (1.4, yt), r"100\ \mathrm{k}\Omega", size=0.35, side=1)
    c.path([(0.97, yt - 0.15), (1.28, yt + 0.15)], color="ink", width=style.CTRL, arrow="->")
    xl = 1.8
    ph.wire(c, [(1.4, yt), (xl, yt), (xl, 1.2)])
    diode(c, (xl, 1.2), (xl, 0.7))
    c.text((xl - 0.18, 0.95), "LED", pos="left", size=SS)
    ph.wire(c, [(xl, 0.7), (xl, yb), (0.0, yb), (0.0, yb + 0.1)])
    for y in (1.05, 0.85):
        c.path([(xl + 0.2, y), (2.4, y - 0.1)], color="ink", width=style.CTRL, arrow="->")
    # the photodiode in the tube
    xp = 2.6
    diode(c, (xp, 0.65), (xp, 1.15))
    c.text((xp + 0.18, 0.9), "BPW34", pos="right", size=SS)
    c.path([(1.1, 0.55), (3.55, 0.55), (3.55, 1.3), (1.1, 1.3)], color="muted", width=style.CTRL, dash="dashed",
           closed=True)
    c.text((2.2, 1.3), "black tube", pos="above", size=SS, color="muted")
    ph.wire(c, [(xp, 0.65), (xp, 0.15)])
    terminal(c, (xp, 0.15), r"-4.5\ \mathrm{V}", pos="below")
    # the load, the meter and the amplifier
    xr, xm, xa = 3.9, 4.6, 4.95
    ph.wire(c, [(xp, 1.15), (xp, yt), (xa, yt)])
    ph.resistor(c, (xr, yt), (xr, 0.5), r"R_\mathrm{L}", size=0.4, side=1)
    ph.meter(c, (xm, yt), (xm, 0.5), "V", r=0.18)
    ph.wire(c, [(xr, 0.5), (xm, 0.5)])
    for p in ((xr, yt), (xm, yt), (xr, 0.5), (xm, 0.5)):
        ph.junction(c, p)
    ground(c, ((xr + xm) / 2, 0.5))
    _, out = amplifier(c, (xa, yt), s=0.6)
    ph.wire(c, [out, (out[0] + 0.25, yt)])
    terminal(c, (out[0] + 0.25, yt))
    c.text((out[0] + 0.25, yt), "card", pos="below", size=SS)
    c.text((xa, yt - 0.35), "gain 1111", pos="below right", size=SS)
