"""S14, Chapter 9, sections 4 to 6 (part W2): the numbers of 04-wgt-lifts, 05-wgt-lift-lab and 06-wgt-misconceptions,
shared by the figures s14-09-... of these sections, and the drawing helpers of these figures. Run this file to print
every number that the text gives.

LIFT (sec:wgt-lifts, ex:wgt-lift-60): a person of 60 kg stands on a bathroom scale in a lift. The axis points up. The
scale pushes up with F_N = m (g + a): 660.6 N while the lift speeds up upward at 1.2 m/s^2, 588.6 N while it moves at a
steady speed, 516.6 N while it slows at 1.2 m/s^2. A scale in kilograms shows F_N / g: 67.3, 60.0 and 52.7 kg. The
reading is zero for a = -g (ex:wgt-zero).
RIDE (fig:wgt-lift-ride, made up): the same lift goes up and comes down again. Each stage of speeding up or slowing
lasts 1.5 s at 1.2 m/s^2, so the steady speed is 1.8 m/s; the steady part lasts 8.0 s; the lift moves 17.1 m each way.
ISS (fig:wgt-orbit): the station flies about 420 km above the ground. With the mean radius of the Earth 6371.0 km,
g there is g (R / (R + h))^2 = 0.880 g = 8.63 m/s^2, and an astronaut of 60 kg has the weight 518 N (588.6 N on the
ground).

LAB (lab:wgt-phone-lift, SIMULATED): a phone with phyphox ("Elevator") lies flat on the floor of a lift that rides up
five floors of 3.2 m, 16.0 m in all. phyphox reads the linear acceleration (gravity taken away) along z at 25 Hz and
the air pressure as 1 s means. The true ride: at rest for 3.0 s; the lift speeds up with a raised-cosine ramp of 0.6 s
to 0.90 m/s^2, holds it, and ramps down, to the steady speed 1.60 m/s; moves steadily; slows in the mirror image; and
stops at 15.4 s; the record ends at 20 s. The air: 1008.40 hPa at the start, density 1.20 kg/m^3, so the pressure
falls by rho g = 11.77 Pa for each metre up. The sensor: an offset of +0.03 m/s^2 and a normal scatter of 0.05 m/s^2 on
each reading of acceleration, rounded to 0.01 m/s^2; a scatter of 1.0 Pa on each 1 s mean of pressure, rounded to
1 Pa. numpy default_rng(909).

GRAV (mis:wgt-no-gravity, fig:wgt-mis-gravity): g against the height above the ground, g (R / (R + h))^2, for the top
of Mount Everest (8.849 km), an airliner (11 km), the ISS (420 km) and the Moon (384 400 km from the centre).
MASS (mis:wgt-scale-mass, fig:wgt-mis-mass): one person of 60 kg on a scale in kilograms on the Earth (60.0 kg), on the
Moon (g = 1.62 m/s^2: 9.9 kg) and in a lift that speeds up upward at 1.2 m/s^2 (67.3 kg).
"""

import math

import numpy as np

G = 9.81                 # m/s^2, \const{g}
R_E_MEAN = 6.3710087714e6  # m, \const{R_E_mean}

# ------------------------------------------------------------------------------------------------ section 4
M = 60.0                 # kg, the person
A = 1.2                  # m/s^2, the size of the acceleration of the lift
FN_UP = M * (G + A)      # speeds up upward (or slows on the way down)
FN_STEADY = M * G        # rests or moves at a steady speed
FN_DOWN = M * (G - A)    # slows on the way up (or speeds up on the way down)
assert f"{FN_UP:.1f} {FN_STEADY:.1f} {FN_DOWN:.1f}" == "660.6 588.6 516.6"
assert f"{FN_UP / G:.1f} {FN_STEADY / G:.1f} {FN_DOWN / G:.1f}" == "67.3 60.0 52.7"
assert f"{660.6 / 9.81:.1f} {516.6 / 9.81:.1f} {A / G:.3f}" == "67.3 52.7 0.122"     # from the printed values
assert f"{60 * 10:.0f} {60 * 1.2:.0f}" == "600 72"                                   # the estimate
A_ZERO = -G
assert M * (G + A_ZERO) == 0.0

