"""E2, Chapter 6, fig:fbk-opening. A loop through the air: a microphone, an amplifier and a speaker 1.0 m away. The
signal goes through the wires at once; the sound comes back across the air in d/c = 1.0 m / 343 m/s = 2.9 ms, and goes
round again. The arcs are the fronts of the sound on its way from the speaker to the microphone.
"""

from _e2_05 import PART
from _e2_06 import C_AIR, microphone, speaker

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

D = 1.0
assert abs(D / C_AIR - 2.9e-3) < 0.05e-3

ALT = ("A drawing of a loop. On the left a microphone faces right; on the right a loudspeaker faces left, towards it. "
       "Under them a wire runs from the microphone to an amplifier, a triangle marked gain, in the middle, and on to "
       "the speaker. Between the speaker and the microphone, at their height, curved sound fronts travel to the left, "
       "with an arrow over them marked sound, 1.0 metre in 2.9 milliseconds. An arrow under the wires is marked "
       "signal, at once. Together the wire and the air make a closed loop.")


@figure("e2-06-opening", size=(FULL, 1.7), alt=ALT)
def opening(c):
    ym, xm, xs = 1.1, 0.4, 3.6
    lead_m = microphone(c, (xm, ym), s=0.3, face=1)
    lead_s = speaker(c, (xs, ym), s=0.5, face=-1)
    # the wires: down from the microphone, through the amplifier, up to the speaker
    ya = 0.25
    xa0, xa1 = 1.75, 2.25
    ph.wire(c, [lead_m, (lead_m[0], ya), (xa0, ya)])
    c.path([(xa0, ya + 0.25), (xa1, ya), (xa0, ya - 0.25)], color="ink", width=PART, closed=True)
    c.text(((xa0 + xa1) / 2, ya + 0.27), "gain", pos="above", size="footnotesize")
    ph.wire(c, [(xa1, ya), (lead_s[0], ya), lead_s])
    c.arrow((1.0, ya - 0.42), (3.0, ya - 0.42), width=style.VECTOR, color="muted")
    c.label((2.0, ya - 0.42), r"\mathrm{signal,\ at\ once}", pos="below", size="footnotesize", color="muted", gap=2)
    # the sound, back across the air
    for k in range(5):
        x = 3.05 - 0.45 * k
        c.arc((x + 0.6, ym), 0.6, 160, 200, color="accent", width=style.CURVE)
    c.arrow((3.0, ym + 0.5), (1.0, ym + 0.5), width=style.VECTOR, color="accent")
    c.label((2.0, ym + 0.5), r"\mathrm{sound},\ 1.0\ \mathrm{m\ in}\ 2.9\ \mathrm{ms}", pos="above",
            size="footnotesize", color="accent", gap=2)
    c.text((xm, ym + 0.2), "microphone", pos="above", size="footnotesize")
    c.text((xs, ym + 0.3), "speaker", pos="above", size="footnotesize")
