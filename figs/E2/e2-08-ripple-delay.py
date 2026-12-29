"""E2, Chapter 8, fig:dig-ripple-delay. The step of a ripple counter from 0111 to 1000 with a delay of 20 ns a stage,
the typical delay of the 74HC74 at 4.5 V [ti2021sn74hc74], from _e2_08.ripple: the pulse rises at t = 0; Q_0, Q_1
and Q_2 fall at 20, 40 and 60 ns, and Q_3 rises at 80 ns. The number shown: 7, then 6, 4 and 0 for 20 ns each,
then 8 (ex:dig-ripple).
"""

from _e2_08 import T_PD_TYP, count_at, edge_line, pulse_train, ripple, time_axis, wave

from phb.figlib import FULL, figure

T0, T1 = -30.0, 130.0
PULSES = pulse_train([-800.0 + 100 * k for k in range(7)] + [0.0], 50.0)
QS = ripple(PULSES, delay=T_PD_TYP)
STEPS = [0.0, 20.0, 40.0, 60.0, 80.0]
SHOWN = [count_at(QS, t) for t in (-15.0, 30.0, 50.0, 70.0, 105.0)]
assert SHOWN == [7, 6, 4, 0, 8] and count_at(QS, 10.0) == 7

ALT = ("Five waveforms against time from -30 to 130 nanoseconds, with dotted lines at 20, 40, 60 and 80. The pulse "
       "rises at 0. Q 0 falls at 20, Q 1 at 40 and Q 2 at 60 nanoseconds, each one step after the one above it, and Q "
       "3 rises at 80. Under them a row of numbers gives the count that the outputs show: 7 up to 20 nanoseconds, then "
       "6, then 4, then 0, each for 20 nanoseconds, and 8 from 80 nanoseconds on.")


@figure("e2-08-ripple-delay", size=(FULL, 2.1), alt=ALT)
def ripple_delay(c):
    def tx(t):
        return 0.8 + 0.026 * (t - T0)

    h, step = 0.2, 0.32
    rows = [(PULSES, r"\mathrm{pulse}", "ink")] + [(QS[k], f"Q_{k}", "accent") for k in range(4)]
    top = 0.75 + 4 * step
    for t in STEPS[1:]:
        edge_line(c, tx(t), 0.3, top + h + 0.05)
    for i, (ch, name, color) in enumerate(rows):
        wave(c, ch, tx, top - step * i, h, T0, T1, color=color, name=name)
    bounds = [T0, 20.0, 40.0, 60.0, 80.0, T1]
    for k, n in enumerate(SHOWN):
        c.label((tx((bounds[k] + bounds[k + 1]) / 2), 0.5), str(n), pos="center", size="footnotesize",
                color="accent")
    c.label((tx(T0) - 0.06, 0.5), r"\mathrm{count}", pos="left", size="footnotesize", color="accent")
    time_axis(c, tx, 0.3, T0, T1, [0, 20, 40, 60, 80, 100, 120], r"t\ (\mathrm{ns})")
