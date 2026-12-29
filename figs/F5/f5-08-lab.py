"""F5, Chapter 8, fig:lin-lab. The resistor network of the lab and its SIMULATED readings.

(a) The circuit: a battery from the ground g to the node a, the resistors a-b 1.0, a-c 2.2, b-c 4.7, b-d 3.3,
c-d 1.5 and d-g 1.0 kOhm, and an ammeter in series with the resistor d-g. (b) The predicted minus the measured
voltage of the nodes b, c and d, in mV, for the SIMULATED readings of Example_labSimulate in lab_test.go: hollow
circles with the nominal resistances (-0.5, -3.2, -8.6 mV), dots with the measured ones (+0.0, +0.5, +0.9 mV). The
grey bars are the worst cases of Example_labDesign for resistances read to 0.1 percent (1.0, 1.5, 1.4 mV). The
worst cases for 5 percent resistors, 53 to 76 mV, lie off the scale. network and volts follow network and
nodeVoltages of lab_test.go.
"""

from _f5_08 import solve

from phb.figlib import FULL, figure, style, tint
from phb.figlib import physics as ph

NOMINAL = [1000, 2200, 4700, 3300, 1500, 1000]  # ohms: a-b, a-c, b-c, b-d, c-d, d-g
MEASURED = [992, 2165, 4810, 3227, 1483, 999]  # SIMULATED, from Example_labSimulate
VA, VM = 3.124, [2.558, 2.012, 1.082]  # SIMULATED volts at a, and at b, c, d


def volts(r, va):
    """The voltages of b, c and d from the three balances of current, as nodeVoltages with no meter."""
    g = [1 / x for x in r]
    a = [[g[0] + g[2] + g[3], -g[2], -g[3]],
         [-g[2], g[1] + g[2] + g[4], -g[4]],
         [-g[3], -g[4], g[3] + g[4] + g[5]]]
    return solve(a, [g[0] * va, g[1] * va, 0])


def worst(scale, va=3.1):
    """The largest change of each voltage over the 64 sign patterns of a change scale*R in each resistor."""
    v0 = volts(NOMINAL, va)
    w = [0.0] * 3
    for s in range(64):
        r = [n * (1 - scale if s >> i & 1 else 1 + scale) for i, n in enumerate(NOMINAL)]
        w = [max(w[k], abs(v - v0[k])) for k, v in enumerate(volts(r, va))]
    return w


NOM = [1000 * (p - m) for p, m in zip(volts(NOMINAL, VA), VM)]
GOT = [1000 * (p - m) for p, m in zip(volts(MEASURED, VA), VM)]
BAND = [1000 * w for w in worst(0.001)]
FIVE = [1000 * w for w in worst(0.05)]
assert [f"{d:+.1f}" for d in NOM] == ["-0.5", "-3.2", "-8.6"], NOM
assert [f"{d:+.1f}" for d in GOT] == ["+0.0", "+0.5", "+0.9"], GOT
assert [f"{d:.1f}" for d in BAND] == ["1.0", "1.5", "1.4"], BAND
assert [f"{d:.0f}" for d in FIVE] == ["53", "76", "71"], FIVE
assert all(abs(d) < w for d, w in zip(GOT, BAND))

ALT = ("Two panels. Left, a circuit. A battery stands on the left between the bottom wire, the node g, and the "
       "node a. From a, a resistor of 1.0 goes up to the node b and one of 2.2 goes down to the node c. A resistor "
       "of 4.7 joins b and c. From b a resistor of 3.3 and from c one of 1.5 go to the node d on the right. From d "
       "a resistor of 1.0 and an ammeter, a circle with the letter A, go down to the bottom wire. Right, the "
       "predicted minus the measured voltage in mV at the nodes b, c and d, on a scale from -10 to 3. Hollow "
       "circles, labelled nominal R, lie at -0.5, -3.2 and -8.6. Dots, labelled measured R, lie at 0.0, 0.5 and "
       "0.9, each inside a grey bar that reaches from about minus to plus 1.0, 1.5 and 1.4. A note says that the "
       "bands for 5 percent resistors, 53 to 76 mV, are off the scale.")


@figure("f5-08-lab", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def lab_fig(a, b):
    pa, pb, pc, pd = (0.9, 1.0), (2.2, 2.1), (2.2, -0.1), (3.5, 1.0)
    low = -0.9
    ph.battery(a, (0, low), (0, 1.0), r"\mathcal{E}", size=0.12, plate=0.22)
    ph.wire(a, [(0, 1.0), pa])
    ph.resistor(a, pa, pb, "1.0", size=0.6)
    ph.resistor(a, pa, pc, "2.2", size=0.6, side=-1)
    ph.resistor(a, pb, pc, "4.7", size=0.6)
    ph.resistor(a, pb, pd, "3.3", size=0.6)
    ph.resistor(a, pc, pd, "1.5", size=0.6, side=-1)
    ph.wire(a, [pd, (4.3, 1.0)])
    ph.resistor(a, (4.3, 1.0), (4.3, 0.0), "1.0", size=0.6)
    ph.meter(a, (4.3, 0.0), (4.3, low), "A", side=-1)
    ph.wire(a, [(4.3, low), (0, low)])
    for p, name, pos in ((pa, "a", "above"), (pb, "b", "above"), (pc, "c", "below"), (pd, "d", "above"),
                         ((2.2, low), "g", "below")):
        ph.junction(a, p, name, pos=pos)
    a.caption = "the network (kΩ)"
    h = ph.Frame(b, (0.5, 3.5), (-10, 3), box=(0, 0, 2.3, 1.8))
    h.axes("\\text{node}", "V_\\text{pred} - V_\\text{meas}", "", "mV", xticks=[1, 2, 3],
           xticklabels=["b", "c", "d"], yticks=[-10, -8, -6, -4, -2, 0, 2], grid=False)
    b.segment(h(0.5, 0), h(3.5, 0), color="muted", width=style.CTRL)
    for k in range(3):
        x = k + 1.12
        b.polygon([h(x - 0.07, -BAND[k]), h(x + 0.07, -BAND[k]), h(x + 0.07, BAND[k]), h(x - 0.07, BAND[k])],
                  fill=tint("muted", 0.3), color=None)
        h.point(k + 0.88, NOM[k], hollow=True, r=1.9)
        h.point(x, GOT[k], r=1.7, color="accent")
    b.text(h(2.0, -3.2), "nominal R", pos="right")
    b.text(h(1.5, 2.4), "measured R", pos="right", color="accent")
    b.text(h(0.6, -6.6), "5 percent: ±53 to ±76 mV", pos="right", color="mutedtext")
    b.caption = "simulated readings"
