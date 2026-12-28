"""S15, Chapter 7 (Conservation of momentum), section 07, the ballistic pendulum: the numbers of the text, checked,
and the sizes that its two figures share. Run this file to print the numbers.

The cases:

- ex:mom-robins (fig:mom-ballistic, fig:mom-robins): Robins's musket ball, from New Principles of Gunnery (1742),
  Prop. VIII, read in the edition of 1805 (refs/robins1742.yaml). Robins gives a ball of 1/12 pound; the mass of
  his iron pendulum that acts at the centre of the wood, 42 pounds and half an ounce (the whole pendulum weighed
  56 pounds 3 ounces); the centre of the wood 66 inches below the axis; and a chord of nearly 16 inches there (the
  ribbon, 71 1/8 inches below the axis, drew out 17 1/4 inches). He found the swing at nearly 3 1/4 feet per
  second, the factor 505, and 1641 feet per second for the ball;
- the wrong speed from kinetic energy across the hit;
- the answers of chk:mom-ballistic-pendulum.

The old units are converted with the exact factors of the pound (0.45359237 kg) and the inch (0.0254 m).
"""

import math

G = 9.81                                          # \const{g}, as in S14
LB, OZ, INCH, FOOT = 0.45359237, 0.45359237 / 16, 0.0254, 0.3048

# ------------------------------------------------------------------------------------------- Robins's readings
R_M = LB / 12                                     # the ball, 1/12 pound
R_MM = 42 * LB + 0.5 * OZ                         # the mass that acts at the centre of the wood
R_WHOLE = 56 * LB + 3 * OZ                        # the whole pendulum
R_L = 66 * INCH                                   # the centre of the wood below the axis
R_C = 16 * INCH                                   # the chord there
R_C_RIBBON, R_L_RIBBON = 17.25 * INCH, (71 + 1 / 8) * INCH
assert abs(R_C_RIBBON * R_L / R_L_RIBBON - R_C) < 0.001 * R_C      # "nearly 16 inches"
assert f"{R_M:.5f}" == "0.03780" and f"{R_M * 1000:.2f}" == "37.80"
assert f"{R_MM:.3f}" == "19.065" and f"{R_WHOLE:.1f}" == "25.5"
assert f"{R_L:.4f}" == "1.6764" and f"{R_C:.4f}" == "0.4064"
assert abs(R_MM / R_M - 504.375) < 1e-9        # Robins: the ball is 1/504 of that mass

# the height from the chord: x^2 + (L - h)^2 = L^2 and c^2 = x^2 + h^2 give c^2 = 2 L h
R_H = R_C ** 2 / (2 * R_L)
_x = math.sqrt(R_L ** 2 - (R_L - R_H) ** 2)
assert abs(_x ** 2 + R_H ** 2 - R_C ** 2) < 1e-12
assert abs(R_H / INCH - 16 ** 2 / 132) < 1e-12 and f"{R_H / INCH:.5f}" == "1.93939"   # Robins's versed sine
R_TH = math.degrees(2 * math.asin(R_C / (2 * R_L)))                 # the angle of the swing
assert abs(R_L * (1 - math.cos(math.radians(R_TH))) - R_H) < 1e-12  # eq:cen-pendulum-height agrees
assert f"{R_H:.5f}" == "0.04926" and f"{R_TH:.0f}" == "14"

R_VP = math.sqrt(2 * G * R_H)                     # the swing, just after the hit
R_F = (R_M + R_MM) / R_M                          # the factor of eq:mom-ballistic
R_V = R_F * R_VP                                  # eq:mom-ballistic
assert f"{R_VP:.4f}" == "0.9831" and f"{R_F:.1f}" == "505.4" and f"{R_V:.1f}" == "496.8"
assert f"{R_V:.0f}" == "497" and f"{R_V / FOOT:.0f}" == "1630"
assert f"{R_VP / FOOT:.2f}" == "3.23"            # Robins rounded it to 3 1/4 feet per second
# the same from the printed inputs and steps
assert f"{0.04926:.5f}" == f"{0.4064 ** 2 / (2 * 1.6764):.5f}"
assert f"{math.sqrt(2 * G * 0.04926):.4f}" == "0.9831"
assert f"{(0.03780 + 19.065) / 0.03780:.1f}" == "505.4" and f"{505.4 * 0.9831:.0f}" == "497"
# the estimate: a factor near 500 and a swing near 1 m/s
assert abs(R_F - 500) < 10 and abs(R_VP - 1) < 0.05 and abs(R_V - 500) < 10

ROBINS_FTS = 3.25 * 505                           # his 1641 feet per second
assert f"{ROBINS_FTS:.0f}" == "1641" and f"{ROBINS_FTS * FOOT:.0f}" == "500"