# the whole ride of fig:wgt-lift-ride: (start, end, acceleration) of each stage, the time in s
RIDE_T = 1.5             # s, each stage of speeding up or slowing
RIDE_C = 8.0             # s, each steady part
RIDE_V = A * RIDE_T      # the steady speed
RIDE_D = A * RIDE_T ** 2 + RIDE_V * RIDE_C      # the distance of one trip
_t = [0.0, 1.0]
for d in (RIDE_T, RIDE_C, RIDE_T, 3.0, RIDE_T, RIDE_C, RIDE_T, 1.0):
    _t.append(_t[-1] + d)
RIDE_STAGES = list(zip(_t[:-1], _t[1:], [0.0, A, 0.0, -A, 0.0, -A, 0.0, A, 0.0]))
RIDE_END = _t[-1]
assert f"{RIDE_V:.2f} {RIDE_D:.2f} {RIDE_END:.1f}" == "1.80 17.10 27.0", (RIDE_V, RIDE_D, RIDE_END)


def ride_a(t):
    """The acceleration of the lift of fig:wgt-lift-ride at the time t (positive up)."""
    for t0, t1, a in RIDE_STAGES:
        if t0 <= t < t1:
            return a
    return 0.0


def ride_v(t):
    """The velocity of the lift at the time t: the area under the graph of ride_a from 0 to t."""
    v = 0.0
    for t0, t1, a in RIDE_STAGES:
        v += a * max(0.0, min(t, t1) - t0)
    return v


assert abs(ride_v(RIDE_END)) < 1e-12 and abs(ride_v(5.0) - RIDE_V) < 1e-12 and abs(ride_v(20.0) + RIDE_V) < 1e-12

# the space station
ISS_H = 420e3
ISS_RATIO = (R_E_MEAN / (R_E_MEAN + ISS_H)) ** 2
ISS_G = G * ISS_RATIO
ISS_W = M * ISS_G
assert f"{ISS_RATIO:.3f} {ISS_G:.2f} {ISS_W:.0f}" == "0.880 8.63 518", (ISS_RATIO, ISS_G, ISS_W)
assert f"{(6371.0 / 6791.0) ** 2:.3f} {9.81 * 0.880:.2f} {60 * 8.63:.0f}" == "0.880 8.63 518"


# ------------------------------------------------------------------------------------------------ section 5 (SIMULATED)
LAB_SEED = 909
LAB_M = M
FLOOR = 3.2              # m, from one floor to the next
FLOORS = 5
LAB_H = FLOOR * FLOORS   # 16.0 m
LAB_AMAX, LAB_V = 0.90, 1.60      # m/s^2, m/s
LAB_RAMP = 0.6           # s, each raised-cosine ramp of the acceleration
LAB_HOLD = LAB_V / LAB_AMAX - LAB_RAMP           # s, the acceleration holds its largest value
LAB_D = LAB_HOLD + 2 * LAB_RAMP                  # s, the speeding up
LAB_CRUISE = LAB_H / LAB_V - LAB_D               # s, the steady part
LAB_T0 = 3.0             # s, the lift starts
LAB_T1 = LAB_T0 + LAB_D + LAB_CRUISE             # s, the lift starts to slow
LAB_STOP = LAB_T1 + LAB_D
LAB_END = 20.0
LAB_RATE = 25            # Hz, the accelerometer
P0 = 100840.0            # Pa, at the start
RHO = 1.20               # kg/m^3, the air
DPDH = RHO * G           # Pa for each metre up
LAB_OFFSET, LAB_SA, LAB_SP = 0.03, 0.05, 1.0
RHO_20C = P0 / (287.05 * 293.15)  # kg/m^3, dry air at 20 C and the pressure P0 (R of dry air 287.05 J/(kg K))
_H_STD = 44330.769230769 * (1 - (P0 / 101325) ** 0.190294957)   # m, the height of P0 in the standard atmosphere
RHO_STD = P0 / (287.05 * (288.15 - 0.0065 * _H_STD))            # kg/m^3, the air that the app's formula takes there
assert f"{LAB_HOLD:.4f} {LAB_D:.4f} {LAB_CRUISE:.4f} {LAB_STOP:.3f} {DPDH:.2f}" == "1.1778 2.3778 7.6222 15.378 11.77"


