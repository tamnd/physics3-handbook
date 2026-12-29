"""E2, Chapter 6: the shared numbers and tools of the figures of Feedback and stability.

The circuit parts and the plots (Frame) come from the physics kit, phb.figlib.physics, the ground and the terminal
from the module of Chapter 1, the npn transistor from Chapter 4 and the op-amp and the MCP6002 from Chapter 5
[microchip2020mcp6002]. This module adds a pnp transistor, a microphone and a loudspeaker, and the models of the
chapter: the loop of a gain A and a fraction beta_f, the dead zone of a push-pull pair, the loop of the photodiode
amplifier of Chapter 5 with the capacitance of its diode [vishay2011bpw34], a loop of two poles and its phase margin,
the Wien bridge, the phase-shift ladder and the howl of a microphone near its speaker, so that every figure draws the
same numbers as the text computes.
"""

from __future__ import annotations

import cmath
import math

from _e2_05 import A_TYP, GBW, PART, SLEW

# ---------------------------------------------------------------------------------------------- the loop
A_EX, B_EX = 1e5, 0.01                       # the worked example of Section 1: A = 10^5, beta_f = 0.01


def closed(a: complex, beta: complex) -> complex:
    """The closed-loop gain a/(1 + a beta) of a loop with the forward gain a and the fraction beta fed back."""
    return a / (1 + a * beta)


def a_mcp(f: float) -> complex:
    """The open-loop gain of the MCP6002 at the frequency f (Hz): one pole, A_0/(1 + i f A_0/f_GBW)."""
    return A_TYP / (1 + 1j * f * A_TYP / GBW)


def crossing(loop, lo: float = 1e-6, hi: float = 1e9) -> float:
    """The frequency (Hz) where the size of loop(f) falls through 1, by halving on a log scale."""
    for _ in range(200):
        m = math.sqrt(lo * hi)
        if abs(loop(m)) > 1:
            lo = m
        else:
            hi = m
    return lo


def margin(loop) -> tuple[float, float]:
    """The crossing frequency f_x (Hz) and the phase margin (degrees), 180 plus the phase of loop at f_x."""
    fx = crossing(loop)
    return fx, 180 + math.degrees(cmath.phase(loop(fx)))


# ---------------------------------------------------------------------------------------------- crossover
V_BE = 0.6                                   # the drop of a conducting transistor of the push-pull pair (V)


def dead(u: float) -> float:
    """The output of a push-pull pair of emitter followers for the drive u (both about V_ref): nothing within V_BE."""
    return math.copysign(max(abs(u) - V_BE, 0.0), u)


def push_pull(f: float, amp: float, loop: bool, dt: float = 1e-9, periods: float = 2.0):
    """The output (t in s, y in V about V_ref) of the pair driven by an MCP6002 for a sine of amp at f. With the
    loop, the op-amp compares the input with the output of the pair: du/dt = 2 pi f_GBW (x - y), held to the slew
    rate. Without it, the op-amp is a follower and u = x. The last period is given back, with every 100th step."""
    u, pts = 0.0, []
    n = int(periods / f / dt)
    for k in range(n):
        t = k * dt
        x = amp * math.sin(2 * math.pi * f * t)
        if loop:
            u += max(-SLEW, min(SLEW, 2 * math.pi * GBW * (x - dead(u)))) * dt
        else:
            u = x
        if t >= (periods - 1) / f and k % 100 == 0:
            pts.append((t - (periods - 1) / f, dead(u)))
    return pts


# ---------------------------------------------------------------------------------------------- the photodiode loop
R_TIA, C_D = 1e6, 70e-12                     # the resistor of Chapter 5 and the BPW34 at 0 V (F)
C_FS = (0.0, 2e-12, 5e-12, 10e-12)           # the capacitors across R_f of fig:fbk-tia-ring
I_STEP = 1.5e-6                              # the step of light current of Chapter 5, dim lamplight (A)


def tia_beta(f: float, cf: float) -> complex:
    """The fraction of the output that reaches the inverting input: the divider of R_f || C_f and C_d."""
    s = 2j * math.pi * f
    return (1 + s * R_TIA * cf) / (1 + s * R_TIA * (cf + C_D))


def tia_loop(f: float, cf: float) -> complex:
    return a_mcp(f) * tia_beta(f, cf)