# the kinetic energy: the hit keeps m/(m+M) of it (sec:mom-sticky)
R_K = 0.5 * R_M * R_V ** 2
R_KP = 0.5 * (R_M + R_MM) * R_VP ** 2
assert abs(R_KP / R_K - R_M / (R_M + R_MM)) < 1e-12
assert f"{R_K / 1000:.2f}" == "4.67" and f"{R_KP:.2f}" == "9.23" and f"{100 * R_KP / R_K:.1f}" == "0.2"
assert f"{0.5 * 0.03780 * 497 ** 2 / 1000:.2f}" == "4.67" and f"{0.5 * 19.10 * 0.983 ** 2:.2f}" == "9.23"
assert abs(R_KP - (R_M + R_MM) * G * R_H) < 1e-12                  # the swing turns K' into U_g

# the wrong method: kinetic energy across the hit, (1/2) m v^2 = (1/2)(m + M) v'^2
R_VW = math.sqrt(R_F) * R_VP
assert f"{R_VW:.1f}" == "22.1" and f"{math.sqrt(505.4) * 0.9831:.1f}" == "22.1"
assert R_V / R_VW > 20 and abs(R_V / R_VW - math.sqrt(R_F)) < 1e-12

# limiting case: a block of no mass gives v = sqrt(2 g h)
assert (R_M + 0.0) / R_M * R_VP == R_VP

# ------------------------------------------------------------------------------------------- the checks
# 2: a ball of 0.010 kg sticks in a block of 1.99 kg, which rises 0.050 m
Q_M, Q_MM, Q_H = 0.010, 1.99, 0.050
Q_VP = math.sqrt(2 * G * Q_H)
Q_F = (Q_M + Q_MM) / Q_M
Q_V = Q_F * Q_VP
assert abs(Q_F - 200) < 1e-9
assert f"{Q_VP:.3f}" == "0.990" and f"{Q_V:.0f}" == "198"
# 3: the share of K kept
Q_SHARE = Q_M / (Q_M + Q_MM)
assert abs(Q_SHARE - 0.005) < 1e-12
assert abs(0.5 * (Q_M + Q_MM) * Q_VP ** 2 / (0.5 * Q_M * Q_V ** 2) - Q_SHARE) < 1e-12
# 4: the wrong speed from kinetic energy across the hit
Q_VW = math.sqrt(Q_F) * Q_VP
assert f"{Q_VW:.1f}" == "14.0"
# 5: a ball of twice the mass at the same speed: v' nearly doubles, h nearly 4 times, c nearly 2 times
Q_VP2 = 2 * Q_M * Q_V / (2 * Q_M + Q_MM)
Q_HR = (Q_VP2 / Q_VP) ** 2
assert f"{Q_VP2 / Q_VP:.2f}" == "1.99" and f"{Q_HR:.2f}" == "3.96" and f"{math.sqrt(Q_HR):.2f}" == "1.99"

CHK = {
    2: (round(Q_VP, 3), round(Q_V)),
    3: Q_SHARE,
    4: round(Q_VW, 1),
    5: (round(Q_VP2 / Q_VP, 2), round(Q_HR, 2)),
}

# ------------------------------------------------------------------------------------------- the drawings
TH_DRAW = 35.0      # the swing in fig:mom-ballistic, larger than Robins's 14 degrees so that h can be seen
PHI_DRAW = 16.0     # the swing in fig:mom-robins
assert TH_DRAW > R_TH and PHI_DRAW > R_TH

if __name__ == "__main__":
    print(f"Robins: m = {R_M:.6f} kg ({R_M * 1000:.2f} g), M = {R_MM:.4f} kg, whole pendulum {R_WHOLE:.3f} kg, "
          f"M/m = {R_MM / R_M:.3f}")
    print(f"L = {R_L:.4f} m, c = {R_C:.4f} m (ribbon scaled: {R_C_RIBBON * R_L / R_L_RIBBON / INCH:.3f} in), "
          f"h = c^2/(2L) = {R_H:.6f} m = {R_H / INCH:.5f} in, swing {R_TH:.2f} deg")
    print(f"v' = {R_VP:.5f} m/s = {R_VP / FOOT:.4f} ft/s, (m+M)/m = {R_F:.3f}, v = {R_V:.2f} m/s = "
          f"{R_V / FOOT:.1f} ft/s")
    print(f"Robins: 3.25 x 505 = {ROBINS_FTS:.2f} ft/s = {ROBINS_FTS * FOOT:.2f} m/s")
    print(f"K = {R_K:.1f} J, K' = {R_KP:.3f} J, K'/K = {100 * R_KP / R_K:.4f} %")
    print(f"wrong (energy across the hit): v = {R_VW:.3f} m/s, {R_V / R_VW:.1f} times too small")
    print("chk ballistic pendulum", CHK)