def _ramp_up(s):
    """The raised-cosine ramp from 0 (s = 0) to 1 (s = 1)."""
    return 0.5 - 0.5 * math.cos(math.pi * min(max(s, 0.0), 1.0))


def _pulse(t):
    """One pulse of acceleration from t = 0: up in LAB_RAMP, held for LAB_HOLD, down in LAB_RAMP (in units of LAB_AMAX)."""
    if t <= 0 or t >= LAB_D:
        return 0.0
    if t < LAB_RAMP:
        return _ramp_up(t / LAB_RAMP)
    if t < LAB_RAMP + LAB_HOLD:
        return 1.0
    return 1.0 - _ramp_up((t - LAB_RAMP - LAB_HOLD) / LAB_RAMP)


def lab_a(t):
    """The true acceleration of the lift (m/s^2, positive up) at the time t (s)."""
    return LAB_AMAX * (_pulse(t - LAB_T0) - _pulse(t - LAB_T1))


# the velocity and the height of the true ride, by the area under the graph (fine steps)
_FT = np.linspace(0.0, LAB_END, 200001)
_FA = np.array([lab_a(t) for t in _FT])
_FV = np.concatenate([[0.0], np.cumsum((_FA[1:] + _FA[:-1]) / 2 * np.diff(_FT))])
_FH = np.concatenate([[0.0], np.cumsum((_FV[1:] + _FV[:-1]) / 2 * np.diff(_FT))])
assert abs(_FV[-1]) < 1e-6 and abs(_FH[-1] - LAB_H) < 1e-4, (_FV[-1], _FH[-1])
assert abs(_FV.max() - LAB_V) < 1e-6


def lab_v(t):
    return float(np.interp(t, _FT, _FV))


def lab_h(t):
    return float(np.interp(t, _FT, _FH))


def simulate_lab():
    rng = np.random.default_rng(LAB_SEED)
    ta = np.arange(0, LAB_END * LAB_RATE) / LAB_RATE
    a = np.array([round(lab_a(t) + LAB_OFFSET + rng.normal(0.0, LAB_SA), 2) + 0.0 for t in ta])
    tp = np.arange(0, int(LAB_END)) + 0.5            # each mean of 1 s, at the middle of its second
    p = []
    for k in range(int(LAB_END)):
        s = (_FT >= k) & (_FT <= k + 1)
        true = P0 - DPDH * float(np.mean(_FH[s]))
        p.append(round(true + rng.normal(0.0, LAB_SP)))
    return ta, a, tp, np.array(p, dtype=float)


LAB_TA, LAB_A, LAB_TP, LAB_P = simulate_lab()
assert len(LAB_TA) == 500 and len(LAB_TP) == 20

# the stages, as the text reads them off the graph: at rest before the start; the flat top of the speeding up; the
# steady part; the flat bottom of the slowing; at rest after the stop
WIN = {"rest": (0.0, 2.8), "up": (LAB_T0 + LAB_RAMP, LAB_T0 + LAB_RAMP + LAB_HOLD),
       "steady": (LAB_T0 + LAB_D + 0.5, LAB_T1 - 0.5), "slow": (LAB_T1 + LAB_RAMP, LAB_T1 + LAB_RAMP + LAB_HOLD),
       "after": (LAB_STOP + 0.5, LAB_END)}


def lab_mean(name):
    t0, t1 = WIN[name]
    s = (LAB_TA >= t0) & (LAB_TA <= t1)
    return float(np.mean(LAB_A[s])), int(np.sum(s))


LAB_MEANS = {k: lab_mean(k) for k in WIN}
OFF = round(LAB_MEANS["rest"][0], 2)                  # the offset that the text reads, 2 decimals
A_UP = round(LAB_MEANS["up"][0], 2) - OFF             # the accelerations that the text uses, 2 decimals
A_STEADY = round(LAB_MEANS["steady"][0], 2) - OFF
A_SLOW = round(LAB_MEANS["slow"][0], 2) - OFF
LAB_FN = [LAB_M * (G + x) for x in (A_UP, A_STEADY, A_SLOW)]
LAB_KG = [f / G for f in LAB_FN]
# the speed from the area under the flat top: the area of a pulse is (hold + ramp) times its height
LAB_VAREA = A_UP * (LAB_HOLD + LAB_RAMP)