def tia_step(cf: float, t_end: float = 300e-6, dt: float = 2e-9, every: int = 25):
    """The output (t in us, v in V above the reference) after the light current steps to I_STEP at t = 0. The op-amp
    is an integrator of gain 2 pi f_GBW with the leak of A_0; the inverting node carries C_d, and R_f || C_f joins it
    to the output."""
    w, vo, v, pts = 2 * math.pi * GBW, 0.0, 0.0, [(0.0, 0.0)]
    for k in range(1, int(t_end / dt) + 1):
        dvo = -w * v - vo * w / A_TYP
        dv = (cf * dvo - I_STEP + (vo - v) / R_TIA) / (cf + C_D)
        vo += dvo * dt
        v += dv * dt
        if k % every == 0:
            pts.append((k * dt * 1e6, vo))
    return pts


# ---------------------------------------------------------------------------------------------- two poles
def two_pole(x: float, f2: float) -> complex:
    """A loop of an integrator and one more pole, L = 1/(i x (1 + i x/f2)), with the frequency x and the pole f2 in
    units of the crossing of the integrator by itself."""
    return 1 / (1j * x * (1 + 1j * x / f2))


def pm_of_q(q: float) -> float:
    """The phase margin (degrees) of the loop two_pole whose closed loop L/(1 + L) has the quality factor q."""
    z = 1 / (2 * q)
    return math.degrees(math.atan(2 * z / math.sqrt(math.sqrt(1 + 4 * z ** 4) - 2 * z * z)))


def f2_of_pm(pm: float) -> float:
    """The second pole f2 (in units of the crossing of the integrator) that gives the phase margin pm."""
    lo, hi = 1e-4, 1e4
    for _ in range(200):
        m = math.sqrt(lo * hi)
        if margin(lambda x: two_pole(x, m))[1] < pm:
            lo = m
        else:
            hi = m
    return lo


def step_of_q(t: float, q: float) -> float:
    """The step response of the closed loop 1/(1 + s/w_u + s^2/(w_u w_2)), with w_n = 1, of quality factor q, at the
    time t in units of 1/w_n."""
    z = 1 / (2 * q)
    if abs(z - 1) < 1e-9:
        return 1 - (1 + t) * math.exp(-t)
    if z < 1:
        wd = math.sqrt(1 - z * z)
        return 1 - math.exp(-z * t) * (math.cos(wd * t) + z / wd * math.sin(wd * t))
    r = math.sqrt(z * z - 1)
    p1, p2 = -z + r, -z - r
    return 1 + (p2 * math.exp(p1 * t) - p1 * math.exp(p2 * t)) / (p1 - p2)


def overshoot(q: float) -> float:
    z = 1 / (2 * q)
    return math.exp(-math.pi * z / math.sqrt(1 - z * z)) if z < 1 else 0.0


# ---------------------------------------------------------------------------------------------- oscillators
R_OSC, C_OSC = 10e3, 10e-9                   # the parts of the Wien bridge and of the phase-shift oscillator
F_WIEN = 1 / (2 * math.pi * R_OSC * C_OSC)   # 1.59 kHz
F_PS = 1 / (2 * math.pi * math.sqrt(6) * R_OSC * C_OSC)   # 650 Hz


def wien_beta(f: float) -> complex:
    """The fraction of the output that the Wien network (R and C in series, then R || C) gives to the + input."""
    x = f / F_WIEN
    return 1 / (3 + 1j * (x - 1 / x))


def ladder(f: float) -> complex:
    """The output over the input of three sections of a series C and a shunt R, the last R into a virtual ground."""
    x = 1 / (2 * math.pi * f * R_OSC * C_OSC)
    return 1 / (1 - 5 * x * x - 1j * (6 * x - x ** 3))


# ---------------------------------------------------------------------------------------------- the howl
C_AIR = 343.0                                # the speed of sound in air at 20 degC (m/s)
F_SPK, Q_SPK = 2500.0, 1.5                   # the band of the microphone, the amplifier and the speaker
K_HOWL = 1.05                                # the loop gain at the peak of the band with the microphone at 1 m


def band(f: float) -> complex:
    return 1 / (1 + 1j * Q_SPK * (f / F_SPK - F_SPK / f))


def howl_loop(f: float, d: float, k: float = K_HOWL, sign: int = 1) -> complex:
    """The loop gain of a microphone at d metres from its speaker: the gain k at 1 m and the peak of the band, the
    level that falls as 1/d, and the delay d/c."""
    return sign * k / d * band(f) * cmath.exp(-2j * math.pi * f * d / C_AIR)


