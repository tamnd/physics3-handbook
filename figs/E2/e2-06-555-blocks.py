"""E2, Chapter 6, fig:fbk-555-blocks. The NE555 as blocks [ti2026ne555], drawn inside a dashed outline with its eight
pins, wired as an oscillator. Three equal resistors from pin 8 to pin 1 make the taps at 2/3 and 1/3 of V_CC; the
upper tap is also pin 5. The threshold comparator (pin 6 against 2/3 V_CC) resets the flip-flop, the trigger
comparator (pin 2 against 1/3 V_CC) sets it; its output Q drives the output stage to pin 3 and its inverse the
discharge transistor at pin 7. Pin 4, the reset, is tied to V_CC. Outside, R_A from V_CC to pin 7, R_B from pin 7 to
pins 2 and 6, C from there to the ground, and 10 nF from pin 5 to the ground. Wires that cross without a dot are not
joined.
"""

from _e2_01 import ground, terminal
from _e2_04 import npn
from _e2_05 import PART, opamp

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

XL, XR, YB, YT = 1.3, 4.6, 0.0, 2.4          # the outline of the chip
XD, Y23, Y13 = 1.7, 1.95, 0.55               # the divider and its two taps
YV = 3.2                                     # the supply rail outside

ALT = ("A block diagram of the 555 timer chip inside a dashed outline, with its pins numbered, wired as an "
       "oscillator. Inside on the left, three equal resistors in series run from pin 8 at the top to pin 1, the "
       "ground, at the bottom. The upper tap feeds the minus input of an upper comparator and also comes out at pin 5; "
       "the lower tap feeds the plus input of a lower comparator. Pin 6 enters the plus input of the upper comparator "
       "and pin 2 the minus input of the lower one. The upper comparator drives the input R of a flip-flop and the "
       "lower one its input S. The output Q of the flip-flop goes through a buffer to pin 3, v out, and its inverse "
       "drives the base of a transistor whose collector is pin 7 and whose emitter goes to the ground. Pin 4 runs to "
       "the flip-flop from the top. Outside, a rail V CC feeds pins 8 and 4 and a resistor R A down to a point that a "
       "wire takes under the chip to pin 7. From that point a resistor R B goes down to pins 6 and 2, which are "
       "joined, and a capacitor C goes from there to the ground. A capacitor of 10 nanofarads joins pin 5 to the "
       "ground.")


