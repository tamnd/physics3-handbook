"""E2, Chapter 8, fig:dig-toggle. (a) A D flip-flop with its inverted output joined to its input, so that it
toggles at each rising edge of its clock. (b) A clock of 1 MHz, high for 0.25 us of each period, and the output Q
from _e2_08.toggles_on, with no delay: a square wave of 500 kHz, high for exactly half of each period.
"""

from _e2_01 import terminal
from _e2_08 import divider, edge_line, pulse_train, time_axis, toggles_on, wave

from phb.figlib import FULL, figure
from phb.figlib import physics as ph

T0, T1 = 0.0, 6.2
EDGES = [0.5 + k for k in range(6)]
CLK = pulse_train(EDGES, 0.25)
Q = toggles_on(CLK)
ups = [t for t, v in Q[1:] if v == 1]
downs = [t for t, v in Q[1:] if v == 0]
assert [t for t, _ in Q[1:]] == EDGES
assert all(abs(d - u - 1.0) < 1e-12 for u, d in zip(ups, downs)) and abs(ups[1] - ups[0] - 2.0) < 1e-12

ALT = ("Two drawings. The first is a D flip-flop whose output Q bar is taken by a wire over the top of the box back to "
       "its input D; the clock comes in from the left and Q leaves on the right. The second shows two waveforms "
       "against time from 0 to 6 microseconds. The clock is a row of short pulses, one each microsecond, each high "
       "for a quarter of the period; dotted lines mark the rising edges. The output Q changes at each rising edge, so "
       "it is high for 1 microsecond and low for 1 microsecond in turn.")


@figure("e2-08-toggle", size=(FULL, 1.8), panels=2, ratios=(0.75, 1.6), share=False, alt=ALT)
def toggle(a, b):
    p = divider(a, (0.5, 0.3))
    ph.wire(a, [(0.05, p["C"][1]), p["C"]])
    terminal(a, (0.05, p["C"][1]), r"\mathrm{clock}", pos="below")
    terminal(a, p["Q"], "Q", pos="above")
    a.caption = "a divider by two"

    def tx(t):
        return 0.65 + 0.48 * (t - T0)

    h = 0.25
    for t in EDGES:
        edge_line(b, tx(t), 0.3, 1.35)
    wave(b, CLK, tx, 0.95, h, T0, T1, name=r"\mathrm{clock}")
    wave(b, Q, tx, 0.45, h, T0, T1, color="accent", name="Q")
    time_axis(b, tx, 0.25, T0, T1, [0, 1, 2, 3, 4, 5, 6], r"t\ (\mu\mathrm{s})")
    b.caption = "the signals"
