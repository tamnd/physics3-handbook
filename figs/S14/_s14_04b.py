"""S14, Chapter 4, sections 4 to 6 and their problems: the data shared by the figures of fork B (s14-04-...).

APOLLO_*: the hammer and feather drop of Apollo 15 (data/S14/apollo15-hammer-feather). The Apollo Lunar Surface
Journal gives the values that the book uses: Joonas Helminen stepped through the MPEG clip a15v_1672206.mpg (30
frames per second) and counted 36 frames from the release of the hammer to its impact; the hammer is 39 cm long, and
on the picture the hammer starts 2.9 hammer lengths (113 cm) above the ground. The book reads each end of the count to
one frame, so the count is 36 +/- 2 frames, and the height to 0.1 hammer length. The Preliminary Science Report gives
"approximately 1.6 m", which the Journal calls an error; with 1.2 s it would give 2.2 m/s^2.

The lab of 05-ffa-sound-lab: SIMULATED readings of the acoustic stopwatch, from a true g = 9.81 m/s^2, made with
numpy default_rng(415): for each height h, the time of the fall sqrt(2h/g), less the time h/c that the start sound
needs to reach the phone on the floor (c = 343 m/s), plus a normal scatter (standard deviation) of 0.003 s, rounded
to 0.001 s as the app shows it. Three times for each of five heights.
"""

import math
import os

import numpy as np

G_EARTH = 9.81      # m/s^2, \const{g}
G_MOON = 1.62       # m/s^2, the Moon Fact Sheet of NASA (Williams 2024)
C_SOUND = 343.0     # m/s, the speed of sound in air at 20 degrees C

# ------------------------------------------------------------------------------------------------ Apollo 15
APOLLO_FRAMES = 36
APOLLO_RATE = 30.0                  # frames per second
APOLLO_DN = 2                       # one frame at each end of the count
APOLLO_HAMMER = 0.39                # m, the length of the hammer
APOLLO_LENGTHS = 2.9                # the height of the release, in hammer lengths
APOLLO_DL = 0.1
APOLLO_REPORT_H = 1.6               # m, the Preliminary Science Report
APOLLO_T = APOLLO_FRAMES / APOLLO_RATE
APOLLO_H = APOLLO_LENGTHS * APOLLO_HAMMER
APOLLO_G = 2 * APOLLO_H / APOLLO_T ** 2
T_LO, T_HI = (APOLLO_FRAMES - APOLLO_DN) / APOLLO_RATE, (APOLLO_FRAMES + APOLLO_DN) / APOLLO_RATE
H_LO, H_HI = (APOLLO_LENGTHS - APOLLO_DL) * APOLLO_HAMMER, (APOLLO_LENGTHS + APOLLO_DL) * APOLLO_HAMMER
G_HI = 2 * H_HI / T_LO ** 2
G_LO = 2 * H_LO / T_HI ** 2
G_HALF = (G_HI - G_LO) / 2
REPORT_G = 2 * APOLLO_REPORT_H / APOLLO_T ** 2
REPORT_G_LO = 2 * APOLLO_REPORT_H / T_HI ** 2
EARTH_T = math.sqrt(2 * APOLLO_H / G_EARTH)
MOON_T = math.sqrt(2 * APOLLO_H / G_MOON)
assert f"{APOLLO_T:.3f} {APOLLO_H:.3f} {APOLLO_G:.3f}" == "1.200 1.131 1.571", (APOLLO_T, APOLLO_H, APOLLO_G)
assert f"{T_LO:.3f} {T_HI:.3f} {H_LO:.3f} {H_HI:.3f}" == "1.133 1.267 1.092 1.170"
assert f"{G_LO:.2f} {G_HI:.2f} {G_HALF:.2f}" == "1.36 1.82 0.23", (G_LO, G_HI, G_HALF)
assert f"{REPORT_G:.2f} {REPORT_G_LO:.2f}" == "2.22 1.99"
assert f"{EARTH_T:.3f} {MOON_T:.3f}" == "0.480 1.182", (EARTH_T, MOON_T)
# a feather of the same kind (a primary flight feather of a gyrfalcon, measured for the Journal): 1.19 g
HAMMER_KG, FEATHER_G = 1.32, 1.19
assert round(HAMMER_KG * 1000 / FEATHER_G) == 1109


def _apollo_check():
    """The numbers above are the numbers of extract/drop.csv of the data set."""
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "..", "..", "data", "S14", "apollo15-hammer-feather", "extract", "drop.csv")
    if not os.path.exists(path):
        return
    rows = {r[0]: r[1] for r in (line.strip().split(",") for line in open(path, encoding="utf-8")) if len(r) > 1}
    assert int(rows["frames_release_to_impact"]) == APOLLO_FRAMES
    assert float(rows["frame_rate_per_s"]) == APOLLO_RATE
    assert float(rows["hammer_length_m"]) == APOLLO_HAMMER
    assert float(rows["release_height_hammer_lengths"]) == APOLLO_LENGTHS
    assert float(rows["hammer_mass_kg"]) == HAMMER_KG
    assert float(rows["report_height_m"]) == APOLLO_REPORT_H


