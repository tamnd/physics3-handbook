"""S14, Chapter 12, sections 4 to 6 (part W2): the numbers of 04-spr-materials, 05-spr-wire-lab and
06-spr-misconceptions, shared by the figures s14-12-... of these sections. The lab readings are SIMULATED. Run this file
to print every number that the text gives; the asserts check the numbers as printed in the text. g is \\const{g},
9.81 m/s^2.

YOUNG'S MODULUS (tbl in sec:spr-materials, fig:spr-moduli): steel 200, copper 110, aluminium 70, bone (in tension)
16, nylon 5 and tendon 1 GPa. Steel, copper and aluminium from ling2016, Section 12.3, Table 12.1 (20.0, 11.0 and
7.0 x 10^10 Pa; bone in tension 1.6 x 10^10 Pa); nylon and tendon from urone2022, Section 5.3, Table 5.3 (5 and
1 x 10^9 N/m^2; steel 210, aluminium 70, bone in tension 16 x 10^9). The figure draws them as bars on a log axis.

STEEL WIRE (ex:spr-steel-wire, fig:spr-wire, the still of the moving figure spr-wire): L = 2.0 m, d = 0.50 mm,
F = 50 N, E = 200 GPa. A = pi (d/2)^2 = 1.963e-7 m^2, stress 2.546e8 Pa, strain 1.273e-3, extension 2.546 mm, about
2.5 mm. The wire acts as a spring with k = E A / L = 19 635 N/m. With E = 210 GPa the extension is 2.42 mm.

THICK AND THIN (fig:spr-thick-thin): a model, no numbers. A wire is a bundle of chains of atoms joined by springs.
(a) two chains of two links; (b) four chains of two links (twice the area): each chain carries half as much, so the
wire stretches half as much; (c) two chains of four links (twice the length): each link stretches as in (a), so the
wire stretches twice as much. Drawn to scale with a natural link LINK and a stretch EXT of each link of (a).

COPPER (fig:spr-copper): the stress-strain graph of copper to the break, SKETCHED: a shape, not data, not to scale.

LAB (lab:spr-wire-modulus, SIMULATED): nylon fishing line, the spool says 0.60 mm and a strength of 15 kg. A
micrometer reads 0.60 mm at five places, and it reads to 0.01 mm: d = 0.60 +- 0.01 mm (1.7 percent, so 3.3 percent
in the area). L = 2.00 +- 0.01 m from the knot to the mark. A light bucket of 0.20 kg keeps the line straight; the
extension is read from the mark with the empty bucket. Bags of water of 0.500 kg each (a kitchen scale reads them to
1 g), one to five, so the loads are n x 4.905 N. The line has E = 4.0 GPa (the true value of the simulation), so
k = E A / L = 565.5 N/m and each bag stretches it by 8.67 mm. Each reading of the mark on the ruler has a normal
scatter of 0.4 mm and is rounded to 1 mm; the readings on the way down (bags taken out one by one) are 0.8 mm larger
on average, because the line creeps (CREEP). numpy default_rng(1205). The extension of each load is the mean of the
reading up and the reading down; each extension is sure to 1 mm (two ruler readings to half a millimetre each). The
best line through the origin of extension against load (least squares), and the steepest and least steep lines
through the origin and all the error bars. E = L / (A s) from the slope s. Uncertainty: the percentages of the slope,
of L and twice that of d add. The largest load (five bags and the bucket, 2.70 kg) gives a stress of 94 MPa, under a
fifth of the stated strength (15 kg on the same area: 520 MPa).

MIS (06, fig:spr-mis-thick): two steel wires 2.0 m long, 0.50 mm and 1.00 mm across, under 0 to 40 N in steps of
10 N (COMPUTED from Delta L = F L / (E A) with E = 200 GPa; the largest stress, 204 MPa, stays below the 255 MPa of
the example): (a) the extension against the load: two lines, the thick wire four times as stiff; (b) the stress
against the strain: all points on the one line of slope E = 200 GPa. A copper wire 1.00 mm across (MIS_K_CU) is 2.2
times as stiff as the thin steel wire, though copper has the smaller modulus.
"""
import math

