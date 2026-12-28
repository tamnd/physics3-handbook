"""M3, Chapter 3, part 2: the shared numbers of the figures of sections 5 to 7 and of their exercises.

The chain of @ex:act-chain: 1.0 m and 0.10 kg between nails 0.80 m apart at one height. The throw seen by a cyclist
of @ex:act-cyclist: the throw of _m3_03 in the frame x' = x - v_x t. The grid of @ex:act-grid-throw: a ball of
0.15 kg thrown straight up and caught after T = 1.0 s, in N = 10 steps. The two rules of @ex:act-two-rules: an
oscillator of 1.0 kg and a period of 2.0 s let go at 0.10 m, in steps of 0.02 s for 10 s. The lab of
@sec:act-thrown-ball-lab: simulated readings, not a measurement, of a tennis ball of 58 g thrown at (3.0, 4.0) m/s
with the drag of the air, filmed at 240 frames a second and tracked with a scatter of 1.0 mm (seeded). The asserts
check the numbers of the text.
"""

from __future__ import annotations

import math

import numpy as np

import _m3_03 as k

G = k.G

# the chain of @ex:act-chain
CHAIN_L = 1.0                 # m, its length
CHAIN_M = 0.10                # kg, its mass
CHAIN_S = 0.40                # m, half the distance between the nails


def chain_b(length=CHAIN_L, half=CHAIN_S):
    """The scale b of the catenary y = b cosh(x/b) of the given length between nails 2 half apart: 2 b sinh(half/b)
    = length, by bisection."""
    lo, hi = 1e-3, 100.0
    for _ in range(200):
        b = 0.5 * (lo + hi)
        lo, hi = (b, hi) if 2 * b * math.sinh(half / b) > length else (lo, b)
    return 0.5 * (lo + hi)


def parabola_c(length=CHAIN_L, half=CHAIN_S, n=4000):
    """The c of the parabola y = c x^2 of the given length between nails 2 half apart."""
    def plen(c):
        x = (np.arange(n) + 0.5) * half / n
        return 2 * float(np.sum(np.sqrt(1 + (2 * c * x) ** 2))) * half / n
    lo, hi = 0.0, 50.0
    for _ in range(100):
        c = 0.5 * (lo + hi)
        lo, hi = (lo, c) if plen(c) > length else (c, hi)
    return 0.5 * (lo + hi)


def chain_energy(y, dy, half=CHAIN_S, n=4000):
    """The potential energy mu g int y ds of a chain of the curve y(x) with slope dy(x), from -half to half, in J."""
    x = -half + (np.arange(n) + 0.5) * 2 * half / n
    mu = CHAIN_M / CHAIN_L
    return mu * G * float(np.sum(y(x) * np.sqrt(1 + dy(x) ** 2))) * 2 * half / n


B = chain_b()
SAG = B * (math.cosh(CHAIN_S / B) - 1)
C = parabola_c()
MU = CHAIN_M / CHAIN_L
F_LOW = MU * G * B                              # N, the tension at the lowest point
F_NAIL = MU * G * B * math.cosh(CHAIN_S / B)    # N, the tension at a nail
LEVEL = B * math.cosh(CHAIN_S / B)              # m, the level of zero tension below the nails
U_CAT = chain_energy(lambda x: B * np.cosh(x / B) - LEVEL, lambda x: np.sinh(x / B))
U_PAR = chain_energy(lambda x: C * x * x - C * CHAIN_S ** 2, lambda x: 2 * C * x)
assert abs(B - 0.338) < 1e-3 and abs(SAG - 0.265) < 1e-3 and abs(C * CHAIN_S ** 2 - 0.270) < 1e-3
assert abs(F_LOW - 0.332) < 1e-3 and abs(F_NAIL - 0.592) < 1e-3 and abs(LEVEL - 0.604) < 1e-3
assert abs(MU * G * B * math.sinh(CHAIN_S / B) - 0.4905) < 1e-6
assert abs((U_PAR - U_CAT) * 1000 - 0.14) < 0.005

# the throw seen by the cyclist of @ex:act-cyclist: S'(a) = S(a) - (1/2) m v_x^2 T
SHIFT = 0.5 * k.M * k.VX ** 2 * k.T


def action_cyclist(a):
    """The action of the path z_a in the frame of the cyclist, with her Lagrangian, in J s."""
    return k.action(a) - SHIFT


assert abs(SHIFT - 1.20) < 1e-9 and abs(action_cyclist(1) + 0.601) < 1e-3

# the grid of @ex:act-grid-throw
N = 10
DT = k.T / N
TK = np.linspace(0, k.T, N + 1)
GRID = 0.5 * G * TK * (k.T - TK)                 # the stationary grid path, on the true parabola


def s_grid(q, dt=DT, m=k.M):
    """The discrete action of @eq:act-discrete-action for a ball in uniform gravity, in J s."""
    q = np.asarray(q, float)
    return float(np.sum(dt * (0.5 * m * (np.diff(q) / dt) ** 2 - 0.5 * m * G * (q[:-1] + q[1:]))))