_apollo_check()


def fall(g, t):
    """The distance fallen from rest in the time t, at the acceleration g."""
    return 0.5 * g * t * t


# ------------------------------------------------------------------------------------------------ the sound lab
LAB_H = [0.315, 0.452, 0.628, 0.786, 1.497]     # m, the heights, read to 0.003 m
LAB_DH = 0.003
LAB_SD = 0.003
LAB_SEED = 415


def simulate_lab(seed=LAB_SEED, g=G_EARTH, hs=LAB_H, sd=LAB_SD, n=3):
    rng = np.random.default_rng(seed)
    out = []
    for h in hs:
        t = math.sqrt(2 * h / g) - h / C_SOUND
        out.append([float(v) for v in np.round(t + rng.normal(0, sd, n), 3)])
    return out


LAB_T = simulate_lab()
LAB_MEAN = [sum(ts) / len(ts) for ts in LAB_T]
LAB_HALF = [(max(ts) - min(ts)) / 2 for ts in LAB_T]
LAB_U = max(LAB_HALF)
LAB_DELAY = [h / C_SOUND for h in LAB_H]
LAB_TC = [t + d for t, d in zip(LAB_MEAN, LAB_DELAY)]          # the times with the sound delay added back
LAB_Y = [2 * h for h in LAB_H]                                # 2h
LAB_EY = 2 * LAB_DH


def origin_fit(xs, ys):
    """The slope of the least squares line through the origin, y = k x."""
    return sum(x * y for x, y in zip(xs, ys)) / sum(x * x for x in xs)


def origin_extremes(xs, ys, ex, ey):
    """The steepest and the least steep lines through the origin that pass through all the error boxes."""
    hi = min((y + ey) / (x - e) for x, y, e in zip(xs, ys, ex))
    lo = max((y - ey) / (x + e) for x, y, e in zip(xs, ys, ex))
    return hi, lo


def lab_result(ts):
    x = [t * t for t in ts]
    ex = [2 * t * LAB_U for t in ts]
    k = origin_fit(x, LAB_Y)
    hi, lo = origin_extremes(x, LAB_Y, ex, LAB_EY)
    return x, ex, k, hi, lo


LAB_X0, LAB_EX0, LAB_K0, LAB_HI0, LAB_LO0 = lab_result(LAB_MEAN)     # the times as the app gives them
LAB_X, LAB_EX, LAB_K, LAB_HI, LAB_LO = lab_result(LAB_TC)            # with the sound delay added back
LAB_HALF_K = (LAB_HI - LAB_LO) / 2

assert LAB_T == [[0.253, 0.257, 0.249], [0.305, 0.3, 0.298], [0.352, 0.356, 0.353], [0.394, 0.401, 0.398],
                 [0.549, 0.546, 0.549]], LAB_T
assert [f"{t:.4f}" for t in LAB_MEAN] == ["0.2530", "0.3010", "0.3537", "0.3977", "0.5480"]
assert [f"{h:.4f}" for h in LAB_HALF] == ["0.0040", "0.0035", "0.0020", "0.0035", "0.0015"] and f"{LAB_U:.3f}" == "0.004"
assert [f"{d * 1000:.1f}" for d in LAB_DELAY] == ["0.9", "1.3", "1.8", "2.3", "4.4"]
assert [f"{t:.4f}" for t in LAB_TC] == ["0.2539", "0.3023", "0.3555", "0.4000", "0.5524"]
assert [f"{x:.4f}" for x in LAB_X] == ["0.0645", "0.0914", "0.1264", "0.1600", "0.3051"]
assert [f"{e:.4f}" for e in LAB_EX] == ["0.0020", "0.0024", "0.0028", "0.0032", "0.0044"]
assert f"{LAB_K0:.2f} {LAB_HI0:.2f} {LAB_LO0:.2f}" == "9.97 10.14 9.81", (LAB_K0, LAB_HI0, LAB_LO0)
assert f"{LAB_K:.3f} {LAB_HI:.3f} {LAB_LO:.3f} {LAB_HALF_K:.3f}" == "9.832 9.977 9.673 0.152", (LAB_K, LAB_HI, LAB_LO)

# the effect of the air on a glass marble 16 mm across that falls 1.5 m (sec:ffa-air), with the drag law of Chapter 11
# for a smooth sphere: drag coefficient 0.47, air 1.2 kg/m^3, glass 2500 kg/m^3. Its terminal speed is about 30 m/s,
# and the fall takes about 0.3 percent longer than with no air.
MARBLE_D, MARBLE_RHO, AIR_RHO, CD = 0.016, 2500.0, 1.2, 0.47


def marble_fall(h=1.5, dt=1e-5):
    r = MARBLE_D / 2
    m = 4 / 3 * math.pi * r ** 3 * MARBLE_RHO
    vt = math.sqrt(2 * m * G_EARTH / (AIR_RHO * CD * math.pi * r * r))
    t = v = y = 0.0
    while y < h:
        a = G_EARTH * (1 - (v / vt) ** 2)
        v += a * dt
        y += v * dt
        t += dt
    return vt, t, math.sqrt(2 * h / G_EARTH)


