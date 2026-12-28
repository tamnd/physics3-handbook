"""M3, Chapter 6, second half: the numbers shared by the figures of Zero frequencies, Stable and unstable balances
and the Wilberforce lab.

The cart and pendulum of ex:sml-cart, the turning hoop of ex:sml-hoop-runaway with its full motion (a Runge-Kutta
step of 0.1 ms), the period of swings at the fork, and the Wilberforce pendulum of ex:sml-wilberforce-detune with
the bob of the lab."""

import math

import numpy as np

G = 9.81

# ex:sml-cart: a cart of 0.50 kg, a bob of 0.20 kg on a rod of 0.50 m, a flick of 0.20 m/s to the cart
MC, MB, L, V0 = 0.50, 0.20, 0.50, 0.20
W_CART = math.sqrt(G / L * (1 + MB / MC))
W_FIXED = math.sqrt(G / L)
V_DRIFT = MC * V0 / (MC + MB)
B1 = -MB * L / (MC + MB)                 # the move of the cart for one radian of swing (m)
THD0 = -V0 / L                           # the rate of the rod just after the flick (rad/s)
AMP = abs(THD0) / W_CART                 # the amplitude of the swing (rad)
E_ALL = 0.5 * MC * V0**2
E_DRIFT = 0.5 * (MC + MB) * V_DRIFT**2
V_SWING = abs(B1 * THD0)                 # the amplitude of the speed of the cart about the drift (m/s)
assert round(W_CART, 2) == 5.24 and round(W_FIXED, 2) == 4.43 and round(B1, 3) == -0.143
assert round(V_DRIFT, 3) == 0.143 and round(AMP, 4) == 0.0763 and round(math.degrees(AMP), 1) == 4.4
assert round(1e3 * E_ALL, 1) == 10.0 and round(1e3 * E_DRIFT, 2) == 7.14 and round(1e3 * (E_ALL - E_DRIFT), 2) == 2.86
assert round(V_DRIFT - V_SWING, 3) == 0.086 and round(V_DRIFT + V_SWING, 3) == 0.200
assert round(100 * V_SWING / W_CART, 2) == 1.09


def cart_speed(t):
    """The speed of the cart (m/s) at the times t (s) after the flick."""
    return V_DRIFT + V_SWING * np.cos(W_CART * np.asarray(t, dtype=float))


# ex:sml-hoop-runaway: a hoop of 0.12 m turning at 1.5 Omega_c, a bead let go 1.0 mm from the bottom
R = 0.12
WC = math.sqrt(G / R)
W = 1.5 * WC
GAM = math.sqrt(W**2 - WC**2)
TH0 = 0.001 / R
TH_B = math.acos((WC / W) ** 2)
W_B = W * math.sin(TH_B)
assert round(WC, 2) == 9.04 and round(W, 2) == 13.56 and round(GAM, 2) == 10.11 and round(GAM / WC, 3) == 1.118
assert round(1 / GAM, 3) == 0.099 and round(TH0, 4) == 0.0083
assert round(math.acosh(0.1 / TH0) / GAM, 3) == 0.314 and round(math.acosh(0.2 / TH0) / GAM, 3) == 0.383
assert round(math.degrees(TH_B), 1) == 63.6 and round(W_B, 2) == 12.15
assert round(2 * math.pi / W_B, 3) == 0.517 and round(2 * math.pi / WC, 3) == 0.695


def hoop_run(t_end, w=W, th0=TH0, dt=1e-4):
    """The full motion theta'' = (w^2 cos theta - WC^2) sin theta from rest at th0: times and angles (rad)."""
    def f(th, om):
        return om, (w * w * math.cos(th) - WC * WC) * math.sin(th)
    n = int(round(t_end / dt))
    ts, ths = np.empty(n + 1), np.empty(n + 1)
    th, om = th0, 0.0
    ts[0], ths[0] = 0.0, th
    for i in range(n):
        a1, b1 = f(th, om)
        a2, b2 = f(th + dt / 2 * a1, om + dt / 2 * b1)
        a3, b3 = f(th + dt / 2 * a2, om + dt / 2 * b2)
        a4, b4 = f(th + dt * a3, om + dt * b3)
        th += dt / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        om += dt / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
        ts[i + 1], ths[i + 1] = (i + 1) * dt, th
    return ts, ths


RUN_T, RUN_TH = hoop_run(3.0)
assert round(float(np.interp(0.383, RUN_T, RUN_TH)), 3) == 0.199
_peaks = [i for i in range(1, len(RUN_TH) - 1) if RUN_TH[i] >= RUN_TH[i - 1] and RUN_TH[i] > RUN_TH[i + 1]]
_lows = [i for i in range(1, len(RUN_TH) - 1) if RUN_TH[i] <= RUN_TH[i - 1] and RUN_TH[i] < RUN_TH[i + 1]]
PEAK_DEG = math.degrees(float(RUN_TH[_peaks[0]]))
LOW_DEG = math.degrees(float(RUN_TH[_lows[0]]))
assert round(PEAK_DEG) == 96

# the fork: the period at Omega = Omega_c for a swing of amplitude A, quartic and full
QUARTIC = 8 * 1.3110287771461      # 8 times the integral of 1/sqrt(1 - u^4) from 0 to 1
assert round(QUARTIC, 2) == 10.49
assert round(QUARTIC / (0.20 * WC), 2) == 5.80


