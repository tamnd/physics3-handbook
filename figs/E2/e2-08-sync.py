"""E2, Chapter 8, fig:dig-sync. A synchronous counter of four D flip-flops that share the clock: D_0 is the inverted
output of the first stage, and D_k = Q_k XOR T_k for the later stages, with T_1 = Q_0 and T_k = T_(k-1) AND Q_(k-1)
from a chain of AND gates (turned to point down, above the XOR gates). The logic is checked here: from each of the 16
states, one edge of the clock gives the next count.
"""

from _e2_01 import terminal
from _e2_08 import dff, gate

from phb.figlib import FULL, figure
from phb.figlib import physics as ph


def next_state(q):
    """The inputs D of the four stages from their outputs q[0..3], as the gates of the figure form them."""
    d, t = [1 - q[0]], q[0]
    for k in range(1, 4):
        d.append(q[k] ^ t)
        t &= q[k]
    return d


for n in range(16):
    q = [(n >> k) & 1 for k in range(4)]
    assert sum(b << k for k, b in enumerate(next_state(q))) == (n + 1) % 16

ALT = ("A row of four D flip-flops whose clock inputs all hang from one clock line along the bottom. The first has "
       "its output Q bar taken over the top back to its input D. Each of the other three has an XOR gate in front of "
       "its input D. The lower input of each XOR gate is the output Q of its own stage, brought back over the top of "
       "the box. The upper input is T: for the second stage it is Q 0; for the third and fourth it comes down from an "
       "AND gate above, whose inputs are the T of the stage before and the Q of the stage before. The outputs Q 0 to "
       "Q 3 are marked above the boxes.")

SZ = "footnotesize"
W, H, L = 0.42, 0.62, 0.12          # the box of a flip-flop and its leads
Y0 = 0.3                            # the bottom of the boxes
YCLK = 0.1                          # the clock line
YFB = 1.08                          # the feedback of Q over the top
YT_OUT = 1.3                        # the output end of the AND gates
YQ_IN, YT_IN = 1.82, 1.95           # the lines of Q and of T into the AND gates
SG = 0.26                           # the size of the gates


@figure("e2-08-sync", size=(FULL, 2.2), alt=ALT)
def sync(c):
    x0s = [0.42, 1.94, 3.3, 4.66]
    boxes = [dff(c, (x, Y0), w=W, h=H, lead=L, size=SZ) for x in x0s]
    xq = [p["Q"][0] for p in boxes]
    yd, yc = boxes[0]["D"][1], boxes[0]["C"][1]

    # the clock: one line along the bottom, a branch up to each clock input
    xcs = [x - 0.24 for x in x0s]
    ph.wire(c, [(0.0, YCLK), (xcs[-1], YCLK)])
    terminal(c, (0.0, YCLK), r"\mathrm{clock}", pos="below")
    for k, x in enumerate(xcs):
        ph.wire(c, [(x, YCLK), (x, yc), boxes[k]["C"]])
        if k < 3:
            ph.junction(c, (x, YCLK))

    # the first stage divides by two
    b0 = boxes[0]
    xl, xr, yt = x0s[0] - 0.3, x0s[0] + W + 0.25, Y0 + H + 0.12
    ph.wire(c, [b0["Qb"], (xr, b0["Qb"][1]), (xr, yt), (xl, yt), (xl, yd), b0["D"]])

    t_drop = {}
    for k in range(1, 4):
        x0 = x0s[k]
        g = gate(c, "XOR", (x0 - L - 0.06 - 1.1 * SG, yd), s=SG, lead=0.06)
        ph.wire(c, [g["Y"], boxes[k]["D"]])
        xin = g["A"][0]
        xt, xf = xin - 0.04, xin - 0.14
        t_drop[k] = xt
        # the feedback of Q_k into the lower input
        ph.wire(c, [(xq[k], yd), (xq[k], YFB), (xf, YFB), (xf, g["B"][1]), g["B"]])
        # T_k into the upper input
        ph.wire(c, [(xt, YT_OUT), (xt, g["A"][1]), g["A"]])
        if k >= 2:
            a = gate(c, "AND", (xt, YT_OUT + 0.06 + SG), s=SG, rot=-90, lead=0.06)
            left, right = sorted((a["A"], a["B"]))
            ph.wire(c, [a["Y"], (xt, YT_OUT)])
            # Q_(k-1) into the left input, T_(k-1) into the right
            ph.wire(c, [(xq[k - 1], YFB if k > 1 else yd), (xq[k - 1], YQ_IN), (left[0], YQ_IN), left])
            if k == 2:
                src = [(xq[0], YT_OUT), (xq[0], YT_IN)]
            else:
                xs = t_drop[k - 1] + 0.22
                ph.junction(c, (t_drop[k - 1], 1.22))
                src = [(t_drop[k - 1], 1.22), (xs, 1.22), (xs, YT_IN)]
            ph.wire(c, src + [(right[0], YT_IN), right])
    # T_1 = Q_0
    ph.wire(c, [(xq[0], yd), (xq[0], YT_OUT), (t_drop[1], YT_OUT)])
    ph.junction(c, (xq[0], YT_OUT))
    for k in (1, 2):
        ph.junction(c, (xq[k], YFB))
    ph.wire(c, [(xq[3], YFB), (xq[3], 1.5)])
    ph.junction(c, (xq[3], YFB))
    terminal(c, (xq[3], 1.5))
    for k in range(4):
        c.label((xq[k] - 0.03, 1.45), f"Q_{k}", pos="left", size=SZ)
    for k in range(1, 4):
        c.label((t_drop[k] - 0.02, 1.15 if k == 1 else 1.42), f"T_{k}", pos="left", size=SZ)
