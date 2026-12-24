"""R1, Chapter 2, fig:pst-light-clock and ex:pst-light-clock. A light clock with mirrors 0.15 m apart in two frames.

(a) Its own frame: the light goes up and down, and one tick takes T0 = 2L/c = 1.0 ns (eq:pst-tick-rest).
(b) The frame of the platform, where the clock moves to the right at 0.6c. It is drawn at the start of a tick, at
half a tick and at the end of the tick, 0.1125 m and 0.225 m further on. The light runs along two slanted sides of
0.1875 m each, and the tick takes T = 1.25 ns (eq:pst-tick-moving, _r1_02).
"""

from _r1_02 import BETA, C, L_CLOCK, T0, T_MOV

from phb.figlib import FULL, figure, style

S = 6.0                           # drawing units per metre
W = 0.07                          # half the width of a mirror, in metres
HALF = BETA * C * T_MOV / 2       # m, the shift of the clock in half a tick
SIDE = C * T_MOV / 2              # m, one slanted side
assert round(HALF, 4) == 0.1125 and round(SIDE, 4) == 0.1875
assert abs(SIDE ** 2 - L_CLOCK ** 2 - HALF ** 2) < 1e-12
assert round(T0 * 1e9, 1) == 1.0 and round(T_MOV * 1e9, 2) == 1.25

ALT = ("Two panels side by side. In the first, a light clock at rest: two short horizontal mirrors, "
       "one 0.15 metres above the other, and a pulse of light that goes straight up and straight down between them, "
       "with one tick T0 equal to 1.0 nanoseconds. In the second, the same clock moves to the right at 0.6 c and is "
       "drawn three times, at the start of a tick, at half a tick and at the end. The light leaves the lower mirror, "
       "runs up a slanted line to the upper mirror 0.1125 metres further on, and down another slanted line to the "
       "lower mirror 0.225 metres from the start. Each slanted side is labelled c T over 2, the height L, and each "
       "half of the base v T over 2. The tick T is 1.25 nanoseconds.")


def mirrors(c, x, faint=False):
    """The two mirrors of the clock with their middle at x (m)."""
    col = "mutedtext" if faint else "ink"
    wid = style.CONSTR if faint else 2.2
    for y in (0.0, L_CLOCK):
        c.segment((S * (x - W), S * y), (S * (x + W), S * y), color=col, width=wid)


@figure("r1-02-light-clock", size=(FULL, 1.9), panels=2, cols=2, alt=ALT)
def light_clock(a, b):
    # (a) at rest: the light goes up beside the middle and comes down beside it
    mirrors(a, 0.0)
    a.arrow((S * -0.012, 0.0), (S * -0.012, S * L_CLOCK), color="accent", width=style.VECTOR)
    a.arrow((S * 0.012, S * L_CLOCK), (S * 0.012, 0.0), color="accent", width=style.VECTOR)
    a.label((S * 0.03, S * L_CLOCK / 2), r"L = 0.15\ \mathrm{m}", pos="right")
    a.text((S * W, S * L_CLOCK), "mirror", pos="right", gap=4)
    a.label((0.0, 0.0), r"T_0 = 1.0\ \mathrm{ns}", pos="below", gap=8)
    a.caption = "in its own frame"
    # (b) on the platform: three places of the clock, and the slanted path of the light
    for k, x in enumerate((0.0, HALF, 2 * HALF)):
        mirrors(b, x, faint=(k != 1))
    b.arrow((0.0, 0.0), (S * HALF, S * L_CLOCK), color="accent", width=style.VECTOR)
    b.arrow((S * HALF, S * L_CLOCK), (S * 2 * HALF, 0.0), color="accent", width=style.VECTOR)
    b.segment((S * HALF, 0.0), (S * HALF, S * L_CLOCK), color="muted", width=style.CONSTR, dash="dashed")
    b.label((S * HALF, S * L_CLOCK / 2), r"L", pos="right", gap=3)
    b.label((S * HALF / 2, S * L_CLOCK / 2), r"cT/2", pos="above left", gap=2)
    b.label((S * 1.5 * HALF, S * L_CLOCK / 2), r"cT/2", pos="above right", gap=2)
    for x in (HALF / 2, 1.5 * HALF):
        b.label((S * x, 0.0), r"vT/2", pos="below", gap=5)
    b.arrow((S * 0.02, S * (L_CLOCK + 0.05)), (S * 0.12, S * (L_CLOCK + 0.05)), color="ink", width=style.VECTOR)
    b.label((S * 0.12, S * (L_CLOCK + 0.05)), r"0.6c", pos="right")
    b.label((S * HALF, 0.0), r"T = 1.25\ \mathrm{ns}", pos="below", gap=22)
    b.caption = "on the platform"
