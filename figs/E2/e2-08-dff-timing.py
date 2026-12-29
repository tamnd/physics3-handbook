"""E2, Chapter 8, fig:dig-dff-timing. One clock (rising at t = 1, 2, ... 7, high for half of each period) and one
input D for a gated D latch with the clock as its enable and for a D flip-flop, with no delays. The latch follows D
while the clock is high, the short pulse at 5.15 to 5.30 included; the flip-flop takes the value of D at each rising
edge, and the short pulse never reaches it.
"""

from _e2_08 import edge_line, level_at, time_axis, wave

from phb.figlib import FULL, figure

T0, T1 = 0.4, 7.9
EDGES = [float(k) for k in range(1, 8)]
CLK = [(-1e9, 0)]
for t in EDGES:
    CLK += [(t, 1), (t + 0.5, 0)]
D = [(-1e9, 0), (1.7, 1), (3.2, 0), (5.15, 1), (5.3, 0), (6.6, 1)]


def latch():
    out, q = [(-1e9, 0)], 0
    for k in range(int((T1 - T0) * 1000) + 1):
        t = T0 + k / 1000
        if level_at(CLK, t) == 1 and level_at(D, t) != q:
            q = level_at(D, t)
            out.append((t, q))
    return out


def flipflop():
    out, q = [(-1e9, 0)], 0
    for t in EDGES:
        v = level_at(D, t)
        if v != q:
            q = v
            out.append((t, q))
    return out


QL, QF = latch(), flipflop()
assert [round(t, 2) for t, _ in QL[1:]] == [2.0, 3.2, 5.15, 5.3, 7.0]
assert [t for t, _ in QF[1:]] == [2.0, 4.0, 7.0]

ALT = ("Four waveforms against time. The clock rises seven times, at regular steps, and is high for half of each "
       "period; dotted lines mark the rising edges. D rises between the first and the second edge, falls while the "
       "clock is high after the third edge, makes a short pulse while the clock is high after the fifth edge, and "
       "rises again before the last edge. The output of the latch rises at the second edge, falls with D in the "
       "middle of a high clock, copies the short pulse, and rises at the last edge. The output of the flip-flop "
       "rises at the second edge, falls at the fourth, ignores the short pulse, and rises at the seventh.")


@figure("e2-08-dff-timing", size=(FULL, 2.0), alt=ALT)
def timing(c):
    def tx(t):
        return 0.8 + 0.55 * (t - T0)

    h, step = 0.24, 0.42
    rows = ((CLK, r"\mathrm{clock}", "ink"), (D, "D", "ink"), (QL, r"Q\ \mathrm{latch}", "accent"),
            (QF, r"Q\ \mathrm{flip\text{-}flop}", "accent"))
    top = 0.35 + step * 3
    for t in EDGES:
        edge_line(c, tx(t), 0.3, top + h + 0.08)
    for i, (ch, name, color) in enumerate(rows):
        wave(c, ch, tx, top - step * i, h, T0, T1, color=color, name=name)
    c.text((tx(5.22), top - step - 0.02), "short pulse", pos="below", size="footnotesize", color="muted")
