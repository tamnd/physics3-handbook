"""E2, Chapter 8, fig:dig-adder. (a) The half adder: S = A xor B and C = AB, checked on its truth table: A + B =
2C + S. (b) The 74HC00 from above [ti2021sn74hc00]: four NAND gates of two inputs in a case of 14 pins, gate k with
the inputs kA, kB and the output kY on the pins 1, 2, 3 (gate 1), 4, 5, 6 (gate 2), 9, 10, 8 (gate 3) and 12, 13, 11
(gate 4), the ground on pin 7 and the supply on pin 14.
"""

from _e2_08 import PART, gate

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

for A in (0, 1):
    for B in (0, 1):
        assert A + B == 2 * (A & B) + (A ^ B)

# (gate, its input A pin, input B pin, output pin)
PINS = ((1, 1, 2, 3), (2, 4, 5, 6), (3, 9, 10, 8), (4, 12, 13, 11))
NAMES = {1: "1A", 2: "1B", 3: "1Y", 4: "2A", 5: "2B", 6: "2Y", 7: r"\mathrm{GND}", 8: "3Y", 9: "3A", 10: "3B", 11: "4Y",
         12: "4A", 13: "4B", 14: r"V_\mathrm{CC}"}

ALT = ("Two drawings. The first is a half adder: the inputs A and B each split at a dot and go to two gates, an XOR "
       "gate on top whose output is the sum S, and an AND gate below whose output is the carry C. The second is the "
       "74HC00 seen from above, a long rectangle with a notch at its left end and seven pins along each long side, "
       "numbered 1 to 7 along the bottom from the left and 8 to 14 along the top from the right. Inside, four NAND "
       "gates: two on the bottom point up, with inputs on pins 1 and 2 and the output on pin 3, and inputs on pins 4 "
       "and 5 and the output on pin 6; two on the top point down, with inputs on pins 13 and 12 and the output on pin "
       "11, and inputs on pins 10 and 9 and the output on pin 8. Pin 7 is the ground and pin 14 the supply.")

H = 1.7                                      # the height of the case


def pin_x(n):
    """The x of the pin n: 1 to 7 along the bottom from the left, 8 to 14 along the top from the right."""
    return 0.3 + 0.3 * ((n - 1) if n <= 7 else (14 - n))


@figure("e2-08-adder", size=(FULL, 2.2), panels=2, ratios=(1.0, 1.25), share=False, alt=ALT)
def adder(a, b):
    s = 0.5
    gx = gate(a, "XOR", (1.0, 1.2), s=s)
    ga = gate(a, "AND", (1.0, 0.4), s=s)
    ya, yb = gx["A"][1], ga["B"][1]
    ph.wire(a, [(0.1, ya), gx["A"]])
    ph.wire(a, [(0.1, yb), ga["B"]])
    ph.wire(a, [(0.35, ya), (0.35, ga["A"][1]), ga["A"]])
    ph.wire(a, [(0.55, yb), (0.55, gx["B"][1]), gx["B"]])
    ph.junction(a, (0.35, ya))
    ph.junction(a, (0.55, yb))
    a.label((0.1, ya), "A", pos="left", size="footnotesize")
    a.label((0.1, yb), "B", pos="left", size="footnotesize")
    a.label(gx["Y"], r"S = A \oplus B", pos="right", size="footnotesize")
    a.label(ga["Y"], r"C = AB", pos="right", size="footnotesize")
    a.caption = "a half adder"
    # the case
    x1 = 2.4
    b.path([(0, 0), (x1, 0), (x1, H), (0, H)], color="ink", width=PART, closed=True)
    b.arc((0, H / 2), 0.11, -90, 90, color="ink", width=PART)
    for n in range(1, 15):
        x = pin_x(n)
        if n <= 7:
            b.path([(x, 0), (x, -0.12)], color="ink", width=1.6)
            b.label((x + 0.01, 0.1), str(n), pos="right", size="footnotesize", color="muted")
            b.label((x, -0.12), NAMES[n], pos="below", size="footnotesize")
        else:
            b.path([(x, H), (x, H + 0.12)], color="ink", width=1.6)
            b.label((x + 0.01, H - 0.1), str(n), pos="right", size="footnotesize", color="muted")
            b.label((x, H + 0.12), NAMES[n], pos="above", size="footnotesize")
    gs = 0.3
    for k, pa, pb, py in PINS:
        bottom = pa <= 7
        xm = (pin_x(pa) + pin_x(pb)) / 2
        if bottom:
            g = gate(b, "NAND", (xm, 0.36), s=gs, rot=90, lead=0.06)
            yj, yo = 0.22, 0.80
        else:
            g = gate(b, "NAND", (xm, H - 0.36), s=gs, rot=-90, lead=0.06)
            yj, yo = H - 0.22, H - 0.80
        for p, end in ((pa, g["A"]), (pb, g["B"])):
            ye = 0.0 if bottom else H
            ph.wire(b, [(pin_x(p), ye), (pin_x(p), yj), (end[0], yj), end])
        ph.wire(b, [g["Y"], (g["Y"][0], yo), (pin_x(py), yo), (pin_x(py), 0.0 if bottom else H)])
    b.caption = "the 74HC00"
