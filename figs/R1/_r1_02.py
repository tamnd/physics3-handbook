"""R1, Chapter 2: the numbers that several figures of the chapter share.

- The speed of light c (exact).
- The coach of fig:pst-opening and fig:pst-coach: 24 m long on the platform, at 0.6c. The light from the lamp at its
  middle reaches the rear door at (L/2)/(c + v) = 25.0 ns and the front door at (L/2)/(c - v) = 100.1 ns
  (eq:pst-arrivals), and both doors at (L/2)/c = 40.0 ns in the frame of the coach.
- The two clocks of fig:pst-sync: 3.0 km apart, so 10.0 us of light each way, and B starts 4.0 us ahead of A. A sends
  at t1 = 0, B reads t2 = 14.0 us, A gets the flash back at t4 = 20.0 us, and the offset is
  delta = t2 - (t1 + t4)/2 = 4.0 us (eq:pst-offset).
- The lag Lv/c^2 of eq:pst-lag: a train of 200 m at 300 km/h has 0.185 ps.
- The light clock of fig:pst-light-clock and ex:pst-light-clock: mirrors 0.15 m apart, a tick of 2L/c = 1.0 ns at
  rest (eq:pst-tick-rest), and gamma 2L/c = 1.25 ns at 0.6c (eq:pst-tick-moving, eq:pst-gamma).
- The lab of fig:pst-lab-setup and fig:pst-lab-offsets: counts of 8 ns, 50 m of cable at 0.66c, about 252 ns or
  31.5 counts one way (ex:pst-lab-offset), and 5 ns over the short cable of 1 m.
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


def gamma(beta: float) -> float:
    """The Lorentz factor 1/sqrt(1 - beta^2) (eq:pst-gamma)."""
    return 1.0 / (1.0 - beta * beta) ** 0.5


def gamma_m1(beta: float) -> float:
    """gamma - 1, written so that it keeps its digits at small beta."""
    r = (1.0 - beta * beta) ** 0.5
    return beta * beta / (r * (1.0 + r))


# the light clock
L_CLOCK = 0.15                    # m, between the mirrors
T0 = 2 * L_CLOCK / C              # s, the tick at rest
T_MOV = gamma(BETA) * T0          # s, the tick at 0.6c on the platform
assert round(T0 * 1e9, 4) == 1.0007 and round(T_MOV * 1e9, 4) == 1.2509
assert round(BETA * C * T_MOV, 4) == 0.225 and round(C * T_MOV / 2, 4) == 0.1875

# the lab
COUNT = 8e-9                      # s, one count at 125 MHz
D_LONG = 50 / (0.66 * C)          # s, 50 m of RG-58
D_SHORT = 1 / (0.66 * C)          # s, the short cable
assert round(D_LONG * 1e9) == 253 and round(D_SHORT * 1e9) == 5