def fork_period(amp, dt=5e-4):
    """The full period (s) at Omega = Omega_c of a swing of amplitude amp (rad): four times the time from rest
    at amp to the bottom, with the crossing found by a straight line between the last two steps."""
    def f(th, om):
        return om, WC * WC * (math.cos(th) - 1) * math.sin(th)
    th, om, t = amp, 0.0, 0.0
    while True:
        a1, b1 = f(th, om)
        a2, b2 = f(th + dt / 2 * a1, om + dt / 2 * b1)
        a3, b3 = f(th + dt / 2 * a2, om + dt / 2 * b2)
        a4, b4 = f(th + dt * a3, om + dt * b3)
        th2 = th + dt / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        om += dt / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
        if th2 <= 0:
            return 4 * (t + dt * th / (th - th2))
        th, t = th2, t + dt


assert round(fork_period(0.20), 2) == 5.82

# ex:sml-wilberforce-detune: m = 0.10 kg, k = 5.0 N/m, a beat of 20.0 s at the tuning
MW, KW, TB0 = 0.10, 5.0, 20.0
WZ = math.sqrt(KW / MW)


def beat(ratio, beta):
    """The beat period (s), the largest share of the energy in the turn, the smallest bounce (fraction of the first)
    and omega_+, omega_- for omega_theta = ratio * WZ and the coupling beta (s^-2)."""
    wb = WZ * WZ * (1 + ratio * ratio) / 2
    d = WZ * WZ * (1 - ratio * ratio) / 2
    s = math.sqrt(d * d + beta * beta)
    wp, wm = math.sqrt(wb + s), math.sqrt(wb - s)
    return 2 * math.pi / (wp - wm), beta * beta / (beta * beta + d * d), abs(d) / s, wp, wm


def _beta_from(tb):
    lo, hi = 1e-6, 10.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if math.sqrt(WZ * WZ + mid) - math.sqrt(WZ * WZ - mid) < 2 * math.pi / tb:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


BETA = _beta_from(TB0)
TB_DET, SHARE_DET, LOW_DET, WP_DET, WM_DET = beat(0.98, BETA)
assert round(WZ, 3) == 7.071 and round(BETA, 2) == 2.22
assert round(TB_DET, 1) == 18.1 and round(SHARE_DET, 2) == 0.83 and round(LOW_DET, 2) == 0.41
assert round(WP_DET, 3) == 7.172 and round(WM_DET, 3) == 6.825


def half_share():
    """The two ratios omega_theta/omega_z where the share is one half, Delta = beta."""
    return math.sqrt(1 - 2 * BETA / WZ**2), math.sqrt(1 + 2 * BETA / WZ**2)


HALF_LO, HALF_HI = half_share()
assert 0.045 < 1 - HALF_LO < 0.046 and 0.043 < HALF_HI - 1 < 0.044   # about 4.4 percent either way


def bounce_size(t, ratio):
    """The size of the bounce (fraction of the first one) at the times t, from a pure bounce at the start."""
    tb, share, low, wp, wm = beat(ratio, BETA)
    s2 = share     # sin^2 of twice the angle of the shapes
    c4s4 = 1 - s2 / 2
    return np.sqrt(np.maximum(c4s4 + (s2 / 2) * np.cos((wp - wm) * np.asarray(t, dtype=float)), 0.0))


assert abs(float(bounce_size(TB0 / 2, 1.0))) < 1e-6
assert round(float(bounce_size(TB_DET / 2, 0.98)), 2) == 0.41

# the bob of the lab: a coil 20 mm across, so k_theta = 0.325 D^2 k for steel (E/G = 2.6); a steel bob of 85 g and
# 16 mm across; an M4 rod of 10 cm and 7.8 g; a locked pair of M4 nuts (2 x 0.8 g, 6.4 mm long) on each side
D_COIL = 0.020
K_TH = 0.325 * D_COIL**2 * KW
I_BOB = 0.5 * 0.085 * 0.008**2
I_ROD = 7.8e-3 * 0.10**2 / 12
I0 = I_BOB + I_ROD
M_NUT = 2 * 0.8e-3                          # the mass of one locked pair
R_IN, R_END = 0.008 + 0.0032, 0.050 - 0.0032  # the centre of a pair wound in, and at the end of the rod
R_TUNE = math.sqrt((K_TH / WZ**2 - I0) / (2 * M_NUT))
R_98 = math.sqrt((K_TH / (0.98 * WZ) ** 2 - I0) / (2 * M_NUT))
TH_MAX = math.sqrt(2 * 0.5 * KW * 0.03**2 / K_TH)
W_IN = math.sqrt(K_TH / (I0 + 2 * M_NUT * R_IN**2))
D_IN = (WZ**2 - W_IN**2) / 2
assert round(K_TH, 6) == 6.5e-4 and round(I0, 7) == 9.2e-6 and round(K_TH / WZ**2, 7) == 1.3e-5
assert round(100 * R_TUNE, 2) == 3.44 and round(1000 * (R_98 - R_TUNE), 1) == 2.4
assert R_IN + 0.01 < R_TUNE < R_END - 0.01
assert round(W_IN / WZ, 2) == 1.16 and round(abs(D_IN) / BETA, 1) == 4.0
assert round(BETA**2 / (BETA**2 + D_IN**2), 2) == 0.06
assert round(TH_MAX, 2) == 2.63 and round(math.degrees(TH_MAX)) == 151 and round(4e-4 / (K_TH / WZ**2)) == 31


def inv_w2(r2_cm2):
    """1/omega_theta^2 (s^2) for both pairs of nuts at r, with r^2 in cm^2."""
    return (I0 + 2 * M_NUT * np.asarray(r2_cm2, dtype=float) * 1e-4) / K_TH