import numpy as np

G = 9.81                 # m/s^2, \const{g}

# ------------------------------------------------------------------------------------------------ 04: moduli
GPA = 1e9
MODULI = [("steel", 200), ("copper", 110), ("aluminium", 70), ("bone (tension)", 16), ("nylon", 5), ("tendon", 1)]
STEEL_URONE = 210        # GPa, urone2022 Table 5.3

# ------------------------------------------------------------------------------------------------ 04: the steel wire
W_L = 2.0                # m
W_D = 0.50e-3            # m
W_F = 50.0               # N
W_E = 200 * GPA          # Pa
W_A = math.pi * (W_D / 2) ** 2
W_STRESS = W_F / W_A
W_STRAIN = W_STRESS / W_E
W_DL = W_STRAIN * W_L
W_DL2 = W_F * W_L / (W_E * W_A)
W_K = W_E * W_A / W_L
W_DL_URONE = W_F * W_L / (STEEL_URONE * GPA * W_A)
W_BREAK = 2.0e9          # Pa, the breaking stress of the strongest steels, ling2016 Section 12.4

# the estimate of the example: A about 3 x (0.25 mm)^2
EST_A = 3 * (0.25e-3) ** 2

# ------------------------------------------------------------------------------------------------ 04: thick and thin
LINK = 0.42              # units of the drawing, a link at rest
EXT = 0.15               # the stretch of each link in (a)

# ------------------------------------------------------------------------------------------------ 05: the lab (SIMULATED)
SEED = 1205
L_LINE = 2.00            # m
L_U = 0.01               # m
D_LINE = 0.60e-3         # m
D_U = 0.01e-3            # m
A_LINE = math.pi * (D_LINE / 2) ** 2
E_TRUE = 4.0 * GPA       # Pa
K_TRUE = E_TRUE * A_LINE / L_LINE
M_BAG = 0.500            # kg
M_BUCKET = 0.20          # kg
STRENGTH_KG = 15         # kg, on the spool
NB = [0, 1, 2, 3, 4, 5]
LOADS = [n * M_BAG * G for n in NB]                    # N
READ_SD = 0.4            # mm
CREEP = 0.8              # mm
UNC = 1.0                # mm, the uncertainty of each extension
R0 = 412                 # mm, the reading of the mark with the empty bucket (on the ruler)

_rng = np.random.default_rng(SEED)
EXT_TRUE = [F / K_TRUE * 1e3 for F in LOADS]          # mm
UP = [0] + [int(round(R0 + e + _rng.normal(0.0, READ_SD))) - R0 for e in EXT_TRUE[1:]]
DOWN = [int(round(R0 + e + CREEP + _rng.normal(0.0, READ_SD))) - R0 for e in EXT_TRUE]
DOWN[-1] = UP[-1]        # the top reading is the same reading: the last bag in is the first bag out
MEAN = [(u + d) / 2 for u, d in zip(UP, DOWN)]        # mm

FX = LOADS[1:]
FY = MEAN[1:]
S = sum(x * y for x, y in zip(FX, FY)) / sum(x * x for x in FX)        # mm/N
S_HI = min((y + UNC) / x for x, y in zip(FX, FY))
S_LO = max((y - UNC) / x for x, y in zip(FX, FY))


def modulus(s_mm_per_n, L=L_LINE, A=A_LINE):
    """E (Pa) from the slope s of extension against load, in mm/N."""
    return L / (A * s_mm_per_n * 1e-3)


E_FIT = modulus(S)
E_LO, E_HI = modulus(S_HI), modulus(S_LO)

