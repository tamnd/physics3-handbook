"""E2, Chapter 8, fig:dig-flipflop. (a) The gated D latch: NAND(D, E) and NAND(not D, E) drive the inputs S and R
(both active low) of an SR latch. (b) The edge-triggered D flip-flop: a master and a slave gated latch, the clock to
the enable of the slave directly and to that of the master through an inverter. (c) The symbol of the D flip-flop.
Both circuits are checked here: the latch follows D while E = 1 and holds while E = 0; the flip-flop takes D at the
rising edges of the clock only.
"""

from _e2_01 import terminal
from _e2_08 import block, dff, gate

from phb.figlib import FULL, figure
from phb.figlib import physics as ph


def nand(x, y):
    return 1 - (x & y)


def d_latch(d, e, q):
    """The next Q of the gated D latch of NAND gates from its inputs and its present Q (settled)."""
    sb, rb = nand(d, e), nand(1 - d, e)
    for _ in range(4):
        qb = nand(rb, q)
        q = nand(sb, qb)
    return q


for q0 in (0, 1):
    for d in (0, 1):
        assert d_latch(d, 1, q0) == d and d_latch(d, 0, q0) == q0
# the flip-flop: the master is open while the clock is low, the slave while it is high
qm, qs, seq = 0, 0, []
for clk, d in ((0, 1), (1, 1), (1, 0), (0, 0), (1, 0), (1, 1), (0, 1), (0, 0), (1, 0)):
    qm = d_latch(d, 1 - clk, qm)
    qs = d_latch(qm, clk, qs)
    seq.append(qs)
assert seq == [0, 1, 1, 1, 0, 0, 0, 0, 0]

ALT = ("Three drawings. The first is a gated D latch: the input D goes to the upper of two NAND gates and, through an "
       "inverter, to the lower one; the input E goes to both. Their outputs go to the inputs S bar and R bar of a box "
       "marked SR latch, whose outputs are Q and Q bar. The second is a D flip-flop: two boxes marked D latch, the "
       "master and the slave, in a row. The input D goes into the master, and the output of the master into the D "
       "input of the slave, whose output is Q. The clock comes in at the bottom and goes straight to the enable input "
       "E of the slave, and through an inverter to the enable input of the master. The third is the symbol of the D "
       "flip-flop: a box with D and a small triangle for the clock on the left, and Q and Q bar on the right.")

SZ = "footnotesize"


def latch_box(c, x0, y0, x1, y1, names):
    """A box with the names of its pins inside: (x, y, name, side) with side "left" or "right"."""
    block(c, x0, y0, x1, y1)
    for x, y, n, side in names:
        c.label((x + (0.03 if side == "left" else -0.03), y), n, pos="right" if side == "left" else "left", size=SZ)


@figure("e2-08-flipflop", size=(FULL, 2.0), panels=3, ratios=(2.6, 2.4, 1.3), share=False, alt=ALT)
def flipflop(a, b, c):
    s = 0.44
    g1 = gate(a, "NAND", (0.75, 1.25), s=s)
    g2 = gate(a, "NAND", (0.75, 0.45), s=s)
    inv = gate(a, "NOT", (0.05, g2["B"][1]), s=0.34, lead=0.08)
    xl = -0.4
    ph.wire(a, [(xl, g1["A"][1]), g1["A"]])
    ph.junction(a, (-0.25, g1["A"][1]))
    ph.wire(a, [(-0.25, g1["A"][1]), (-0.25, g2["B"][1]), inv["A"]])
    ph.wire(a, [inv["Y"], g2["B"]])
    ye = 0.85
    ph.wire(a, [(xl, ye), (0.45, ye)])
    ph.junction(a, (0.45, ye))
    ph.wire(a, [(0.45, ye), (0.45, g1["B"][1]), g1["B"]])
    ph.wire(a, [(0.45, ye), (0.45, g2["A"][1]), g2["A"]])
    a.label((xl, g1["A"][1]), "D", pos="left", size=SZ)
    a.label((xl, ye), "E", pos="left", size=SZ)
    x0 = 1.55
    ph.wire(a, [g1["Y"], (x0, 1.25)])
    ph.wire(a, [g2["Y"], (x0, 0.45)])
    latch_box(a, x0, 0.25, x0 + 0.55, 1.45, ((x0, 1.25, r"\overline{S}", "left"), (x0, 0.45, r"\overline{R}", "left"),
                                           (x0 + 0.55, 1.25, "Q", "right"), (x0 + 0.55, 0.45, r"\overline{Q}", "right")))
    a.text((x0 + 0.275, 1.47), "SR latch", pos="above", size=SZ)
    ph.wire(a, [(x0 + 0.55, 1.25), (x0 + 0.72, 1.25)])
    ph.wire(a, [(x0 + 0.55, 0.45), (x0 + 0.72, 0.45)])
    a.caption = "the gated D latch"
    # the master and the slave
    yd, yen, bw = 1.05, 0.6, 0.55
    for x0, word in ((0.45, "master"), (1.3, "slave")):
        latch_box(b, x0, 0.4, x0 + bw, 1.25, ((x0, yd, "D", "left"), (x0, yen, "E", "left"),
                                               (x0 + bw, yd, "Q", "right")))
        b.text((x0 + bw / 2, 1.27), word, pos="above", size=SZ)
    ph.wire(b, [(-0.2, yd), (0.45, yd)])
    b.label((-0.2, yd), "D", pos="left", size=SZ)
    ph.wire(b, [(0.45 + bw, yd), (1.3, yd)])
    ph.wire(b, [(1.3 + bw, yd), (2.05, yd)])
    b.label((2.05, yd), "Q", pos="right", size=SZ)
    inv = gate(b, "NOT", (-0.03, yen), s=0.3, lead=0.08)
    yc, xj = 0.2, inv["A"][0]
    ph.wire(b, [(-0.2, yc), (1.15, yc), (1.15, yen), (1.3, yen)])
    ph.junction(b, (xj, yc))
    ph.wire(b, [(xj, yc), inv["A"]])
    ph.wire(b, [inv["Y"], (0.45, yen)])
    terminal(b, (-0.2, yc), r"\mathrm{clock}", pos="below")
    b.caption = "the D flip-flop"
    p = dff(c, (0.0, 0.4), w=0.55, h=0.85)
    c.label(p["D"], "D", pos="left", size=SZ)
    c.label(p["C"], r"\mathrm{clock}", pos="left", size=SZ)
    c.caption = "its symbol"
