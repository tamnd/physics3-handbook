"""R1, Chapter 6: the numbers of the trip that the diagrams of the chapter share.

The star rests in the frame S of the Earth at D = 4 light years. The traveller leaves at the origin at 0.8c
(gamma = 5/3), turns at once at the event (4, 5) and is back at the meeting (0, 10), in light years and years. Each leg
has the proper time 3 years, so a year of the traveller is the step (4/3, 5/3) on the way out and (-4/3, 5/3) on the
way back. The lines of one time of the outbound frame reach x = 0 at 0.6 k for the traveller's year k up to 3; those
of the inbound frame at 8.2 + 0.6 (k - 3) for k from 3 to 6, a jump of 2 beta D = 6.4 years at the turn
(der:twn-jump). In the frame of the outbound leg the meeting is at x' = -13.33, ct' = 16.67, and the traveller chases
the Earth at 0.97561c (gamma = 4.556) after the turn.
"""

import math

from _r1_02 import gamma

from _r1_05 import boost

D, BETA = 4.0, 0.8
G = gamma(BETA)
CT_TURN = D / BETA
CT_MEET = 2 * CT_TURN
TAU_LEG = CT_TURN / G
assert abs(CT_TURN - 5) < 1e-12 and abs(CT_MEET - 10) < 1e-12 and abs(TAU_LEG - 3) < 1e-12


def traveller(k: float) -> tuple[float, float]:
    """The event (x, ct) in S at which the clock of the traveller reads k years, for k from 0 to 6."""
    if k <= TAU_LEG:
        return BETA * G * k, G * k
    return D - BETA * G * (k - TAU_LEG), CT_TURN + G * (k - TAU_LEG)


def home_now(k: float) -> float:
    """The reading at home that the traveller calls now at the year k: the time at which the line of one time of the
    frame of the leg through traveller(k) reaches x = 0."""
    x, ct = traveller(k)
    return ct - BETA * x if k < TAU_LEG else ct + BETA * x


assert max(abs(traveller(k)[0] - p[0]) + abs(traveller(k)[1] - p[1])
           for k, p in ((3, (4, 5)), (6, (0, 10)), (1, (4 / 3, 5 / 3)))) < 1e-12
assert [round(home_now(k), 1) for k in (1, 2, 2.999999)] == [0.6, 1.2, 1.8]
assert [round(home_now(k), 1) for k in (3, 4, 5, 6)] == [8.2, 8.8, 9.4, 10.0]
assert abs((CT_TURN + BETA * D) - (CT_TURN - BETA * D) - 2 * BETA * D) < 1e-12 and abs(2 * BETA * D - 6.4) < 1e-12

# the frame of the outbound leg
XP_MEET, CTP_MEET = boost(BETA, 0.0, CT_MEET)
XP_TURN, CTP_TURN = boost(BETA, D, CT_TURN)
W = (-BETA - BETA) / (1 + BETA * BETA)
GW = gamma(W)
assert abs(XP_TURN) < 1e-12 and abs(CTP_TURN - 3) < 1e-12
assert round(XP_MEET, 2) == -13.33 and round(CTP_MEET, 2) == 16.67
assert round(W, 5) == -0.97561 and round(GW, 3) == 4.556
assert abs(CTP_TURN + (CTP_MEET - CTP_TURN) / GW - 6) < 1e-9 and abs(CTP_MEET / G - 10) < 1e-9

# the probe of ex:twn-probe: the speed rises at a steady rate from 0 to 0.8c in T = 5 years
T_PROBE = 5.0


def probe_rate(t: float) -> float:
    """The rate d tau / dt of the clock of the probe at the time t of the Earth."""
    b = BETA * t / T_PROBE
    return math.sqrt(1 - b * b)


TAU_PROBE = T_PROBE / BETA * 0.5 * (BETA * math.sqrt(1 - BETA * BETA) + math.asin(BETA))
STEPS = [probe_rate(T_PROBE * (i + 0.5) / 4) for i in range(4)]
assert round(TAU_PROBE, 2) == 4.40 and round(sum(STEPS) * T_PROBE / 4, 2) == 4.41
