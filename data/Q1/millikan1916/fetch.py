"""Write the extract of Tables I and II of Millikan (1916) for sodium, and check it.

Source: R. A. Millikan, "A direct photoelectric determination of Planck's h", Physical Review 7, 355-388 (1916),
doi:10.1103/PhysRev.7.355. The values below were typed from Table I (page 372) and Table II (page 375) of a scan of
the paper on 2026-12-22 and read twice.

Table I gives, for six lines of the mercury arc, the potentiometer readings in volts and the deflections of the
electrometer in millimetres (in 30 seconds) near the end of the photocurrent from a fresh surface of sodium, cut in a
vacuum. The collector was a cage of oxidised copper gauze. For the first five lines the printed volts are negative
volts, that is, the potential of the sodium with respect to the cage is the printed value with a minus sign. For the
line 2535 the printed values carry their own signs. The column potential_V gives the signed potential of the sodium
with respect to the cage. One printed value, 1.581 V in the first row of the line 4339, breaks the steps of 0.052 V
of its column (1.629, 1.576, 1.524 follow); the extract keeps the printed value in volts_printed and uses 1.681 in
potential_V, and the column note says so. The readings of the line 2535 include Millikan's correction for a back
leak. Table II gives nine slopes of the line of the stopping potential against the frequency, each from the line
5461 and one other line, taken in rapid succession on different days.

Run: python3 -I fetch.py           writes extract/table1.csv, extract/table2.csv and extract/conditions.json,
                                     then SHA256SUMS
     python3 -I fetch.py --check   checks the extract against SHA256SUMS and the tables, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("table1.csv", "table2.csv", "conditions.json")

# line (A, as Millikan names it), wavelength in air (A) as Millikan gives it on page 364 (5460.7 for the line that
# he names 5461), printed volts, deflection (mm); the printed volts of the first five lines are negative volts
TABLE1 = {
    5461: (5460.7, [("2.257", 28), ("2.205", 14), ("2.152", 7), ("2.100", 3)]),
    4339: (4339.4, [("1.581", 44), ("1.629", 20), ("1.576", 10), ("1.524", 4)]),
    4047: (4046.8, [("1.576", 82), ("1.524", 55), ("1.471", 36), ("1.419", 24), ("1.367", 3)]),
    3650: (3650.2, [("1.157", 67.5), ("1.105", 36), ("1.0525", 19), ("1.0002", 11), ("0.9478", 4)]),
    3126: (3125.5, [("0.5812", 52), ("0.5288", 29), ("0.4765", 12), ("0.4242", 5), ("0.3718", 2.5)]),
    2535: (2534.7, [("-0.0576", 68), ("+0.0576", 38), ("+0.1620", 26), ("+0.2670", 16.5), ("+0.3720", 8)]),
}
MISPRINT = (4339, 0, "1.581", "1.681")
# Table II: the line compared with 5461 and the slope in units of 1e-15 volt per hertz
TABLE2 = [(3126, 4.11), (3650, 4.14), (3126, 4.10), (3650, 4.12), (3126, 4.24), (4047, 3.98), (2535, 4.04),
          (3126, 4.24), (4047, 4.21)]

CONDITIONS = {
    "source": "Millikan 1916, Phys. Rev. 7, 355-388, Table I (page 372) and Table II (page 375), "
              "doi:10.1103/PhysRev.7.355",
    "emitter": "sodium, a fresh surface cut by a knife in a vacuum of about 1e-7 mm of mercury",
    "collector": "a cage of oxidised copper gauze",
    "light": "single lines or groups of lines of a quartz mercury arc, selected by a monochromator",
    "deflection": "deflection of the electrometer in millimetres in 30 seconds; only deflections between 3 mm and "
                  "80 mm were used, against saturation currents of 3000 mm to 31000 mm",
    "potential_sign": "potential_V is the potential of the sodium with respect to the copper cage; the printed volts "
                      "of the lines 5461 to 3126 are negative volts",
    "misprint": "line 4339, first reading: printed 1.581, the steps of 0.052 V give 1.681, used in potential_V",
    "contact_emf_V": 2.51,
    "contact_emf_note": "the contact EMF between the sodium and the copper, measured with the plate of the "
                        "apparatus; constant within 0.01 V during the run of Table I; 2.819 V just after a cut",
    "line_2535_note": "Millikan corrected these readings for a back leak of about 20 mm and held the line less "
                      "reliable than the others",
    "intercept_error_V": 0.02,
    "slope_fig6_V_s": 4.124e-15,
    "slope_table2_mean_V_s": 4.131e-15,
    "slope_final_V_s": 4.128e-15,
    "e_millikan_esu": 4.774e-10,
    "h_millikan_erg_s": 6.569e-27,
    "threshold_displaced_Hz": 43.9e13,
    "threshold_wavelength_A": 6800,
    "wavelengths": "in air, in angstroms, as Millikan gives them on page 364, the shortest line of each group; "
                   "5460.7 for the line that he names 5461",
    "columns_table1": {"line_A": "the name of the line, in angstroms", "wavelength_air_A": "wavelength in air",
                       "volts_printed": "the reading as printed", "potential_V": "signed potential of the sodium "
                       "with respect to the cage", "deflection_mm": "deflection in 30 s", "note": "corrections"},
    "columns_table2": {"line_A": "the line compared with 5461", "slope_1e-15_V_s": "slope of the line of the "
                       "stopping potential against the frequency"},
}


def signed(line: int, printed: str) -> float:
    return float(printed) if line == 2535 else -float(printed)


def table1() -> str:
    lines = ["line_A,wavelength_air_A,volts_printed,potential_V,deflection_mm,note"]
    for line, (lam, rows) in TABLE1.items():
        for k, (v, d) in enumerate(rows):
            note, use = "", v
            if (line, k) == MISPRINT[:2]:
                note, use = "misprint: printed 1.581 read as 1.681", MISPRINT[3]
            lines.append(f"{line},{lam},{v},{signed(line, use):g},{d:g},{note}")
    return "\n".join(lines) + "\n"


def table2() -> str:
    return "line_A,slope_1e-15_V_s\n" + "".join(f"{a},{b}\n" for a, b in TABLE2)


def texts() -> dict[str, str]:
    return {"table1.csv": table1(), "table2.csv": table2(), "conditions.json": json.dumps(CONDITIONS, indent=2) + "\n"}


def sha(s: str) -> str:
    return hashlib.sha256(s.encode()).hexdigest()


def main() -> int:
    assert sum(len(r) for _, r in TABLE1.values()) == 28
    assert TABLE1[MISPRINT[0]][1][MISPRINT[1]][0] == MISPRINT[2]
    assert f"{sum(b for _, b in TABLE2) / len(TABLE2):.3f}" == "4.131"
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
