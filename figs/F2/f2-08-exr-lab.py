"""F2, Chapter 8, fig:cmb-exr-lab (exr:cmb-lab-result). The timeline of the mean simulated drop of the free-fall lab
(_f2_08), in ms. The upper line runs from 0 to 460 ms: the tap starts the clock at 0, and a shaded window at the end,
from 450 to 456 ms, is drawn again below, magnified. On the lower line the ball lands at LR_T = FF_TBAR - FF_DELAY,
451.4 ms, and its sound reaches the phone FF_DELAY = 2.9 ms later, at FF_TBAR = 454.3 ms, when the clock stops. The
asserts check the numbers of the caption.
"""

from _f2_08 import FF_DELAY, FF_TBAR, LR_T

from phb.figlib import figure, style, tint

LAND, STOP, LATE = 1000 * LR_T, 1000 * FF_TBAR, 1000 * FF_DELAY
assert abs(STOP - LAND - LATE) < 1e-9
assert (f"{LAND:.1f}", f"{LATE:.1f}", f"{STOP:.1f}") == ("451.4", "2.9", "454.3")
W0, W1 = 450.0, 456.0                 # the window drawn again below
L = 4.4                               # the length of both lines in the drawing
U = lambda t: L * t / 470             # noqa: E731  the upper line, 0 to 470 ms
V = lambda t: L * (t - 449) / 8       # noqa: E731  the lower line, 449 to 457 ms
Y1, Y2 = 1.2, 0.0

ALT = ("Two horizontal time lines in ms. The upper one runs from 0 to past 460, with ticks every 100. A dot at 0 is "
       "labelled tap, clock starts. A narrow shaded window from 450 to 456 sits at its right end, and two dashed lines "
       "run from its ends down to the lower line, which shows that window magnified, from 449 to 457, with ticks at "
       "every ms and numbers at 450 and 457. On it a dot at 451.4 is labelled ball lands, and a dot at 454.3 is "
       "labelled clock stops. An arrow from the first dot to the second is labelled sound, 2.9 ms.")


@figure("f2-08-exr-lab", size=(4.75, 2.0), alt=ALT)
def exr_lab(c):
    c.path([(0, Y1), (L + 0.15, Y1)], color="ink", width=style.AXIS, arrow="->")
    c.label((L + 0.15, Y1), r"t\ (\mathrm{ms})", pos="right", gap=3)
    for t in range(0, 500, 100):
        c.tick((U(t), Y1), (0, 1))
        c.label((U(t), Y1), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.polygon([(U(W0), Y1 - 0.06), (U(W1), Y1 - 0.06), (U(W1), Y1 + 0.06), (U(W0), Y1 + 0.06)], color="ink",
              width=style.CONSTR, fill=tint("muted", 0.5))
    c.point((0, Y1), color="accent")
    c.label((0, Y1), r"\text{tap, clock starts}", pos="above right", gap=3)
    for t in (W0, W1):
        c.segment((U(t), Y1 - 0.06), (V(t), Y2 + 0.06), color="muted", width=style.CONSTR, dash="dashed")
    c.path([(0, Y2), (L + 0.15, Y2)], color="ink", width=style.AXIS, arrow="->")
    for t in range(449, 458):
        c.tick((V(t), Y2), (0, 1))
    for t in (450, 457):
        c.label((V(t), Y2), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    c.arrow((V(LAND), Y2 + 0.1), (V(STOP), Y2 + 0.1), color="accent", width=style.VECTOR)
    c.label((V((LAND + STOP) / 2), Y2 + 0.1), rf"\text{{sound, }}{LATE:.1f}\ \mathrm{{ms}}", pos="above", gap=2,
            color="accent")
    for t, name in ((LAND, r"\text{ball lands}"), (STOP, r"\text{clock stops}")):
        c.point((V(t), Y2), color="ink")
        c.label((V(t), Y2), f"{t:.1f}", pos="below", gap=3)
        c.label((V(t), Y2), name, pos="below", gap=15)     # below the number, clear of the dashed zoom lines
