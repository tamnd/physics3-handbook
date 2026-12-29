"""E2, Chapter 6, fig:fbk-predict. (a) A microphone 1.0 m from its speaker howls at 2.4 kHz (the pitch of the model
of the chapter, _e2_06.winner, with the gain K_HOWL). (b) The microphone moves to 0.50 m with the same gain: the sound
comes back in half the time, 1.46 ms in place of 2.92 ms. The reader is asked for the new pitch.
"""

from _e2_06 import C_AIR, microphone, speaker, winner

from phb.figlib import WIDE, figure
from phb.figlib import physics as ph

F1 = winner(1.0)[0]
assert abs(F1 - 2400) < 10 and abs(0.5 / C_AIR - 1.46e-3) < 0.005e-3

ALT = ("Two drawings of a microphone on the left, facing a loudspeaker on the right. In the first the distance "
       "between them is marked 1.0 metre, the time 2.9 milliseconds, and the howl 2.4 kilohertz. In the second the "
       "microphone stands at half the distance, marked 0.50 metre and 1.5 milliseconds, and the pitch of the howl is "
       "a question mark.")

SCALE = 2.0                                   # inches of drawing for each metre


@figure("e2-06-predict", size=(WIDE, 1.5), panels=2, alt=ALT)
def predict(a, b):
    cases = ((a, 1.0, r"1.0\ \mathrm{m}", r"2.9\ \mathrm{ms}", r"\mathrm{howl}\ 2.4\ \mathrm{kHz}"),
             (b, 0.5, r"0.50\ \mathrm{m}", r"1.5\ \mathrm{ms}", r"\mathrm{howl}\ ?"))
    for c, d, dist, t, pitch in cases:
        xs = 2.1
        xm = xs - SCALE * d
        microphone(c, (xm, 0.6), s=0.24, face=1)
        speaker(c, (xs, 0.6), s=0.4, face=-1)
        ph.dimension(c, (xm, 0.2), (xs, 0.2), dist)
        c.label(((xm + 0.12 + xs - 0.25) / 2, 0.6), t, pos="center", size="footnotesize")
        c.label(((xm + xs) / 2, 1.05), pitch, pos="above", size="footnotesize", color="accent", gap=2)
    a.caption = "at 1.0 m"
    b.caption = "at 0.50 m"
