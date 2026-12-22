"""T1, Chapter 1: the curves that several figures of the chapter share.

- A platinum sensor of the standard IEC 60751 above 0 °C: R = R0 (1 + A t + B t^2), R0 = 100 ohm,
  A = 3.9083e-3 /K, B = -5.775e-7 /K^2.
- A thermocouple of type K, the reference function of NIST Monograph 175 (Burns and others 1993) for 0 to 1372 °C,
  in millivolts, with the free ends at 0 °C: a polynomial of degree 9 plus a0 exp(a1 (t - a2)^2).
- A thermistor with beta = 3950 K and 10 kilohm at 25 °C: R = R25 exp(beta (1/T - 1/T25)).
- The reading of a two-point scale of a property X(t): 100 (X(t) - X(0)) / (X(100) - X(0)).
- The density of water at one standard atmosphere, Tanaka and others (2001), in g/cm^3.
- The second virial coefficients B of five gases at 273.15 K and 373.15 K in cm^3/mol (Dymond and Smith 1980),
  and the reading T* of a constant-volume gas thermometer in a bath at 373.15 K when it is filled to p_tp at the triple
  point: T* = 373.15 (1 + (B(373) - B(273)) p_tp / (R 273.16)), to first order in the pressure.
"""

import math

T0 = 273.15                       # K, the kelvin temperature of 0 °C
TTP = 273.16                      # K, the triple point of water
RGAS = 8.314462618                # J/(mol K)

R0, A_PT, B_PT = 100.0, 3.9083e-3, -5.775e-7

K_C = [-0.176004136860e-01, 0.389212049750e-01, 0.185587700320e-04, -0.994575928740e-07, 0.318409457190e-09,
       -0.560728448890e-12, 0.560750590590e-15, -0.320207200030e-18, 0.971511471520e-22, -0.121047212750e-25]
K_A = (0.1185976, -0.0001183432, 126.9686)

BETA, R25, T25 = 3950.0, 10.0, 298.15

VIRIAL = {"helium": (11.8, 11.3), "hydrogen": (13.7, 15.2), "nitrogen": (-10.5, 6.2), "oxygen": (-22.0, -3.7),
          "carbon dioxide": (-149.0, -72.0)}


def pt_r(t: float) -> float:
    """The resistance of a Pt100 sensor at t °C, in ohms."""
    return R0 * (1 + A_PT * t + B_PT * t * t)


def k_emf(t: float) -> float:
    """The voltage of a type K thermocouple at t °C with the free ends at 0 °C, in millivolts."""
    return sum(c * t ** i for i, c in enumerate(K_C)) + K_A[0] * math.exp(K_A[1] * (t - K_A[2]) ** 2)


def th_r(t: float) -> float:
    """The resistance of the thermistor at t °C, in kilohms."""
    return R25 * math.exp(BETA * (1 / (t + T0) - 1 / T25))


def th_lnr(t: float) -> float:
    return math.log(th_r(t))


def two_point(f, t: float) -> float:
    """The reading at t °C of the two-point scale of the property f."""
    return 100 * (f(t) - f(0.0)) / (f(100.0) - f(0.0))


def water_rho(t: float) -> float:
    """The density of water at t °C and 101.325 kPa, in g/cm^3 (Tanaka and others 2001)."""
    a1, a2, a3, a4, a5 = -3.983035, 301.797, 522528.9, 69.34881, 999.974950
    return a5 * (1 - (t + a1) ** 2 * (t + a2) / (a3 * (t + a4))) / 1000


def gas_reading(gas: str, ptp_kpa: float) -> float:
    """The reading T* in K of a gas thermometer in a bath at 373.15 K, filled to ptp_kpa at the triple point."""
    bi, bs = VIRIAL[gas]
    return 373.15 * (1 + (bs - bi) * 1e-6 * ptp_kpa * 1e3 / (RGAS * TTP))


assert round(two_point(pt_r, 50.0), 2) == 50.37 and round(two_point(k_emf, 50.0), 2) == 49.39
assert round(k_emf(50.0), 3) == 2.023 and round(k_emf(100.0), 3) == 4.096
assert round(th_r(0.0), 2) == 33.62 and round(th_r(100.0), 3) == 0.698 and round(two_point(th_r, 50.0), 1) == 91.2
assert round(two_point(th_lnr, 50.0), 1) == 57.7
TABLE = {"helium": (373.142, 373.146, 373.148), "hydrogen": (373.175, 373.162, 373.156),
         "nitrogen": (373.424, 373.287, 373.219), "oxygen": (373.451, 373.300, 373.225),
         "carbon dioxide": (374.415, 373.783, 373.466)}
for _g, _row in TABLE.items():
    assert all(abs(gas_reading(_g, p) - v) < 0.0006 for p, v in zip((100, 50, 25), _row)), _g