def relax(sweeps, q=None):
    """The grid path after the given number of sweeps of relaxation from the straight path q = 0. Each move puts q_k
    where S_d is stationary with its neighbours held."""
    q = np.zeros(N + 1) if q is None else np.array(q, float)
    for _ in range(sweeps):
        for j in range(1, N):
            q[j] = 0.5 * (q[j - 1] + q[j + 1]) + 0.5 * G * DT ** 2
    return q


S_EXACT = -k.M * G ** 2 * k.T ** 3 / 24
LIFT = 0.20                                      # m, the lift of one point in @chk:act-numerical
_up = GRID.copy()
_up[5] += LIFT
assert np.allclose(np.diff(GRID, 2) / DT ** 2, -G)
assert abs(s_grid(GRID) + 0.5955) < 1e-4 and abs(S_EXACT + 0.6015) < 1e-4
assert abs(s_grid(GRID) - S_EXACT - k.M * G ** 2 * k.T * DT ** 2 / 24) < 1e-12
assert abs(s_grid(_up) - s_grid(GRID) - k.M * LIFT ** 2 / DT) < 1e-12 and abs(k.M * LIFT ** 2 / DT - 0.060) < 1e-12
assert abs(relax(20)[5] - 1.051) < 1e-3 and np.abs(relax(50) - GRID).max() < 0.009
assert np.abs(relax(100) - GRID).max() < 1e-4


def relax_osc(tt, sweeps, x_end=0.10, dt=0.1, w0=k.W0):
    """Relaxation of the grid path of the oscillator of @ex:act-oscillator from x = 0 at t = 0 to x_end at tt."""
    n = int(round(tt / dt))
    q = np.zeros(n + 1)
    q[-1] = x_end
    for _ in range(sweeps):
        for j in range(1, n):
            q[j] = (q[j - 1] + q[j + 1]) / (2 - (w0 * dt) ** 2)
    return q


assert abs(relax_osc(0.8, 200).max() - 0.1726) < 1e-3 and relax_osc(1.2, 100).max() > 2.9

# the two rules of @ex:act-two-rules
OSC_X0 = 0.10                 # m, the release
OSC_H = 0.02                  # s, the step
OSC_TEND = 10.0               # s, the run


def euler(h=OSC_H, tend=OSC_TEND, w0=k.W0, x0=OSC_X0):
    """Times and E/E0 of the Euler rule for the oscillator."""
    n = int(round(tend / h))
    x, v, out = x0, 0.0, [1.0]
    for _ in range(n):
        x, v = x + h * v, v - h * w0 ** 2 * x
        out.append((v * v + w0 ** 2 * x * x) / (w0 ** 2 * x0 ** 2))
    return np.arange(n + 1) * h, np.array(out)


def leapfrog(h=OSC_H, tend=OSC_TEND, w0=k.W0, x0=OSC_X0):
    """Times, places and E/E0 of the leapfrog rule @eq:act-leapfrog for the oscillator, from rest at x0. The second
    point is x0 (1 - (w0 h)^2/2); the speed at step k is (x_{k+1} - x_{k-1})/(2h)."""
    n = int(round(tend / h))
    x = [x0, x0 * (1 - 0.5 * (w0 * h) ** 2)]
    for _ in range(n):
        x.append(2 * x[-1] - x[-2] - h * h * w0 ** 2 * x[-1])
    x = np.array(x)
    v = np.empty(n + 1)
    v[0] = 0.0
    v[1:] = (x[2:n + 2] - x[0:n]) / (2 * h)
    e = (v * v + w0 ** 2 * x[:n + 1] ** 2) / (w0 ** 2 * x0 ** 2)
    return np.arange(n + 1) * h, x[:n + 1], e


def leapfrog_period(h, w0=k.W0):
    """The period of the leapfrog rule, from sin(Omega h/2) = w0 h/2."""
    return 2 * math.pi / (2 / h * math.asin(w0 * h / 2))


_, _EE = euler()
_, _, _EL = leapfrog()
assert abs(_EE[-1] - 7.17) < 0.01 and abs(_EE[-1] - (1 + (k.W0 * OSC_H) ** 2) ** 500) < 1e-9
assert _EL.min() > 0.9990 and _EL.max() < 1.0 + 1e-12
assert abs(leapfrog_period(0.02) - 1.99967) < 1e-5 and abs(leapfrog_period(0.5) - 1.739) < 1e-3

# the lab of @sec:act-thrown-ball-lab: simulated readings, not a measurement
LAB_M = 0.058                 # kg, a tennis ball
LAB_D = 0.067                 # m, its diameter
LAB_CD = 0.55                 # its drag coefficient
LAB_RHO = 1.20                # kg/m^3, air
LAB_V = (3.0, 4.0)            # m/s, the speed at the first tracked frame
FPS = 240
EVERY = 4                     # the readings use every fourth frame
LAB_N = 192                   # frames from the first tracked frame to the last
LAB_T = LAB_N / FPS           # s
SIGMA = 0.0010                # m, the scatter of a tracked mark
EPS = (-0.10, -0.05, -0.02, 0.0, 0.02, 0.05, 0.10)