def allowed(d: float, sign: int = 1, f_hi: float = 6000.0, df: float = 0.05) -> list[float]:
    """The pitches (Hz) up to f_hi at which the phase once round the loop is a whole number of turns."""
    out, prev, n = [], None, int(f_hi / df)
    for k in range(1, n + 1):
        f = k * df
        ph = cmath.phase(howl_loop(f, d, 1.0, sign))
        if prev is not None and prev > 0 >= ph and prev - ph < 1:
            out.append(f - df * ph / (ph - prev))
        prev = ph
    return out


def winner(d: float, k: float = K_HOWL, sign: int = 1) -> tuple[float, float]:
    """The allowed pitch with the largest loop gain, and the size of the loop gain there."""
    f = max(allowed(d, sign), key=lambda g: abs(band(g)))
    return f, abs(howl_loop(f, d, k, sign))


# ---------------------------------------------------------------------------------------------- two thresholds
V_OL5, V_OH5, V_MID = 0.025, 4.975, 2.5      # the swing of the MCP6002 on 5.0 V and its reference (V)
N_CH, DT_CH = 800, 1e-4                      # the ramp of fig:fbk-chatter: 800 samples, one each 0.1 ms
V0_CH, SLOPE_CH, SIG_CH = 2.1, 10.0, 0.02    # from 2.1 V at 10 V/s, with a noise of 20 mV rms
BETA_S = 10e3 / (10e3 + 100e3)               # R_1 = 10 kohm, R_2 = 100 kohm: 1/11


def noise(n: int) -> list[float]:
    """n numbers of unit spread, the same on every run: each is the sum of 12 uniform numbers less 6, from the
    linear congruential generator s -> (1664525 s + 1013904223) mod 2^32, started at 12345. The moving figure
    fbk-schmitt makes the same numbers."""
    s, out = 12345, []
    for _ in range(n):
        acc = 0.0
        for _ in range(12):
            s = (1664525 * s + 1013904223) % 4294967296
            acc += (s + 0.5) / 4294967296
        out.append(acc - 6.0)
    return out


Z_CH = noise(N_CH)


def ramp(k: int, sig: float = SIG_CH) -> float:
    """The input of fig:fbk-chatter at the sample k: the ramp plus sig times the noise."""
    return V0_CH + SLOPE_CH * DT_CH * k + sig * Z_CH[k]


def chatter(sig: float, gap: float) -> tuple[list[bool], int, float | None]:
    """The output (True for high) of a comparator (gap 0) or of a Schmitt trigger with thresholds V_MID +- gap/2,
    the input at the inverting input, sample by sample; the number of changes and the time of the first (ms)."""
    hi, outs, flips, first = True, [], 0, None
    for k in range(N_CH):
        v = ramp(k, sig)
        new = (v < V_MID) if gap <= 0 else ((v < V_MID + gap / 2) if hi else (v < V_MID - gap / 2))
        if new != hi:
            flips += 1
            first = k * DT_CH * 1e3 if first is None else first
            hi = new
        outs.append(hi)
    return outs, flips, first


def thresholds(beta: float, vh: float = V_OH5, vl: float = V_OL5, vref: float = V_MID) -> tuple[float, float]:
    """The two thresholds V_T+ and V_T- of a Schmitt trigger, der:fbk-schmitt."""
    return vref + beta * (vh - vref), vref - beta * (vref - vl)


def relaxation(r: float, c: float, beta: float, t_end: float, n: int = 600):
    """The relaxation oscillator of ex:fbk-relaxation in its steady cycle: (t in ms, v_C, v_out), starting as the
    capacitor reaches V_T- and the output rises."""
    tp, tm = thresholds(beta)
    th = r * c * math.log((V_OH5 - tm) / (V_OH5 - tp))
    tl = r * c * math.log((tp - V_OL5) / (tm - V_OL5))
    pts = []
    for i in range(n + 1):
        t = t_end * i / n
        u = t % (th + tl)
        if u < th:
            pts.append((t * 1e3, V_OH5 - (V_OH5 - tm) * math.exp(-u / (r * c)), V_OH5))
        else:
            pts.append((t * 1e3, V_OL5 + (tp - V_OL5) * math.exp(-(u - th) / (r * c)), V_OL5))
    return pts, th, tl


# ---------------------------------------------------------------------------------------------- the 555
L2 = math.log(2)
RA_EX, RB_EX, C_EX, VCC_EX = 1.0e3, 6.8e3, 100e-9, 9.0   # ex:fbk-555 on 9.0 V
V_D = 0.15                                   # the closed discharge switch at 8 mA (V) [ti2026ne555]