# the stress at the largest load, and the strength of the line
M_TOP = NB[-1] * M_BAG + M_BUCKET
STRESS_TOP = M_TOP * G / A_LINE
STRESS_BREAK = STRENGTH_KG * G / A_LINE

# ------------------------------------------------------------------------------------------------ 06: two steel wires
MIS_F = [0, 10, 20, 30, 40]                               # N
MIS_D = [0.50e-3, 1.00e-3]                                # m
MIS_A = [math.pi * (d / 2) ** 2 for d in MIS_D]
MIS_DL = [[F * W_L / (W_E * a) * 1e3 for F in MIS_F] for a in MIS_A]     # mm
MIS_STRESS = [[F / a / 1e6 for F in MIS_F] for a in MIS_A]               # MPa
MIS_STRAIN = [[d / (W_L * 1e3) * 1e3 for d in row] for row in MIS_DL]    # in units of 10^-3
MIS_K = [W_E * a / W_L for a in MIS_A]                                   # N/m
MIS_K_CU = 110 * GPA * MIS_A[1] / W_L                                    # N/m, copper 1.00 mm across


# ------------------------------------------------------------------------------------------------ drawing
def chain(c, x, y0, links, ext, link=LINK, r=0.045, coils=3):
    """A chain of atoms hanging from the ceiling at (x, y0): links springs, each link long plus ext. Gives back the
    lowest atom (x, y)."""
    from phb.figlib import style
    from phb.figlib import physics as ph
    pts = [(x, y0 - k * (link + ext)) for k in range(links + 1)]
    for p, q in zip(pts, pts[1:]):
        ph.spring(c, p, q, coils=coils, width=0.07, lead=0.05, color="muted")
    for p in pts[1:]:
        c.circle(p, r, color="ink", width=style.CTRL, fill="muted!45")
    return pts[-1]


# ------------------------------------------------------------------------------------------------ checks of the text
assert f"{W_A:.3e}" == "1.963e-07" and f"{EST_A:.1e}" == "1.9e-07"
assert f"{W_STRESS:.3e}" == "2.546e+08" and f"{W_STRAIN:.3e}" == "1.273e-03"
assert f"{W_DL * 1e3:.2f}" == "2.55" and f"{W_DL * 1e3:.1f}" == "2.5" and abs(W_DL - W_DL2) < 1e-15
assert f"{W_DL_URONE * 1e3:.2f}" == "2.43" and round(W_K) == 19635
assert round(W_BREAK / W_STRESS) == 8
assert f"{A_LINE:.3e}" == "2.827e-07" and f"{K_TRUE:.1f}" == "565.5"
assert f"{M_BAG * G / K_TRUE * 1e3:.2f}" == "8.67"
assert f"{STRESS_TOP / 1e6:.0f}" == "94" and f"{STRESS_BREAK / 1e6:.0f}" == "520"
assert M_TOP <= STRENGTH_KG / 5 and f"{STRESS_TOP / E_TRUE * 100:.1f}" == "2.3"
assert UP == [0, 9, 17, 26, 35, 43] and DOWN == [1, 9, 18, 27, 36, 43], (UP, DOWN)
assert [f"{F:.3f}" for F in LOADS] == ["0.000", "4.905", "9.810", "14.715", "19.620", "24.525"]
assert f"{S:.3f} {S_HI:.3f} {S_LO:.3f}" == "1.781 1.794 1.758", (S, S_HI, S_LO)
_A_P = 2.827e-7          # m^2, as printed
assert f"{math.pi * 0.30e-3 ** 2:.3e}" == "2.827e-07"
assert f"{2.00 / (_A_P * 1.781e-3) / GPA:.3f}" == "3.972" and f"{1 / 1.781e-3:.0f}" == "561"
assert f"{2.00 / (_A_P * 1.794e-3) / GPA:.3f}" == "3.943" and f"{2.00 / (_A_P * 1.758e-3) / GPA:.3f}" == "4.024"
assert f"{(4.024 - 3.943) / 2:.3f}" == "0.040" and f"{0.040 / 3.972 * 100:.1f}" == "1.0"
assert f"{0.01 / 2.00 * 100:.1f}" == "0.5" and f"{0.01 / 0.60 * 100:.1f}" == "1.7" and f"{2 * 0.01 / 0.60 * 100:.1f}" == "3.3"
assert f"{1.0 + 0.5 + 3.3:.1f}" == "4.8" and f"{0.048 * 3.972:.2f}" == "0.19"
assert f"{MIS_DL[0][-1]:.2f} {MIS_DL[1][-1]:.2f}" == "2.04 0.51" and f"{MIS_STRESS[1][-1]:.0f}" == "51"
assert f"{MIS_STRESS[0][1]:.0f}" == "51" and f"{MIS_STRESS[0][-1]:.0f}" == "204"
assert round(MIS_K[0]) == 19635 and round(MIS_K[1]) == 78540 and round(MIS_K_CU) == 43197
assert f"{MIS_K_CU / MIS_K[0]:.1f}" == "2.2" and f"{43.0 / 9.0:.1f}" == "4.8"


