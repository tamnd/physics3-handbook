"""Write the extract of the modal data of the London Millennium Footbridge from Dallard et al. (2001), and check it.

Source: P. Dallard, A. J. Fitzpatrick, A. Flint, S. Le Bourva, A. Low, R. M. Ridsdill Smith and M. Willford, "The London
Millennium Footbridge", The Structural Engineer 79 (22), 17-33 (2001).
https://www.istructe.org/journal/volumes/volume-79-(published-in-2001)/issue-22/the-london-millennium-footbridge/

The paper gives its results as printed tables and text, not as a data file, so there is nothing to download as data.
The values below were typed from the paper: Table 3 (the modal frequencies and modal masses from the tests on the
undamped bridge and from the analysis), and the scalar facts of the text (the damping, the walking force coefficient,
the crowd tests, the opening day and the retrofit). The paper gives no table of the sway against the number of walkers,
so the extract has none.

Mode names: CL = central span lateral, CV = central span vertical, SL = south span lateral, NL = north span lateral.

Run: python fetch.py           writes extract/modes.csv and extract/facts.json, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("modes.csv", "facts.json")

# Table 3: mode, measured frequency (Hz), analysis frequency (Hz), measured modal mass low and high (t), analysis modal
# mass (t). The paper prints a range 128-130 t for CL1 and 145-148 t for CL2; NL1 has no measured mass.
MODES = [
    ("CL1", 0.48, 0.49, 128, 130, 144),
    ("CL2", 0.95, 0.94, 145, 148, 150),
    ("CV3", 1.15, 1.18, 155, 155, 150),
    ("CV4", 1.54, 1.56, 140, 140, 138),
    ("CV5", 1.89, 1.93, 135, 135, 146),
    ("CV6", 2.32, 2.30, 135, 135, 132),
    ("SL1", 0.80, 0.80, 160, 160, 181),
    ("NL1", 1.03, 1.00, None, None, 113),
]

FACTS = {
    "source": "Dallard et al. 2001, The Structural Engineer 79 (22), 17-33",
    "opening_date": "2000-06-10",
    "opening_day_crossings": [80000, 100000],
    "opening_day_max_on_deck": 2000,
    "opening_day_density_per_m2": [1.3, 1.5],
    "opening_day_lateral_acceleration_milli_g": [200, 250],
    "opening_day_modes_hz": {"south span": 0.8, "central span": [0.5, 1.0], "north span": 1.0},
    "closed": "2000-06-12",
    "measured_damping_fraction_of_critical": [0.006, 0.008],
    "design_damping_fraction_of_critical": 0.005,
    "walking_force_coefficient_N_s_per_m": 300,
    "walking_force_coefficient_range_hz": [0.5, 1.0],
    "limiting_number_formula": "N_L = 8 pi c f M / k, walkers spread uniformly, sinusoidal mode shape normalised to 1",
    "crowd_tests": [{"date": "2000-07", "people": 100}, {"date": "2000-12", "people": 275}],
    "susceptible_below_hz": 1.3,
    "retrofit_damping_fraction_of_critical": "more than 0.20",
    "retrofit_design_density_per_m2": 2.0,
    "walking_difficult_above_density_per_m2": 1.7,
    "retrofit": "fluid viscous dampers and tuned mass dampers; works from May 2001 to the end of 2001",
    "prototype_two_viscous_dampers": [
        {"mode": "CL1", "frequency_hz": [0.50, 0.52], "damping_percent": 4.1, "modal_mass_t": [130, 133]},
        {"mode": "CL2", "frequency_hz": [1.00, 1.03], "damping_percent": [3.8, 3.9], "modal_mass_t": 155},
    ],
    "columns": {"mode": "mode name", "f_meas_hz": "measured frequency in Hz", "f_anal_hz": "analysis frequency in Hz",
                "m_meas_lo_t": "measured modal mass, low end, in t",
                "m_meas_hi_t": "measured modal mass, high end, in t",
                "m_anal_t": "analysis modal mass in t"},
    "rows": len(MODES),
}


def cell(v):
    return "" if v is None else str(v)


def table() -> str:
    lines = ["mode,f_meas_hz,f_anal_hz,m_meas_lo_t,m_meas_hi_t,m_anal_t"]
    lines += [",".join([m, f"{fm:.2f}", f"{fa:.2f}", cell(lo), cell(hi), str(ma)]) for m, fm, fa, lo, hi, ma in MODES]
    return "\n".join(lines) + "\n"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    assert len(MODES) == 8
    assert all(lo is None or lo <= hi for _, _, _, lo, hi, _ in MODES)
    assert all(abs(fm - fa) / fa < 0.10 for _, fm, fa, _, _, _ in MODES), "within 10 per cent, as the paper says"


if __name__ == "__main__":
    checks()
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        assert open(os.path.join(OUT, "modes.csv")).read() == table(), "the extract differs from the table"
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "modes.csv"), "w").write(table())
    json.dump(FACTS, open(os.path.join(OUT, "facts.json"), "w"), indent=1)
    open(os.path.join(OUT, "facts.json"), "a").write("\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in FILES:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
    print(f"{len(MODES)} modes")