def astable(ra: float, rb: float, c: float, vcc: float = VCC_EX, vd: float = 0.0) -> tuple[float, float]:
    """The times t_H and t_L (s) of a 555 oscillator, eq:fbk-555, with the switch of vd, eq:fbk-555-switch."""
    return (ra + rb) * c * L2, rb * c * math.log((2 * vcc / 3 - vd) / (vcc / 3 - vd))


def vc_555(t: float, ra: float, rb: float, c: float, vcc: float = VCC_EX) -> tuple[float, bool]:
    """The voltage on C and the state of the output (True high) at the time t (s) of the steady cycle, which
    starts as C reaches V_CC/3 and the output rises."""
    th, tl = astable(ra, rb, c, vcc)
    u = t % (th + tl)
    if u < th:
        return vcc - 2 * vcc / 3 * math.exp(-u / ((ra + rb) * c)), True
    return 2 * vcc / 3 * math.exp(-(u - th) / (rb * c)), False


# ---------------------------------------------------------------------------------------------- the lab
RA_LAB, RB_LAB, VCC_LAB = 0.996e3, 6.79e3, 9.30   # the measured resistors and the battery with the load
C_TRUE = (10.3e-9, 98.4e-9, 1.118e-6)        # the true capacitors of the simulated record
C_MARK = (10e-9, 100e-9, 1e-6)
F_CARD = (9450.0, 989.2, 87.06)              # the record, as the table of lab:fbk-555 prints it (Hz)
T_REC = {1: (531.0e-6, 479.9e-6), 2: (6033.7e-6, 5452.4e-6)}   # t_H and t_L (s) for 100 nF and 1 uF
V_HI_LAB, V_LO_LAB = 7.6, 0.1                # the output levels of the 555 on 9.3 V
K_DIV = (1e3 * 20e3 / 21e3) / (10e3 + 1e3 * 20e3 / 21e3)   # 10 kohm over 1.0 kohm || the 20 kohm of the card
TAU_CARD, FS_CARD = 20e-3, 48000.0           # the coupling of the sound input and its rate


def card_trace(th: float, tl: float, t_end: float, settle: float = 0.3):
    """What the AC-coupled sound card records from the divider on the output: a square wave between
    K_DIV V_LO_LAB and K_DIV V_HI_LAB through a high pass of TAU_CARD, sampled at FS_CARD. The record starts at a
    rising edge after `settle` seconds, when the coupling has forgotten how it began. Gives (t in ms, y in V)."""
    lo, hi = K_DIV * V_LO_LAB, K_DIV * V_HI_LAB
    dt = 1 / FS_CARD
    y, x_prev, out, t = 0.0, lo, [], 0.0
    t0 = math.ceil(settle / (th + tl)) * (th + tl)
    n = int((t0 + t_end) / dt)
    for k in range(n + 1):
        t = k * dt
        x = hi if (t % (th + tl)) < th else lo
        y = y * math.exp(-dt / TAU_CARD) + (x - x_prev)
        x_prev = x
        if t >= t0:
            out.append(((t - t0) * 1e3, y))
    return out


def c_found() -> tuple[float, float, float]:
    """The capacitors of the record: from t_H for 100 nF and 1 uF (step 3 of the analysis), and for 10 nF from its
    frequency with the mean ratio t_L/t_H of the other two (step 5)."""
    c1 = T_REC[1][0] / ((RA_LAB + RB_LAB) * L2)
    c2 = T_REC[2][0] / ((RA_LAB + RB_LAB) * L2)
    ratio = (T_REC[1][1] / T_REC[1][0] + T_REC[2][1] / T_REC[2][0]) / 2
    c0 = 1 / (F_CARD[0] * (RA_LAB + RB_LAB) * L2 * (1 + ratio))
    return c0, c1, c2


def f_ideal(c: float, ra: float = RA_LAB, rb: float = RB_LAB) -> float:
    """eq:fbk-555 with ln 2, the ideal chip."""
    return 1 / ((ra + 2 * rb) * c * L2)