if __name__ == "__main__":
    print("moduli (GPa):", MODULI, "ratio steel/tendon", 200 / 1, "copper/nylon", 110 / 5)
    print(f"steel wire: A {W_A:.4e} m^2 (estimate {EST_A:.2e}), stress {W_STRESS:.4e} Pa, strain {W_STRAIN:.4e}, "
          f"dL {W_DL * 1e3:.4f} mm (E 210: {W_DL_URONE * 1e3:.4f}), k {W_K:.1f} N/m, break/stress {W_BREAK / W_STRESS:.2f}")
    print(f"estimate: stress {50 / EST_A:.3e}, strain {50 / EST_A / 2e11:.3e}, dL {50 / EST_A / 2e11 * 2 * 1e3:.3f} mm")
    print(f"line: A {A_LINE:.4e} m^2, k true {K_TRUE:.2f} N/m, per bag {M_BAG * G / K_TRUE * 1e3:.3f} mm")
    print(f"top load {M_TOP:.2f} kg, stress {STRESS_TOP / 1e6:.2f} MPa, strength {STRESS_BREAK / 1e6:.1f} MPa, "
          f"strain at top {STRESS_TOP / E_TRUE * 100:.2f} %")
    for n, F, e, u, d, m in zip(NB, LOADS, EXT_TRUE, UP, DOWN, MEAN):
        print(f"n={n} F={F:.3f} N true {e:.3f} mm up {u} down {d} mean {m:.1f}")
    print(f"slope {S:.5f} mm/N (hi {S_HI:.5f}, lo {S_LO:.5f}); true {1e3 / K_TRUE:.5f}")
    print(f"k {1e3 / S:.2f} N/m; E fit {E_FIT / GPA:.4f} GPa (from steep {E_LO / GPA:.4f}, from shallow {E_HI / GPA:.4f})")
    ps = (S_HI - S_LO) / 2 / S * 100
    print(f"slope half range {(S_HI - S_LO) / 2:.5f} mm/N = {ps:.2f} %; L {L_U / L_LINE * 100:.2f} %; "
          f"d {D_U / D_LINE * 100:.2f} %, A {2 * D_U / D_LINE * 100:.2f} %")
    print("mis thin/thick dL (mm):", [[round(x, 3) for x in r] for r in MIS_DL])
    print("mis stress (MPa):", [[round(x, 1) for x in r] for r in MIS_STRESS])
    print("mis strain (1e-3):", [[round(x, 4) for x in r] for r in MIS_STRAIN])
    print("mis k steel thin/thick, copper thick (N/m):", [round(k) for k in MIS_K], round(MIS_K_CU),
          "ratio cu/thin", round(MIS_K_CU / MIS_K[0], 3))
