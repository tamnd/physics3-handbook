"""E2, Chapter 8, fig:dig-ripple. (a) A ripple counter of four D flip-flops, each a divider by two: the pulses clock
the first stage, and the inverted output of each stage clocks the next. (b) Sixteen pulses, one each unit of time,
and the outputs from _e2_08.ripple with no delays: read as Q_3 Q_2 Q_1 Q_0 they count 0 to 15 and start again at 0.
"""

from _e2_01 import terminal
from _e2_08 import count_at, divider, pulse_train, ripple, time_axis, wave

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

T0, T1 = 0.3, 17.4
TIMES = [float(k) for k in range(1, 17)]
PULSES = pulse_train(TIMES, 0.5)
QS = ripple(PULSES)
assert [count_at(QS, t + 0.25) for t in TIMES] == [k % 16 for k in range(1, 17)]

ALT = ("Two drawings, one above the other. The upper one is a row of four D flip-flops. Each has its output Q bar "
       "taken over the top back to its own input D, and the same Q bar goes on to the right into the clock input of "
       "the next flip-flop. The pulses come in from the left into the clock of the first. The outputs Q 0 to Q 3 are "
       "on the right of each box. The lower drawing shows sixteen pulses at equal steps and the four outputs: Q 0 "
       "changes at each pulse, Q 1 at every second, Q 2 at every fourth, and Q 3 at every eighth. The counts 1 to 15 "
       "and then 0 are written above the pulses.")


@figure("e2-08-ripple", size=(FULL, 3.2), panels=2, cols=1, share=False, alt=ALT)
def ripple_fig(a, b):
    pitch = 1.35
    ps = [divider(a, (0.5 + pitch * k, 0.3)) for k in range(4)]
    for k, p in enumerate(ps):
        terminal(a, p["Q"], f"Q_{k}", pos="above")
        if k < 3:
            ph.wire(a, [p["Qb"], ps[k + 1]["C"]])
            ph.junction(a, p["tap"])
    ph.wire(a, [(0.0, ps[0]["C"][1]), ps[0]["C"]])
    terminal(a, (0.0, ps[0]["C"][1]), r"\mathrm{pulses}", pos="left")
    a.caption = "four stages"

    def tx(t):
        return 0.6 + 0.27 * (t - T0)

    h, step = 0.18, 0.3
    rows = [(PULSES, r"\mathrm{pulses}", "ink")] + [(QS[k], f"Q_{k}", "accent") for k in range(4)]
    for i, (ch, name, color) in enumerate(rows):
        wave(b, ch, tx, 1.45 - step * i, h, T0, T1, color=color, name=name)
    for t in TIMES:
        b.label((tx(t + 0.5), 1.68), str(count_at(QS, t + 0.25)), pos="above", size="footnotesize", color="accent")
    time_axis(b, tx, 0.1, T0, T1, [], r"t", names=[])
    b.caption = "the count"
