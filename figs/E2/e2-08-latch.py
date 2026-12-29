"""E2, Chapter 8, fig:dig-latch. (a) The SR latch of two NAND gates. (b) A latch that removes the bounce of a
changeover switch: the common contact at the ground, a pull-up of 10 kohm to 5 V on each throw. (c) The switch is
thrown from R to S at t = 0; the contact at S first touches at 0.35 ms and bounces until 1.2 ms (drawn, not
measured). The output Q, from a step-by-step run of the two NAND gates, rises once, at the first touch.
"""

import math

from _e2_01 import ground, terminal
from _e2_08 import PART, block, gate, level_at, time_axis, wave

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

T0, T1 = -0.3, 2.0
RB = [(-1e9, 0), (0.0, 1)]
LOWS = ((0.35, 0.43), (0.52, 0.66), (0.74, 0.95), (1.03, 1.12), (1.2, 1e9))
SB = [(-1e9, 1)]
for lo, hi in LOWS:
    SB += [(lo, 0), (hi, 1)]


def nand(x, y):
    return 1 - (x & y)


def run():
    """Q of the latch at steps of 1 us, each gate settling in one step: Q = NAND(S, Qb), Qb = NAND(R, Q)."""
    q, qb, out, prev = 0, 1, [(-1e9, 0)], 0
    for k in range(int((T1 - T0) * 1000) + 1):
        t = T0 + k / 1000
        s, r = level_at(SB, t), level_at(RB, t)
        q, qb = nand(s, qb), nand(r, q)
        if q != prev:
            out.append((t, q))
            prev = q
    return out


Q = run()
assert len(Q) == 2 and abs(Q[1][0] - 0.35) < 2e-3

ALT = ("Three drawings. The first is an SR latch: two NAND gates, the upper with the input S bar and the output Q, the "
       "lower with the input R bar and the output Q bar; each output crosses over to the other input of the other "
       "gate. The second is a changeover switch whose common contact goes to the ground; its blade touches the upper "
       "contact, which leads to the S bar input of a box marked latch, and a curved arrow shows it moving there from "
       "the lower contact, which leads to the R bar input. A resistor of 10 kilohms ties each contact to 5 volts. "
       "The third shows three waveforms against time from -0.3 to 2 milliseconds. R bar steps from low to high at 0. "
       "S bar is high, then drops low at 0.35 milliseconds and bounces up and down several times until it stays low "
       "after about 1.2 milliseconds. Q steps up once, at 0.35 milliseconds, and stays high.")


@figure("e2-08-latch", size=(FULL, 2.4), panels=3, ratios=(1.0, 1.15, 1.25), share=False, alt=ALT)
def latch(a, b, d):
    s = 0.5
    g1 = gate(a, "NAND", (0.6, 1.3), s=s)
    g2 = gate(a, "NAND", (0.6, 0.4), s=s)
    xq = 1.4
    ph.wire(a, [g1["Y"], (1.6, 1.3)])
    ph.wire(a, [g2["Y"], (1.6, 0.4)])
    ph.junction(a, (xq, 1.3))
    ph.junction(a, (xq, 0.4))
    ph.wire(a, [(xq, 1.3), (xq, 1.0), (0.3, 0.72), (0.3, g2["A"][1]), g2["A"]])
    ph.wire(a, [(xq, 0.4), (xq, 0.7), (0.3, 0.98), (0.3, g1["B"][1]), g1["B"]])
    ph.wire(a, [(0.0, g1["A"][1]), g1["A"]])
    ph.wire(a, [(0.0, g2["B"][1]), g2["B"]])
    a.label((0.0, g1["A"][1]), r"\overline{S}", pos="left", size="footnotesize")
    a.label((0.0, g2["B"][1]), r"\overline{R}", pos="left", size="footnotesize")
    a.label((1.6, 1.3), "Q", pos="right", size="footnotesize")
    a.label((1.6, 0.4), r"\overline{Q}", pos="right", size="footnotesize")
    a.caption = "the SR latch"
    # the switch and its pull-ups
    piv = (0.3, 0.8)
    cs, cr = (0.8, 1.05), (0.8, 0.55)
    b.circle(piv, 0.03, color="ink", width=PART, fill="ink")
    terminal(b, cs)
    terminal(b, cr)
    b.path([piv, (cs[0] - 0.03, cs[1] - 0.01)], color="ink", width=1.2)
    pts = [(piv[0] + 0.4 * math.cos(math.radians(a_)), piv[1] + 0.4 * math.sin(math.radians(a_)))
           for a_ in range(-22, 19, 4)]
    b.path(pts, color="accent", width=0.6, arrow="->")
    ph.wire(b, [piv, (piv[0], 0.15)])
    ground(b, (piv[0], 0.15))
    xb = 1.65
    ph.wire(b, [cs, (xb, cs[1])])
    ph.wire(b, [cr, (xb, cr[1])])
    xs, xr = 1.15, 1.35
    ph.junction(b, (xs, cs[1]))
    ph.junction(b, (xr, cr[1]))
    ph.resistor(b, (xs, cs[1]), (xs, 1.65), r"10\ \mathrm{k\Omega}", size=0.38, side=1)
    terminal(b, (xs, 1.72), r"5\ \mathrm{V}", pos="above")
    ph.wire(b, [(xs, 1.65), (xs, 1.72)])
    ph.resistor(b, (xr, cr[1]), (xr, -0.05), r"10\ \mathrm{k\Omega}", size=0.38, side=-1)
    terminal(b, (xr, -0.12), r"5\ \mathrm{V}", pos="below")
    ph.wire(b, [(xr, -0.05), (xr, -0.12)])
    block(b, xb, 0.35, xb + 0.55, 1.25)
    b.label((xb + 0.03, cs[1]), r"\overline{S}", pos="right", size="footnotesize")
    b.label((xb + 0.03, cr[1]), r"\overline{R}", pos="right", size="footnotesize")
    b.label((xb + 0.52, cs[1]), "Q", pos="left", size="footnotesize")
    ph.wire(b, [(xb + 0.55, cs[1]), (xb + 0.75, cs[1])])
    b.text((xb + 0.275, 1.27), "latch", pos="above", size="footnotesize")
    b.caption = "a switch"

    def tx(t):
        return 0.35 + 1.0 * (t - T0)

    h = 0.25
    wave(d, RB, tx, 1.45, h, T0, T1, name=r"\overline{R}")
    wave(d, SB, tx, 0.95, h, T0, T1, name=r"\overline{S}")
    wave(d, Q, tx, 0.45, h, T0, T1, color="accent", name="Q")
    d.path([(tx(0), 0.3), (tx(0), 1.8)], color="muted", width=0.5, dash="dotted")
    d.text((tx(0.78), 1.3), "bounce", pos="above", size="footnotesize", color="muted")
    time_axis(d, tx, 0.2, T0, T1, [0, 1, 2], r"t\ (\mathrm{ms})")
    d.caption = "the signals"