MARBLE_VT, MARBLE_T, MARBLE_T0 = marble_fall()
assert f"{MARBLE_VT:.0f} {100 * (MARBLE_T - MARBLE_T0) / MARBLE_T0:.1f}" == "30 0.3", (MARBLE_VT, MARBLE_T)

# ------------------------------------------------------------------------------------------------ problems
# exr:ffa-video: a ball dropped from rest beside a metre rule, filmed at 30 frames per second (made up, g = 9.81).
# The positions below the release are read every 3 frames (0.1 s) to 0.005 m.
VIDEO_DT = 0.1
VIDEO_Y = [round(round(fall(G_EARTH, VIDEO_DT * k) / 0.005) * 0.005, 3) for k in range(5)]
assert VIDEO_Y == [0.0, 0.05, 0.195, 0.44, 0.785], VIDEO_Y

# exr:ffa-steel-paper: a strobe of two balls dropped together, each 0.05 s (made up): a steel ball in free fall, and a
# ball of paper that soon falls at a steady 2.0 m/s.
STROBE_DT, PAPER_VT = 0.05, 2.0


def paper_y(t, vt=PAPER_VT, g=G_EARTH):
    """The fall of a body with a drag that grows as v^2, from rest: y = (vt^2/g) ln cosh(g t / vt)."""
    return vt * vt / g * math.log(math.cosh(g * t / vt))


STROBE_STEEL = [fall(G_EARTH, STROBE_DT * k) for k in range(7)]
STROBE_PAPER = [paper_y(STROBE_DT * k) for k in range(7)]

# exr:ffa-lab-second: a second SIMULATED lab run, on the Earth, with the delay of the sound of the tap already
# added to the mean times, as the problem says: default_rng(523), the same heights and scatter. The problem gives the mean times.
RUN2_T = []
_rng = np.random.default_rng(523)
for _h in LAB_H:
    RUN2_T.append(round(float(np.mean(np.round(math.sqrt(2 * _h / G_EARTH) + _rng.normal(0, LAB_SD, 3), 3))), 3))
RUN2_X = [t * t for t in RUN2_T]
RUN2_K = origin_fit(RUN2_X, LAB_Y)

if __name__ == "__main__":
    print("apollo", APOLLO_T, APOLLO_H, APOLLO_G, G_LO, G_HI, G_HALF, REPORT_G, EARTH_T, MOON_T)
    print("lab", LAB_T, LAB_MEAN, LAB_TC, LAB_K0, LAB_K, LAB_HI, LAB_LO)
    print("marble", MARBLE_VT, MARBLE_T, MARBLE_T0)
    print("video", VIDEO_Y)
    print("strobe steel", [f"{y:.3f}" for y in STROBE_STEEL])
    print("strobe paper", [f"{y:.3f}" for y in STROBE_PAPER])
    print("run2", RUN2_T, RUN2_X, RUN2_K)


# ------------------------------------------------------------------------------------------------ drawing helpers
def _style():
    from phb.figlib import style
    return style


def feather(c, p, s=0.3, angle=90.0, color="ink", fill="muted!30"):
    """A feather of length s whose quill starts at p and points at `angle` degrees: a vane on each side of the quill,
    wider on one side, and a bare tip of quill at the start."""
    st = _style()
    p = np.asarray(p, float)
    u = np.array([math.cos(math.radians(angle)), math.sin(math.radians(angle))])
    n = np.array([-u[1], u[0]])
    us = np.linspace(0.12, 1.0, 24)
    left = [p + s * a * u + 0.16 * s * math.sin(math.pi * (a - 0.12) / 0.88) ** 0.6 * n for a in us]
    right = [p + s * a * u - 0.09 * s * math.sin(math.pi * (a - 0.12) / 0.88) ** 0.6 * n for a in us]
    c.polygon(left + right[::-1], fill=fill, color=color, width=st.CTRL)
    c.path([p, p + s * u], color=color, width=st.VECTOR)


def hammer(c, p, s=0.39, color="ink", fill="muted!50"):
    """A geological hammer of length s standing on p: the head across the bottom and the handle up."""
    st = _style()
    x, y = float(p[0]), float(p[1])
    hw, hh = 0.22 * s, 0.12 * s
    c.rounded_rect(x - 0.03 * s, y + hh, x + 0.03 * s, y + s, 0.01 * s, color=color, width=st.CTRL, fill="white")
    c.polygon([(x - hw, y + 0.02 * s), (x + 0.6 * hw, y), (x + hw, y + 0.5 * hh), (x + hw, y + hh),
               (x - hw, y + hh)], fill=fill, color=color, width=st.CTRL)


def book(c, x0, y0, w=0.5, h=0.12, fill="muted!45"):
    """A closed book lying flat, with its lower left corner at (x0, y0)."""
    st = _style()
    c.rounded_rect(x0, y0, x0 + w, y0 + h, 0.012, color="ink", width=st.CTRL, fill=fill)
    c.path([(x0 + 0.04 * w, y0 + 0.3 * h), (x0 + 0.97 * w, y0 + 0.3 * h)], color="ink", width=st.AXIS)