def lab_path(drag=True):
    """The places (x, z) of the ball at every frame, 0 to LAB_N, by RK4 with ten steps to a frame."""
    kd = 0.5 * LAB_RHO * LAB_CD * math.pi * (LAB_D / 2) ** 2 / LAB_M if drag else 0.0

    def f(s):
        v = math.hypot(s[2], s[3])
        return np.array([s[2], s[3], -kd * v * s[2], -G - kd * v * s[3]])
    s, h, out = np.array([0.0, 0.0, *LAB_V]), 1 / (10 * FPS), []
    for i in range(10 * LAB_N + 1):
        if i % 10 == 0:
            out.append(s[:2].copy())
        a = f(s)
        b = f(s + h / 2 * a)
        c = f(s + h / 2 * b)
        d = f(s + h * c)
        s = s + h / 6 * (a + 2 * b + 2 * c + d)
    return np.array(out)


def lab_action(p, eps=0.0, every=EVERY, m=LAB_M):
    """The action of the tracked path p (every frame) bent by eps sin(pi t/T), from every `every`-th frame, with
    the rule of @eq:act-discrete-action in two dimensions, in J s."""
    q = p[::every]
    n = len(q) - 1
    dt = every / FPS
    z = q[:, 1] + eps * np.sin(math.pi * np.arange(n + 1) / n)
    v2 = (np.diff(q[:, 0]) ** 2 + np.diff(z) ** 2) / dt ** 2
    return float(np.sum(dt * (0.5 * m * v2 - 0.5 * m * G * (z[:-1] + z[1:]))))


def bottom(p, every=EVERY):
    """The bend eps* of the lowest action, from the exact quadratic S(eps) = S0 + b eps + c eps^2, in m."""
    s0, sp, sm = lab_action(p, 0, every), lab_action(p, 0.1, every), lab_action(p, -0.1, every)
    c = (sp + sm - 2 * s0) / (2 * 0.01)
    b = (sp - sm) / 0.2
    return -b / (2 * c), c


CLEAN = lab_path()
RNG = np.random.default_rng(2027)
TRACK = CLEAN + RNG.normal(0, SIGMA, CLEAN.shape)
S0 = lab_action(TRACK)
READ = [lab_action(TRACK, e) - S0 for e in EPS]
MODEL = [math.pi ** 2 * LAB_M * e ** 2 / (4 * LAB_T) for e in EPS]
EPS_STAR, CURV = bottom(TRACK)
EPS_DRAG, _ = bottom(CLEAN)
# the scatter of eps* from the scatter of the marks: b is linear in the heights, so sd(b) = SIGMA |w|
_w = np.array([(lab_action(np.column_stack([CLEAN[:, 0], CLEAN[:, 1] + SIGMA * (np.arange(LAB_N + 1) == i)]), 0.1)
                - lab_action(np.column_stack([CLEAN[:, 0], CLEAN[:, 1] + SIGMA * (np.arange(LAB_N + 1) == i)]), -0.1))
               for i in range(0, LAB_N + 1, EVERY)]) / 0.2
EPS_SD = float(np.sqrt(np.sum((_w - (lab_action(CLEAN, 0.1) - lab_action(CLEAN, -0.1)) / 0.2) ** 2))) / (2 * CURV)
# the error bars of the readings: S(eps) - S0 = b eps + c eps^2, with sd(b) as above
READ_SD = [2 * CURV * EPS_SD * abs(e) for e in EPS]
BIAS_ALL = lab_action(TRACK, every=1) - lab_action(CLEAN, every=1)
BIAS_4 = S0 - lab_action(CLEAN)
assert abs(LAB_T - 0.800) < 1e-12 and abs(CURV - 0.1788) < 1e-4
assert abs(math.pi ** 2 * LAB_M / (4 * LAB_T) - 0.1789) < 1e-4
assert abs(EPS_DRAG + 0.00024) < 2e-5
assert abs(EPS_SD - 0.0009) < 1e-4
assert abs(S0 - 0.0731) < 1e-4 and abs(lab_action(CLEAN) - 0.07247) < 1e-5
assert [round(r * 1000, 3) for r in READ] == [1.775, 0.44, 0.069, 0.0, 0.074, 0.454, 1.802]
assert abs(EPS_STAR + 0.00037) < 1e-5 and abs(BIAS_ALL - 0.0058) < 1e-4 and abs(BIAS_4 - 0.0006) < 1e-4
assert abs(CLEAN[-1, 0] - 2.33) < 0.005 and abs(CLEAN[:, 1].max() - 0.797) < 1e-3

# a length scale wrong by a tenth: the tracked heights are 0.9 of the true ones, as if g were 0.9 g
SCALE_SHIFT = 4 * LAB_T ** 2 * 0.1 * G / math.pi ** 3
assert abs(SCALE_SHIFT - 0.081) < 1e-3
