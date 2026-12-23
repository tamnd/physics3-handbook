"""Write the extract of the seven tables of Geiger and Marsden (1913), alpha scattering, and check it.

Source: H. Geiger and E. Marsden, "The laws of deflexion of alpha particles through large angles", Philosophical
Magazine, series 6, 25, 604-623 (1913), doi:10.1080/14786440408634197. The values below were typed from a scan of
the volume at the Internet Archive (item londonedinburg6251913lond; pages 609, 610, 615, 617, 619 and 620 are the
leaves n626, n627, n632, n634, n636 and n637) on 2026-12-23 and read twice against the scan.

The seven tables:
  I    silver, one set of counts at six angles (page 609): counts per minute without and with the foil, the
       difference, the difference divided by the decay factor 0.683, 1/sin^4(phi/2) and N sin^4(phi/2).
  II   silver and gold, the collected counts against the angle phi from 5 to 150 degrees, in two series with
       different foils and diaphragms (page 610). Only ratios within one series can be compared.
  III  gold, counts per minute against the thickness T of the foil in cm of air equivalent (page 615).
  IV   five metals, one set with Ra C (page 617): atomic weight A, air equivalent, counts per minute, counts per cm
       of air equivalent, A^(3/2) and their ratio.
  V    six metals, the collected results with Ra C (page 617): the total counted, A^(3/2) and the ratio, in units of
       the authors' choice.
  VI   seven substances, the collected results with radium emanation (page 619): the air equivalents of the foils,
       the total counted, the count N at the same angle and the same air equivalent, A^(3/2) and N / A^(3/2).
  VII  silver or gold, the counts per minute against the range R of the alpha particles after sheets of mica
       (page 620), with 1/v^4 from v^3 = a R and the product N v^4.
The extract keeps every number as printed. Three printed values do not follow from the other columns to the
rounding of the table, and fetch.py keeps them and states them in conditions.json: Table IV aluminium ratio 0.24
(34.6 / 141 = 0.245), Table VI gold ratio 0.85 (2400 / 2770 = 0.866), and Table VII sheet 3, 1/v^4 = 1.91
((5.5 / 3.32)^(4/3) = 1.96).

Run: python3 -I fetch.py           writes the CSV files of extract/, extract/conditions.json and SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the tables, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")

# Table I: phi (deg), without foil, with foil, corrected, corrected for decay N, 1/sin^4, N sin^4 (per minute)
T1 = [
    ("150", "0.2", "4.95", "4.75", "6.95", "1.15", "6.0"), ("135", "2.6", "8.3", "5.7", "8.35", "1.38", "6.1"),
    ("120", "3.8", "10.3", "6.5", "9.5", "1.79", "5.3"), ("105", "0.6", "10.6", "10.0", "14.6", "2.53", "5.8"),
    ("75", "0.0", "28.6", "28.6", "41.9", "7.25", "5.8"), ("60", "0.3", "69.2", "68.9", "101", "16.0", "6.3"),
]
# Table II: series, phi (deg), 1/sin^4, silver N, silver N sin^4, gold N, gold N sin^4 ("" where not measured)
T2 = [
    (1, "150", "1.15", "22.2", "19.3", "33.1", "28.8"), (1, "135", "1.38", "27.4", "19.8", "43.0", "31.2"),
    (1, "120", "1.79", "33.0", "18.4", "51.9", "29.0"), (1, "105", "2.53", "47.3", "18.7", "69.5", "27.5"),
    (1, "75", "7.25", "136", "18.8", "211", "29.1"), (1, "60", "16.0", "320", "20.0", "477", "29.8"),
    (1, "45", "46.6", "989", "21.2", "1435", "30.8"), (1, "37.5", "93.7", "1760", "18.8", "3300", "35.3"),
    (1, "30", "223", "5260", "23.6", "7800", "35.0"), (1, "22.5", "690", "20300", "29.4", "27300", "39.6"),
    (1, "15", "3445", "105400", "30.6", "132000", "38.4"),
    (2, "30", "223", "5.3", "0.024", "3.1", "0.014"), (2, "22.5", "690", "16.6", "0.024", "8.4", "0.012"),
    (2, "15", "3445", "93.0", "0.027", "48.2", "0.014"), (2, "10", "17330", "508", "0.029", "200", "0.0115"),
    (2, "7.5", "54650", "1710", "0.031", "607", "0.011"), (2, "5", "276300", "", "", "3320", "0.012"),
]
# Table III: number of foils, T (cm of air), N per minute, N/T
T3 = [("1", "0.11", "21.9", "200"), ("2", "0.22", "38.4", "175"), ("5", "0.51", "84.3", "165"),
      ("8", "0.81", "121.5", "150"), ("9", "0.90", "145", "160")]
# Table IV: substance, symbol, A, air equivalent (cm), N per minute, N per cm of air, A^(3/2), ratio
T4 = [("Gold", "Au", "197", "0.229", "133", "581", "2770", "0.21"),
      ("Tin", "Sn", "119", "0.441", "119", "270", "1300", "0.21"),
      ("Silver", "Ag", "107.9", "0.262", "51.7", "198", "1120", "0.18"),
      ("Copper", "Cu", "63.6", "0.616", "71", "115", "507", "0.23"),
      ("Aluminium", "Al", "27.1", "2.05", "71", "34.6", "141", "0.24")]
# Table V: substance, symbol, total counted, A^(3/2), ratio; Note 1: scattering per atom over A^2
T5 = [("Gold", "Au", "850", "2770", "95", "3.4"), ("Platinum", "Pt", "200", "2730", "99", "3.2"),
      ("Tin", "Sn", "700", "1300", "96", "3.3"), ("Silver", "Ag", "800", "1120", "98", "3.6"),
      ("Copper", "Cu", "600", "507", "104", "3.7"), ("Aluminium", "Al", "700", "144", "110", "3.6")]
# Table VI: substance, symbol, air equivalents of the foils (cm), total counted, N, A^(3/2), N / A^(3/2);
# Note 2: scattering per atom over A^2 ("" for carbon)
T6 = [("Gold", "Au", "0.52 0.68", "1200", "2400", "2770", "0.85", "3.1"),
      ("Platinum", "Pt", "0.54 0.625", "1000", "2900", "2730", "1.05", "3.4"),
      ("Tin", "Sn", "0.51 1.15", "1400", "1290", "1300", "0.99", "3.4"),
      ("Silver", "Ag", "0.38 0.435", "600", "1060", "1120", "0.95", "3.4"),
      ("Copper", "Cu", "0.495 0.61", "1300", "570", "507", "1.12", "3.95"),
      ("Aluminium", "Al", "0.45 0.52 1.06", "1600", "151", "144", "1.05", "3.4"),
      ("Carbon", "C", "0.55 0.57", "400", "57", "41.6", "1.37", "")]
# Table VII: sheets of mica, range R (cm), relative 1/v^4, N per minute, N v^4
T7 = [("0", "5.5", "1.0", "24.7", "25"), ("1", "4.76", "1.21", "29.0", "24"), ("2", "4.05", "1.50", "33.4", "22"),
      ("3", "3.32", "1.91", "44", "23"), ("4", "2.51", "2.84", "81", "28"), ("5", "1.84", "4.32", "101", "23"),
      ("6", "1.04", "9.22", "255", "28")]

TABLES = {
    "table1-silver-angle.csv": ("phi_deg,N0_per_min,N1_per_min,N1_minus_N0,N_decay_corrected,inv_sin4,N_sin4", T1),
    "table2-angle.csv": ("series,phi_deg,inv_sin4,Ag_N,Ag_N_sin4,Au_N,Au_N_sin4", T2),
    "table3-gold-thickness.csv": ("foils,T_cm_air,N_per_min,N_over_T", T3),
    "table4-weight-rac.csv": ("substance,symbol,A,air_cm,N_per_min,N_per_cm_air,A_3_2,ratio", T4),
    "table5-weight-rac-collected.csv": ("substance,symbol,total_counted,A_3_2,ratio,note1_per_atom_over_A2", T5),
    "table6-weight-emanation.csv": ("substance,symbol,air_cm,total_counted,N,A_3_2,N_over_A_3_2,"
                                    "note2_per_atom_over_A2", T6),
    "table7-velocity.csv": ("mica_sheets,R_cm,inv_v4_rel,N_per_min,N_v4", T7),
}
FILES = tuple(TABLES) + ("conditions.json",)

CONDITIONS = {
    "source": "Geiger and Marsden 1913, Phil. Mag. (6) 25, 604-623, doi:10.1080/14786440408634197",
    "scan": "archive.org item londonedinburg6251913lond",
    "detector": "zinc sulphide screen viewed with a microscope; each scintillation counted by eye",
    "counted_total": "over 100,000 scintillations (page 606)",
    "table1": {"page": 609, "foil": "silver", "hours_since_filling": 51, "decay_factor": 0.683,
               "counted": "about 2500 scintillations"},
    "table2": {"page": 610, "series1_foils_cm_air": {"Ag": 0.45, "Au": 0.3},
               "series2_foils_cm_air": {"Ag": 0.45, "Au": 0.1},
               "corrections": "decay of the emanation, natural effect, change of diaphragm; at small angles a "
                              "correction of at most 20 percent for the finite width of the beam",
               "beam": "about 15 degrees radius at large angles, narrower at small angles",
               "note": "counts of the two series are in different units; compare ratios within one series"},
    "table3": {"page": 615, "foil": "gold", "source": "Ra C on a glass tube",
               "correction": "slowing in the foil, 9 percent for the thickest foil"},
    "table4": {"page": 617, "source": "Ra C",
               "printed_value_off": "Al ratio 0.24, while 34.6 / 141 = 0.245"},
    "table5": {"page": 617, "source": "Ra C", "ratio_units": "arbitrary, as printed",
               "note1": "scattering per atom divided by A^2, with masses per unit area per cm of air "
                        "equivalent from Richardson and Geiger"},
    "table6": {"page": 619, "source": "about 30 mCi of radium emanation in a glass cone behind 0.62 cm air of mica",
               "standard_thickness_cm_air": 0.6,
               "carbon": "paraffin wax, 85.2 percent carbon; carbon taken as 78 percent of the stopping power",
               "printed_value_off": "Au ratio 0.85, while 2400 / 2770 = 0.866"},
    "table7": {"page": 620, "foil": "gold or silver of about 3 mm air", "velocity_law": "v^3 = a R (Geiger 1910)",
               "printed_value_off": "sheet 3: 1/v^4 = 1.91, while (5.5 / 3.32)^(4/3) = 1.96"},
    "absolute": {"page": 622, "foil": "gold of 1 mm air equivalent, 2.1e-5 cm thick", "angle_deg": 45,
                 "screen": "1 mm^2 at 1 cm from the foil", "alpha": "Ra C, v = 2.06e9 cm/s",
                 "fraction": 3.7e-7,
                 "screen_efficiency": "counts corrected, as the screens showed only about 85 percent of the alphas",
                 "result": "central charge about half the atomic weight times e, probably correct to 20 percent"},
}


def inv_sin4(phi: float) -> float:
    return 1 / math.sin(math.radians(phi) / 2) ** 4


def close(a: float, b: float, rel: float) -> bool:
    return abs(a - b) <= rel * abs(b)


def verify() -> None:
    f = float
    for phi, n0, n1, d, n, s, ns in T1:
        assert abs(f(n1) - f(n0) - f(d)) < 1e-9
        assert close(f(d) / 0.683, f(n), 0.005)
        assert close(inv_sin4(f(phi)), f(s), 0.01)
        assert abs(f(n) / f(s) - f(ns)) < 0.06
    for _, phi, s, ag, ags, au, aus in T2:
        assert close(inv_sin4(f(phi)), f(s), 0.01)
        if ag:
            assert close(f(ag) / f(s), f(ags), 0.06)
        assert close(f(au) / f(s), f(aus), 0.06)
    for _, t, n, r in T3:
        assert close(f(n) / f(t), f(r), 0.01)
    for _, _, a, t, n, npc, a32, r in T4:
        assert close(f(n) / f(t), f(npc), 0.01)
        assert close(f(a) ** 1.5, f(a32), 0.01)
        assert abs(f(npc) / f(a32) - f(r)) < 0.006
    for _, _, _, _, n, a32, r, _ in T6:
        assert close(f(n) / f(a32), f(r), 0.02)
    for _, r, iv, n, nv in T7:
        assert close((5.5 / f(r)) ** (4 / 3), f(iv), 0.03)
        assert abs(f(n) / f(iv) - f(nv)) < 0.6


def texts() -> dict[str, str]:
    t = {k: "\n".join([cols] + [",".join(str(x) for x in row) for row in rows]) + "\n"
         for k, (cols, rows) in TABLES.items()}
    t["conditions.json"] = json.dumps(CONDITIONS, indent=2) + "\n"
    return t


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    verify()
    t = texts()
    if "--check" in sys.argv:
        sums = dict(reversed(ln.split()) for ln in open(os.path.join(HERE, "SHA256SUMS")) if ln.strip())
        bad = [f for f in FILES if sums.get("extract/" + f) != sha(t[f])
               or open(os.path.join(OUT, f)).read() != t[f]]
        print("bad:", bad if bad else "none")
        return 1 if bad else 0
    os.makedirs(OUT, exist_ok=True)
    for f in FILES:
        with open(os.path.join(OUT, f), "w") as fh:
            fh.write(t[f])
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as fh:
        for f in FILES:
            fh.write(f"{sha(t[f])}  extract/{f}\n")
    print("wrote", ", ".join(FILES))
    return 0


if __name__ == "__main__":
    sys.exit(main())