# the height from the pressure: the means of the first three and the last three readings
P_START = float(np.mean(LAB_P[:3]))
P_END = float(np.mean(LAB_P[-3:]))
LAB_DP = P_START - P_END
LAB_DH = LAB_DP / DPDH
LAB_HP = (P_START - LAB_P) / DPDH                    # the height of each reading of pressure
# the app: the international barometric formula, from the first reading (p in hPa)
LAB_HAPP = -44330.769230769 * ((LAB_P / 100 / 1013.25) ** 0.190294957 - (LAB_P[0] / 100 / 1013.25) ** 0.190294957)
# the steady speed from the heights at two readings inside the steady part
I0, I1 = 6, 12                                       # the readings at 6.5 s and 12.5 s, both in the steady part
assert LAB_T0 + LAB_D < LAB_TP[I0] - 0.5 and LAB_TP[I1] + 0.5 <= LAB_T1
LAB_VH = (LAB_HP[I1] - LAB_HP[I0]) / (LAB_TP[I1] - LAB_TP[I0])


# ------------------------------------------------------------------------------------------------ section 6
G_MOON = 1.62            # m/s^2, at the surface of the Moon
GRAV = [("Everest", 8849.0), ("airliner", 11e3), ("ISS", ISS_H)]
GRAV_G = [(name, h, G * (R_E_MEAN / (R_E_MEAN + h)) ** 2) for name, h in GRAV]
MOON_D = 384400e3        # m, from the centre of the Earth
G_AT_MOON = G * (R_E_MEAN / MOON_D) ** 2
MASS_READ = [("Earth", M * G / G), ("Moon", M * G_MOON / G), ("lift", FN_UP / G)]
CHK_BOX = 5.0 * (G - 2.0)      # chk:wgt-misconceptions 1: a box of 5.0 kg in a lift that slows on the way up at 2.0
CHK_MOON = 70.0 * G_MOON / G    # chk:wgt-misconceptions 4: a scale in kilograms under 70 kg on the Moon
assert f"{MASS_READ[1][1]:.1f} {MASS_READ[2][1]:.1f}" == "9.9 67.3"
assert f"{G_AT_MOON * 1000:.2f}" == "2.69", G_AT_MOON


if __name__ == "__main__":
    print(f"lift: FN up {FN_UP:.3f} steady {FN_STEADY:.3f} down {FN_DOWN:.3f} N; kg {FN_UP / G:.3f} "
          f"{FN_STEADY / G:.3f} {FN_DOWN / G:.3f}; a/g {A / G:.4f}")
    print(f"ride: v {RIDE_V} d {RIDE_D} end {RIDE_END}; stages {RIDE_STAGES}")
    print(f"iss: ratio {ISS_RATIO:.5f} g {ISS_G:.4f} W {ISS_W:.2f} (ground {FN_STEADY:.1f})")
    print(f"lab true: hold {LAB_HOLD:.4f} D {LAB_D:.4f} cruise {LAB_CRUISE:.4f} T1 {LAB_T1:.4f} stop {LAB_STOP:.4f}; "
          f"rho g {DPDH:.4f} Pa/m; dp total {DPDH * LAB_H:.2f} Pa; rho of dry air at 20 C {RHO_20C:.4f}, standard air at P0 {RHO_STD:.4f} at {_H_STD:.0f} m, {288.15 - 0.0065 * _H_STD - 273.15:.2f} C; ratio {RHO_STD / RHO:.4f}")
    print("lab means (mean, n):", {k: (round(v[0], 4), v[1]) for k, v in LAB_MEANS.items()})
    print(f"  offset {OFF} a up {A_UP:.2f} steady {A_STEADY:.2f} slow {A_SLOW:.2f}")
    print(f"  FN {[round(f, 2) for f in LAB_FN]} kg {[round(k, 2) for k in LAB_KG]}; v from area {LAB_VAREA:.3f}")
    print(f"  amin {LAB_A.min()} amax {LAB_A.max()}")
    print("  p (Pa):", " ".join(f"{x:.0f}" for x in LAB_P))
    print("  h (m): ", " ".join(f"{x:.2f}" for x in LAB_HP))
    print("  app h: ", " ".join(f"{x:.2f}" for x in LAB_HAPP))
    print(f"  p start {P_START:.2f} end {P_END:.2f} dp {LAB_DP:.2f} dh {LAB_DH:.3f} (true {LAB_H}); "
          f"app dh {np.mean(LAB_HAPP[-3:]) - np.mean(LAB_HAPP[:3]):.3f}; v from h {LAB_VH:.3f}")
    print("grav:", [(n, h, round(g, 4), round(g / G, 4)) for n, h, g in GRAV_G], f"moon {G_AT_MOON:.5f}")
    print("mass:", [(n, round(k, 3)) for n, k in MASS_READ], f"check: box {CHK_BOX:.2f} N, moon {CHK_MOON:.2f} kg")


