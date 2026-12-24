"""F5, Chapter 1, Go for physicists: the numbers of the chapter and the helpers of its figures.

The functions repeat the Go code of examples/F5/fall step for step, in float64, so that the figures draw what the
programs compute. The asserts at the end check the values that the text prints.
"""
import math

G = 9.80665          # m/s², the standard acceleration of free fall
H = 20.0             # m, the drop of the chapter


def fall_time(h, g=G):
    """The exact time of a drop from rest through h."""
    return math.sqrt(2 * h / g)


def impact_speed(h, g=G):
    """The exact speed at the ground after a drop from rest through h."""
    return math.sqrt(2 * g * h)


def land(h, g, dt):
    """The landing time of the Euler steps, as Land in fall.go: the old velocity moves the ball, and the landing is
    where the last straight piece crosses y = 0."""
    if h <= 0:
        return 0.0
    t, y, v = 0.0, h, 0.0
    while True:
        nxt = y + v * dt
        if nxt <= 0:
            return t - y / v
        t, y, v = t + dt, nxt, v - g * dt


def path(h, g, dt):
    """The Euler states (t, y, v) from the drop to the first state at or below the ground, as Path in fall.go."""
    s = [(0.0, h, 0.0)]
    while s[-1][1] > 0:
        t, y, v = s[-1]
        s.append((t + dt, y + v * dt, v - g * dt))
    return s


T20 = fall_time(H)
V20 = impact_speed(H)
LAND01 = land(H, G, 0.1)
LAND025 = land(H, G, 0.25)
PATH01 = path(H, G, 0.1)

# the convergence runs of TestOrder: dt = 0.1 s and six halvings
STEPS = [0.1 / 2 ** k for k in range(7)]
ERRS = [land(H, G, dt) - T20 for dt in STEPS]
RATIOS = [ERRS[k] / ERRS[k + 1] for k in range(6)]

# the cases of TestLandTable: name, h in m, dt in s
CASES = [("table", 0.8, 0.001), ("window", 5.0, 0.01), ("tower", 56.0, 0.01), ("long step", 20.0, 0.1)]
CASE_FRAC = [(land(h, G, dt) - fall_time(h)) / dt for _, h, dt in CASES]

NS_PER_LBFS = 0.45359237 * 9.80665   # N s in one lbf s, exact by definition

assert f"{T20:.6f}" == "2.019620" and f"{V20:.6f}" == "19.805706"
assert f"{LAND01:.6f}" == "2.069716" and f"{LAND01 - T20:.6f}" == "0.050096"
assert f"{LAND025:.3f}" == "2.145" and f"{LAND025 - T20:.3f}" == "0.125"
assert len(PATH01) == 22 and f"{PATH01[20][1]:.6f}" == "1.367365" and f"{PATH01[21][1]:.6f}" == "-0.593965"
assert f"{min(RATIOS):.3f}" == "1.996" and f"{max(RATIOS):.3f}" == "2.007"
assert f"{ERRS[0]:.4f}" == "0.0501" and f"{ERRS[-1]:.5f}" == "0.00078"
assert [f"{r:.3f}" for r in CASE_FRAC] == ["0.500", "0.500", "0.500", "0.501"]
assert f"{NS_PER_LBFS:.3f}" == "4.448" and f"{1 / NS_PER_LBFS:.3f}" == "0.225"
for dt, e in zip(STEPS, ERRS):
    assert dt / 2 <= e <= dt / 2 + dt * dt / (8 * T20)