@figure("e2-06-555-blocks", size=(FULL, 3.3), alt=ALT)
def blocks(c):
    c.path([(XL, YB), (XR, YB), (XR, YT), (XL, YT)], color="muted", width=style.CTRL, dash="dashed", closed=True)
    c.text((XR - 0.08, YT - 0.12), "NE555", pos="below left", size="scriptsize", color="muted")
    # the divider of three equal resistors
    ph.resistor(c, (XD, YT), (XD, Y23), None, size=0.3)
    ph.resistor(c, (XD, Y23), (XD, Y13), None, size=0.5)
    ph.resistor(c, (XD, Y13), (XD, YB), None, size=0.3)
    # the two comparators
    up = opamp(c, (2.55, 1.8), s=0.6, minus_top=True)
    lo = opamp(c, (2.55, 0.7), s=0.6, minus_top=True)
    ph.wire(c, [(XD, Y23), up["-"]])
    ph.wire(c, [(XD, Y13), lo["+"]])
    ph.junction(c, (XD, Y23))
    ph.junction(c, (XD, Y13))
    ph.wire(c, [(XL, up["+"][1]), up["+"]])
    ph.wire(c, [(XL, lo["-"][1]), lo["-"]])
    # pin 5 on the upper tap
    x5 = 2.0
    ph.junction(c, (x5, Y23))
    ph.wire(c, [(x5, Y23), (x5, YT)])
    # the flip-flop
    fx0, fx1, fy0, fy1 = 3.35, 3.95, 1.1, 2.0
    c.path([(fx0, fy0), (fx1, fy0), (fx1, fy1), (fx0, fy1)], color="ink", width=PART, closed=True)
    ph.wire(c, [up["out"], (fx0, up["out"][1])])
    ys = 1.25
    ph.wire(c, [lo["out"], (3.25, lo["out"][1]), (3.25, ys), (fx0, ys)])
    c.label((fx0, up["out"][1]), r"R", pos="right", size="scriptsize", gap=2)
    c.label((fx0, ys), r"S", pos="right", size="scriptsize", gap=2)
    yq = 1.55
    c.label((fx1, yq), r"Q", pos="left", size="scriptsize", gap=2)
    xq = 3.65
    c.label((xq, fy0), r"\bar{Q}", pos="above", size="scriptsize", gap=2)
    # the output stage to pin 3
    ph.wire(c, [(fx1, yq), (4.05, yq)])
    c.path([(4.05, yq + 0.13), (4.3, yq), (4.05, yq - 0.13)], color="ink", width=PART, closed=True)
    ph.wire(c, [(4.3, yq), (XR, yq), (4.9, yq)])
    terminal(c, (4.9, yq), r"v_\mathrm{out}", pos="right")
    # the discharge transistor at pin 7
    q = npn(c, (4.0, 0.6), s=0.45, names=False)
    ph.wire(c, [(xq, fy0), (xq, 0.6), q["B"]])
    ground(c, q["E"])
    x7 = 4.45
    ph.wire(c, [q["C"], (x7, q["C"][1]), (x7, YB)])
    # pin 4, the reset, to the flip-flop
    ph.wire(c, [(xq, fy1), (xq, YV)])
    # outside: the supply, pin 8 and pin 1
    terminal(c, (0.3, YV), r"V_\mathrm{CC}", pos="left")
    ph.wire(c, [(0.3, YV), (xq, YV)])
    ph.wire(c, [(XD, YT), (XD, YV)])
    for x in (XD, xq):
        ph.junction(c, (x, YV))
    ph.wire(c, [(XD, YB), (XD, -0.1)])
    ground(c, (XD, -0.1))
    # pin 5 to the ground through 10 nF
    y5 = 2.72
    ph.wire(c, [(x5, YT), (x5, y5), (2.15, y5)])
    ph.capacitor(c, (2.15, y5), (2.5, y5), r"10\ \mathrm{nF}", side=1, size=0.1, plate=0.13)
    ph.wire(c, [(2.5, y5), (2.8, y5)])
    ground(c, (2.8, y5))
    # outside: R_A, R_B and C
    xa, xb, y7 = 0.3, 0.8, 2.2
    ph.resistor(c, (xa, YV), (xa, y7), r"R_\mathrm{A}", size=0.5, side=-1)
    ph.junction(c, (xa, y7))
    ph.wire(c, [(xa, y7), (xb, y7)])
    y6, y2 = up["+"][1], lo["-"][1]
    ph.resistor(c, (xb, y7), (xb, y6), r"R_\mathrm{B}", size=0.35, side=1)
    ph.wire(c, [(xb, y6), (XL, y6)])
    ph.wire(c, [(xb, y6), (xb, y2), (XL, y2)])
    for p in ((xb, y6), (xb, y2)):
        ph.junction(c, p)
    ph.capacitor(c, (xb, y2), (xb, 0.3), "C", side=1, size=0.12, plate=0.16)
    ground(c, (xb, 0.3))
    yu = -0.62
    ph.wire(c, [(xa, y7), (xa, yu), (x7, yu), (x7, YB)])
    # the pin numbers, outside the outline
    for p, n, pos in (((XD, YT), "8", "above left"), ((xq, YT), "4", "above right"), ((x5, YT), "5", "above left"),
                      ((XL, y6), "6", "above left"), ((XL, y2), "2", "above left"), ((XD, YB - 0.05), "1", "left"),
                      ((x7, YB), "7", "below right"), ((XR, yq), "3", "above right")):
        c.label(p, n, pos=pos, size="scriptsize", gap=1.5, color="muted")
