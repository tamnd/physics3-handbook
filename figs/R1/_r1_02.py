"""R1, Chapter 2: the numbers that several figures of the chapter share.

- The speed of light c (exact).
- The coach of fig:pst-opening and fig:pst-coach: 24 m long on the platform, at 0.6c. The light from the lamp at its
  middle reaches the rear door at (L/2)/(c + v) = 25.0 ns and the front door at (L/2)/(c - v) = 100.1 ns
  (eq:pst-arrivals), and both doors at (L/2)/c = 40.0 ns in the frame of the coach.
- The two clocks of fig:pst-sync: 3.0 km apart, so 10.0 us of light each way, and B starts 4.0 us ahead of A. A sends
  at t1 = 0, B reads t2 = 14.0 us, A gets the flash back at t4 = 20.0 us, and the offset is
  delta = t2 - (t1 + t4)/2 = 4.0 us (eq:pst-offset).
- The lag Lv/c^2 of eq:pst-lag: a train of 200 m at 300 km/h has 0.185 ps.
"""

C = 299792458.0                   # m/s, exact

# the coach
L_COACH = 24.0                    # m, on the platform
BETA = 0.6


def arrivals(L: float, beta: float) -> tuple[float, float]:
    """The times in seconds at which the light of the lamp reaches the rear and the front door, in the frame of the
    platform, for a coach of length L on the platform at the speed beta c (eq:pst-arrivals)."""
    return (L / 2) / (C * (1 + beta)), (L / 2) / (C * (1 - beta))


T_R, T_F = arrivals(L_COACH, BETA)
assert round(T_R * 1e9, 1) == 25.0 and round(T_F * 1e9, 1) == 100.1
assert round((T_F - T_R) * 1e9, 1) == 75.1
assert round(L_COACH / 2 / C * 1e9, 1) == 40.0

# the clocks of Einstein's rule
D_SYNC = 3.0e3                    # m
AHEAD = 4.0e-6                    # s, how far B starts ahead of A
T_ONE = D_SYNC / C                # s, one way
assert round(T_ONE * 1e6, 1) == 10.0
T1 = 0.0
T2 = T1 + 10.0e-6 + AHEAD         # the reading of B, with the rounded 10.0 us of the text
T4 = T1 + 20.0e-6
DELTA = T2 - (T1 + T4) / 2
assert round(T2 * 1e6, 1) == 14.0 and round(DELTA * 1e6, 1) == 4.0


def lag(L: float, v: float) -> float:
    """The lag Lv/c^2 in seconds of the front clock behind the rear clock (eq:pst-lag)."""
    return L * v / C ** 2


V_TRAIN = 300 / 3.6               # m/s
assert round(V_TRAIN, 1) == 83.3
assert round(lag(200.0, V_TRAIN) * 1e12, 3) == 0.185
