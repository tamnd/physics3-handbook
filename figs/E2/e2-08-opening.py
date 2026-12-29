"""E2, Chapter 8, fig:dig-opening. (a) A counter of people at a door: a red LED sends a beam across the door to a
photodiode; each person breaks it once, a Schmitt trigger makes one clean pulse of each break, a ripple counter of four
flip-flops counts the pulses, and four LEDs show the count Q_3 Q_2 Q_1 Q_0 = 0110, six people. (b) The pulses of ten
people, at times drawn by hand, each 0.25 s long, and the four outputs from _e2_08.ripple: they count 1 to 10.
"""

from _e2_08 import PART, count_at, pulse_train, ripple, time_axis, wave

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

TIMES = (0.6, 1.5, 2.1, 3.3, 3.9, 4.4, 5.6, 6.3, 6.9, 7.8)
PULSES = pulse_train(TIMES, 0.25)
QS = ripple(PULSES)
T_END = 8.6
assert [count_at(QS, t + 0.3) for t in TIMES] == list(range(1, 11))
assert count_at(QS, 5.0) == 6 and [(6 >> k) & 1 for k in (3, 2, 1, 0)] == [0, 1, 1, 0]

ALT = ("Two drawings. The first shows a doorway with a person walking through it. A red LED on the left post sends a "
       "dashed beam across the door to a photodiode on the right post, and the person breaks the beam. A wire runs "
       "from the photodiode to a box marked Schmitt trigger and on to a box marked four flip-flops. Under that box "
       "four LEDs show the count, Q 3 to Q 0: off, on, on, off, which is 0110, six. The second drawing shows five "
       "square waveforms against time from 0 to 8 seconds. The top one is ten short pulses at uneven times, with the "
       "count 1 to 10 written after them. Below it Q 0 changes at each pulse, Q 1 at every second pulse, Q 2 at "
       "every fourth and Q 3 once, at the eighth.")


@figure("e2-08-opening", size=(FULL, 2.3), panels=2, ratios=(1.1, 1.0), share=False, alt=ALT)
def opening(a, b):
    # the door, the beam and the person
    yb = 0.8
    for x in (0.0, 0.95):
        a.path([(x, 0.0), (x, 1.7)], color="muted", width=2.4)
    a.path([(-0.04, 1.7), (0.99, 1.7)], color="muted", width=2.4)
    a.path([(-0.2, 0.0), (1.1, 0.0)], color="muted", width=0.6)
    a.path([(0.06, yb), (0.89, yb)], color="accent", width=style.VECTOR, dash="dashed")
    ph.person(a, (0.52, 0.0), h=1.3, arm=-70.0)
    a.circle((0.06, yb), 0.045, color="accent", width=PART, fill="accent")
    a.path([(0.86, yb - 0.06), (0.95, yb - 0.06), (0.95, yb + 0.06), (0.86, yb + 0.06)], color="ink", width=PART,
           closed=True, fill="ink")
    a.text((0.06, yb + 0.08), "LED", pos="above", size="footnotesize", color="accent")
    a.text((0.47, 1.73), "door", pos="above", size="footnotesize", color="muted")
    # the pulse shaper and the counter
    ph.wire(a, [(0.95, yb), (1.25, yb)])
    a.path([(1.25, 0.58), (1.95, 0.58), (1.95, 1.02), (1.25, 1.02)], color="ink", width=PART, closed=True)
    a.text((1.6, 0.86), "Schmitt", pos="center", size="footnotesize")
    a.text((1.6, 0.71), "trigger", pos="center", size="footnotesize")
    ph.wire(a, [(1.95, yb), (2.15, yb)])
    a.path([(2.15, 0.5), (3.15, 0.5), (3.15, 1.1), (2.15, 1.1)], color="ink", width=PART, closed=True)
    a.text((2.65, 0.88), "four", pos="center", size="footnotesize")
    a.text((2.65, 0.72), "flip-flops", pos="center", size="footnotesize")
    for k, x in enumerate((2.3, 2.53, 2.77, 3.0)):
        bit = (6 >> (3 - k)) & 1
        a.path([(x, 0.5), (x, 0.3)], color="ink", width=PART)
        a.circle((x, 0.24), 0.06, color="accent" if bit else "ink", width=PART, fill="accent" if bit else "white")
        a.label((x, 0.14), str(bit), pos="below", size="footnotesize", color="accent" if bit else "ink")
        a.label((x, -0.08), f"Q_{3 - k}", pos="below", size="footnotesize")
    a.caption = "the counter"
    # the waveforms
    def tx(t):
        return 0.45 + 0.29 * t

    h, step = 0.2, 0.33
    rows = [(PULSES, r"\mathrm{pulses}", "accent")] + [(QS[k], f"Q_{k}", "ink") for k in range(4)]
    for i, (ch, name, color) in enumerate(rows):
        wave(b, ch, tx, 1.6 - step * i, h, 0.0, T_END, color=color, name=name)
    edges = list(TIMES) + [T_END + 0.6]
    for k in range(10):
        b.label((tx((edges[k] + 0.25 + edges[k + 1]) / 2 - 0.1), 1.83), str(k + 1), pos="above",
                size="footnotesize", color="accent")
    time_axis(b, tx, 0.15, 0.0, T_END, [0, 2, 4, 6, 8], r"t\ (\mathrm{s})")
    b.caption = "the count"