assert abs(BETA_S - 1 / 11) < 1e-15 and all(abs(a - b) < 1e-9 for a, b in zip(thresholds(BETA_S), (2.725, 2.275)))
_o0, _n0, _f0 = chatter(SIG_CH, 0.0)
_o1, _n1, _f1 = chatter(SIG_CH, 0.45)
assert _n0 == 27 and abs(_f0 - 36.5) < 1e-9 and _n1 == 1 and abs(_f1 - 60.6) < 1e-9
assert max(k for k in range(1, N_CH) if _o0[k] != _o0[k - 1]) * DT_CH * 1e3 - 42.5 < 1e-9
assert chatter(0.1, 0.2)[1] > 1 and chatter(0.1, 0.45)[1] == 1
_rx, _th, _tl = relaxation(10e3, 100e-9, 0.5, 4e-3)
assert all(abs(a - b) < 1e-4 for a, b in zip(thresholds(0.5), (3.7375, 1.2625)))
assert abs(_th - 10e3 * 100e-9 * math.log(3)) < 1e-12 and abs(1 / (_th + _tl) - 455) < 0.5
_tH, _tL = astable(RA_EX, RB_EX, C_EX)
assert abs(_tH - 0.541e-3) < 0.5e-6 and abs(_tL - 0.471e-3) < 0.5e-6 and abs(1 / (_tH + _tL) - 988) < 0.5
assert abs(1.44 / ((RA_EX + 2 * RB_EX) * C_EX) - 986) < 0.5 and abs(_tH / (_tH + _tL) - 0.53) < 0.005
assert abs(astable(RA_EX, RB_EX, C_EX, vd=V_D)[1] / _tL - 1.037) < 0.0005
for _i, _c in enumerate(C_TRUE):
    _a, _b = astable(RA_LAB, RB_LAB, _c, VCC_LAB, V_D)
    assert abs(1 / (_a + _b) - F_CARD[_i]) < 0.05 * 10 ** (_i == 0)
    if _i:
        assert abs(_a - T_REC[_i][0]) < 0.05e-6 * 10 ** (_i - 1) and abs(_b - T_REC[_i][1]) < 0.05e-6 * 10 ** (_i - 1)
assert abs(K_DIV * V_HI_LAB - 0.661) < 0.0005 and abs(V_HI_LAB / 11e3 - 0.69e-3) < 0.01e-3
_cf = c_found()
assert abs(_cf[0] - 10.3e-9) < 0.05e-9 and abs(_cf[1] - 98.4e-9) < 0.05e-9 and abs(_cf[2] - 1.118e-6) < 0.0005e-6
for _i in range(3):
    assert abs(F_CARD[_i] / f_ideal(_cf[_i]) - 0.983) < 0.001


# The numbers that the text prints, checked here
assert abs(closed(A_EX, B_EX) - 99.90) < 0.005 and abs(closed(0.9 * A_EX, B_EX) - 99.889) < 0.0005
assert abs(closed(0.5 * A_EX, B_EX) - 99.80) < 0.005 and abs(1 + A_EX * B_EX - 1001) < 1e-9
assert abs(GBW / A_TYP - 2.51) < 0.01 and abs(abs(a_mcp(1e3)) - 1000) < 1
assert abs(1.2 / SLEW - 2e-6) < 1e-12
_fx0, _pm0 = margin(lambda f: tia_loop(f, 0.0))
assert abs(_fx0 - 47.7e3) < 0.1e3 and abs(_pm0 - 2.7) < 0.05
assert abs(1 / (2 * math.pi * R_TIA * C_D) - 2274) < 1
_fx10, _pm10 = margin(lambda f: tia_loop(f, 10e-12))
assert abs(_fx10 - 126e3) < 0.5e3 and abs(_pm10 - 84) < 0.5
assert abs(margin(lambda f: tia_loop(f, 2e-12))[1] - 35) < 0.5
assert abs(margin(lambda f: tia_loop(f, 5e-12))[1] - 68) < 0.5
assert abs(margin(lambda f: tia_loop(f, 3.3e-12))[1] - 52.6) < 0.5
assert abs(math.sqrt(C_D / (2 * math.pi * R_TIA * GBW)) - 3.34e-12) < 0.01e-12
assert abs(pm_of_q(0.5) - 76.3) < 0.05 and abs(pm_of_q(1.0) - 51.8) < 0.05 and abs(pm_of_q(21) - 2.7) < 0.05
assert abs(overshoot(1.0) - 0.163) < 0.001 and abs(overshoot(21) - 0.93) < 0.005
for _pm, _q, _os in ((60, 0.82, 0.088), (45, 1.19, 0.233), (20, 2.83, 0.569)):
    _f2 = f2_of_pm(_pm)
    assert abs(1 / math.sqrt(_f2) - _q) < 0.01 and abs(overshoot(1 / math.sqrt(_f2)) - _os) < 0.002
