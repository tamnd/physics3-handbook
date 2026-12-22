"""Q1, Chapter 4, part 2: the shared numbers of the figures of sections 4 to 7 of The photoelectric effect.

Millikan's Table I for sodium comes from data/Q1/millikan1916 (with the misprint of the line 4339 corrected), the
solar spectrum from data/Q1/solar-am0. The LED record is the simulated sample record of lab:pho-led-planck, as
printed in the text; it is not a measurement.
"""

from __future__ import annotations

import math

from _q1_03 import rows
from _q1_04 import E, H, H_E, HC

C = 299792458.0                 # m/s, exact
E_MILLIKAN = 1.5924e-19         # C, Millikan's e of 1913, 4.774e-10 esu
V_CONTACT = 2.51                # V, the contact potential of Millikan's sodium and copper


def lsq(xs, ys):
    """The least-squares line y = a + b x with eq:pho-lsq and eq:pho-lsq-errors: a, b, sigma_a, sigma_b, cov(a, b),
    s and the residuals."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True)) / sxx
    a = my - b * mx
    res = [y - a - b * x for x, y in zip(xs, ys, strict=True)]
    s = math.sqrt(sum(r * r for r in res) / (n - 2)) if n > 2 else 0.0
    return a, b, s * math.sqrt(1 / n + mx * mx / sxx), s / math.sqrt(sxx), -mx * s * s / sxx, s, res


def millikan() -> list[tuple[int, float, list[tuple[float, float]]]]:
    """The lines of Table I: the name (angstrom), the wavelength in air (angstrom) and the readings (P in volts,
    deflection in mm)."""
    out: dict[int, tuple[float, list]] = {}
    for r in rows("millikan1916", "table1"):
        line = int(r["line_A"])
        out.setdefault(line, (float(r["wavelength_air_A"]), []))[1].append(
            (float(r["potential_V"]), float(r["deflection_mm"])))
    return [(k, lam, pts) for k, (lam, pts) in out.items()]


LINES = millikan()


def end_line(pts):
    """The least-squares line of the square root of the deflection against P: (intercept, slope, P_s)."""
    a, b, *_ = lsq([p for p, _ in pts], [math.sqrt(d) for _, d in pts])
    return a, b, -a / b


ENDS = [end_line(pts) for _, _, pts in LINES]
PS = [e[2] for e in ENDS]                                       # V, the stopping readings
NU = [C / (lam * 1e-10) / 1e14 for _, lam, _ in LINES]          # 1e14 Hz
FIT = lsq(NU, PS)                                               # a (V), b (V per 1e14 Hz), ...

assert [k for k, _, _ in LINES] == [5461, 4339, 4047, 3650, 3126, 2535]
assert [f"{p:+.3f}" for p in PS] == ["-2.029", "-1.462", "-1.294", "-0.887", "-0.332", "+0.595"], PS
assert [f"{v:.4f}" for v in NU] == ["5.4900", "6.9086", "7.4081", "8.2130", "9.5918", "11.8275"]
assert f"{FIT[1] * 1e-14:.4e}" == "4.1712e-15" and f"{FIT[3] * 1e-14:.2e}" == "5.65e-17" and f"{FIT[0]:.3f}" == "-4.339"
assert f"{FIT[5]:.3f}" == "0.028" and f"{-FIT[0] / FIT[1]:.2f}" == "10.40"
assert f"{E * FIT[1] * 1e-14 / 1e-34:.3f}" == "6.683" and f"{E_MILLIKAN * FIT[1] * 1e-14 / 1e-34:.3f}" == "6.642"


def band(x: float) -> float:
    """One standard error of the fitted line at the frequency x (1e14 Hz), with the covariance of a and b."""
    _, _, sa, sb, cov, _, _ = FIT
    return math.sqrt(sa * sa + 2 * x * cov + x * x * sb * sb)


# The simulated sample record of lab:pho-led-planck: name, measured peak (nm), V_b (V) for the six resistors
LED_R = (10000, 4700, 2200, 1000, 470, 220)
LED_V5 = 4.961
LEDS = (("red", 631, (1.743, 1.787, 1.826, 1.885, 1.948, 2.041)),
        ("orange", 606, (1.816, 1.851, 1.899, 1.948, 2.012, 2.104)),
        ("yellow", 589, (1.865, 1.904, 1.948, 2.007, 2.070, 2.158)),
        ("green", 523, (2.300, 2.358, 2.422, 2.505, 2.583, 2.695)),
        ("blue", 469, (2.495, 2.554, 2.612, 2.686, 2.773, 2.886)),
        ("violet", 406, (2.861, 2.920, 2.988, 3.052, 3.130, 3.232)))


def led_current(vb: float, r: float) -> float:
    """The current (mA) of eq:pho-led-current."""
    return (LED_V5 - vb) / r * 1e3


def turn_on(vbs, at: float = 1.0) -> float:
    """The turn-on voltage at the current `at` (mA), on a straight line in ln I between the two readings."""
    pts = sorted((led_current(v, r), v) for v, r in zip(vbs, LED_R, strict=True))
    for (i1, v1), (i2, v2) in zip(pts, pts[1:], strict=False):
        if i1 <= at <= i2:
            return v1 + (v2 - v1) * math.log(at / i1) / math.log(i2 / i1)
    raise ValueError(at)


VON = [turn_on(v) for _, _, v in LEDS]
LED_NU = [C / (lam * 1e-9) / 1e14 for _, lam, _ in LEDS]       # 1e14 Hz
LED_FIT = lsq(LED_NU, VON)

assert [f"{v:.3f}" for v in VON] == ["1.808", "1.878", "1.929", "2.410", "2.607", "2.997"]
assert f"{LED_FIT[1] * 1e-14:.3e}" == "4.665e-15" and f"{LED_FIT[3] * 1e-14:.2e}" == "3.42e-16"
assert f"{LED_FIT[0]:.3f}" == "-0.395" and f"{E * LED_FIT[1] * 1e-14 / 1e-34:.2f}" == "7.47"
assert [f"{r:+.3f}" for r in LED_FIT[6]] == ["-0.014", "-0.035", "-0.050", "+0.131", "+0.020", "-0.052"]


def seeing(n: int, a: float) -> float:
    """The probability eq:pho-seeing of at least n absorbed photons when the mean is a."""
    term, total = math.exp(-a), 0.0
    for k in range(n):
        total += term
        term *= a / (k + 1)
    return 1 - total


assert f"{seeing(6, 9.6):.3f}" == "0.916" and f"{seeing(6, 4.8):.3f}" == "0.349"
assert f"{HC / 510:.3f}" == "2.431" and f"{H / E:.4e}" == f"{H_E:.4e}"


def wavy(c, p, q, color: str = "accent", amp: float = 0.06, waves: float = 4.0, width: float = 0.5):
    """A wavy arrow of light from p to q, drawn on the canvas c: a sine wave along the line, with a straight tip."""
    dx, dy = q[0] - p[0], q[1] - p[1]
    ln = math.hypot(dx, dy)
    nx, ny = -dy / ln, dx / ln
    m = 48
    pts = [(p[0] + dx * s / m + amp * nx * math.sin(2 * math.pi * waves * s / m),
            p[1] + dy * s / m + amp * ny * math.sin(2 * math.pi * waves * s / m)) for s in range(m + 1)]
    c.path(pts[:-5], color=color, width=width)
    c.arrow(pts[-6], q, color=color, width=width)