# ------------------------------------------------------------------------------------------------ drawing helpers
def lift(c, x0, y0, w=0.9, h=1.25, cable=0.35, fill="muted!12"):
    """A lift cabin seen from the side: a box from (x0, y0) of width w and height h, with a floor of some thickness and
    a cable from the middle of its roof up by `cable` (no cable if cable is 0). Gives back the middle of its floor."""
    from phb.figlib import style
    c.path([(x0, y0), (x0 + w, y0), (x0 + w, y0 + h), (x0, y0 + h)], color="ink", width=style.VECTOR, closed=True,
           fill=fill)
    c.path([(x0, y0 + 0.05), (x0 + w, y0 + 0.05)], color="ink", width=style.CTRL)
    if cable:
        c.path([(x0 + w / 2, y0 + h), (x0 + w / 2, y0 + h + cable)], color="ink", width=style.CURVE)
    return np.array([x0 + w / 2, y0 + 0.05])


def bath_scale(c, p, w=0.34, h=0.06):
    """A bathroom scale lying on the floor, its bottom middle at p: a flat box with a small window. Gives back the
    middle of its top."""
    from phb.figlib import style
    x, y = p
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.012, color="ink", width=style.CTRL, fill="white")
    c.rounded_rect(x - 0.18 * w, y + 0.25 * h, x + 0.18 * w, y + 0.75 * h, 0.006, color="ink", width=style.AXIS,
                   fill="muted!30")
    return np.array([x, y + h])


def phone(c, p, w=0.3, h=0.03):
    """A phone lying flat, seen from the side, its bottom middle at p. Gives back the middle of its top."""
    from phb.figlib import style
    x, y = p
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.01, color="ink", width=style.CTRL, fill="ink!70")
    return np.array([x, y + h])


def box_forces(c, p, fn, fg, k, wbox=0.24, hbox=0.1, names=("normal force of the scale", "weight"), side=1,
               gap=3):
    """The forces on a body drawn on a small box with its middle at p: the normal force fn up from the top and the
    weight fg down from the bottom, k units of the drawing for each newton, each named on the side `side` (1 right,
    -1 left). Gives back the tips of the two arrows."""
    from phb.figlib import physics as ph
    from phb.figlib import style
    x, y = p
    c.rounded_rect(x - wbox / 2, y - hbox / 2, x + wbox / 2, y + hbox / 2, 0.01, color="ink", width=style.CTRL,
                   fill="muted!45")
    pos = "right" if side > 0 else "left"
    tips = []
    if fn:
        tips.append(ph.force(c, (x, y + hbox / 2), (0.0, k * fn), kind="normal"))
        if names[0]:
            c.text((x, y + hbox / 2 + k * fn / 2), names[0], pos=pos, gap=gap, color="series3")
    else:
        tips.append(None)
    tips.append(ph.force(c, (x, y - hbox / 2), (0.0, -k * fg), kind="weight"))
    if names[1]:
        c.text((x, y - hbox / 2 - k * fg / 2), names[1], pos=pos, gap=gap, color="series1")
    return tips