assert abs(F_WIEN - 1591.5) < 0.1 and abs(abs(wien_beta(F_WIEN)) - 1 / 3) < 1e-12
assert abs(math.degrees(cmath.phase(wien_beta(2 * F_WIEN))) + 26.6) < 0.05
assert abs(F_PS - 649.7) < 0.1 and abs(ladder(F_PS) + 1 / 29) < 1e-9
assert abs(0.2 / (2 * R_OSC * C_OSC) - 1000) < 1e-6
assert abs(1 / C_AIR - 2.915e-3) < 0.001e-3
_w1, _l1 = winner(1.0)
_w5, _l5 = winner(0.5)
assert abs(_w1 - 2407) < 2 and abs(_l1 - 1.043) < 0.001 and abs(_w5 - 2717) < 2 and abs(_l5 - 2.04) < 0.005
assert abs(math.log(1e4) / math.log(_l1) - 217) < 1 and abs(math.log(1e4) / math.log(_l1) / C_AIR - 0.63) < 0.005
assert abs(winner(1.0, sign=-1)[0] - 2568) < 2


# ---------------------------------------------------------------------------------------------- drawing
def pnp(c, at, s: float = 0.5, names: bool = True, color: str = "ink", circle: bool = True):
    """A pnp transistor with its base bar at `at`: the base lead comes in from the left, the emitter, with its arrow
    pointing in, leaves at the top and the collector at the bottom. Gives back the points {"B", "C", "E"}."""
    x, y = float(at[0]), float(at[1])
    h = s / 2
    c.path([(x, y - 0.32 * s), (x, y + 0.32 * s)], color=color, width=1.6)
    b = (x - 0.45 * s, y)
    c.path([b, (x, y)], color=color, width=PART)
    ee = (x + 0.5 * s, y + h + 0.12 * s)
    cc = (x + 0.5 * s, y - h - 0.12 * s)
    c.path([(x, y + 0.14 * s), (x + 0.5 * s, y + 0.38 * s), ee], color=color, width=PART)
    c.path([(x, y - 0.14 * s), (x + 0.5 * s, y - 0.38 * s), cc], color=color, width=PART)
    c.path([(x + 0.42 * s, y + 0.34 * s), (x + 0.2 * s, y + 0.235 * s)], color=color, width=PART, arrow="->")
    if circle:
        c.circle((x + 0.22 * s, y), 0.46 * s, color=color, width=0.6)
    if names:
        c.text((x + 0.58 * s, y + 0.33 * s), "E", pos="right", size="scriptsize", color="muted")
        c.text((x + 0.58 * s, y - 0.33 * s), "C", pos="right", size="scriptsize", color="muted")
        c.text((x - 0.38 * s, y + 0.03 * s), "B", pos="above", size="scriptsize", color="muted")
    return {"B": b, "C": cc, "E": ee}


def microphone(c, at, s: float = 0.3, color: str = "ink", face: int = 1):
    """A microphone: a circle of diameter s with a bar on the side that faces the sound (right if face > 0). Its
    lead leaves on the other side. Gives back the point of the lead."""
    x, y = float(at[0]), float(at[1])
    r = s / 2
    c.circle((x, y), r, color=color, width=PART)
    xb = x + face * r
    c.path([(xb, y - r), (xb, y + r)], color=color, width=1.6)
    lead = (x - face * (r + 0.15), y)
    c.path([(x - face * r, y), lead], color=color, width=PART)
    return lead


def speaker(c, at, s: float = 0.4, color: str = "ink", face: int = -1):
    """A loudspeaker: a small box of height s/2 with a cone that opens towards the side `face` (left if face < 0).
    Its lead leaves the box on the other side. Gives back the point of the lead."""
    x, y = float(at[0]), float(at[1])
    h, w = s / 4, s / 4
    c.path([(x - w / 2, y - h), (x + w / 2, y - h), (x + w / 2, y + h), (x - w / 2, y + h)], color=color,
           width=PART, closed=True)
    xc = x + face * w / 2
    c.path([(xc, y + h), (xc + face * s / 2, y + s / 2), (xc + face * s / 2, y - s / 2), (xc, y - h)], color=color,
           width=PART)
    lead = (x - face * (w / 2 + 0.15), y)
    c.path([(x - face * w / 2, y), lead], color=color, width=PART)
    return lead
