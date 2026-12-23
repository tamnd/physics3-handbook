"""Write the extract of the uncertainty budget of the FG5 absolute gravimeter, and check it.

Source: E. Rodriguez Pujol, "Absolute Gravity Network in Spain", Fisica de la Tierra 17, 147-163 (2005), Table 2,
"FG5 budget estimate (Niebauer 1995)", open access under the Creative Commons Attribution 4.0 licence. The table
reproduces the instrumental budget that T. M. Niebauer, G. S. Sasagawa, J. E. Faller, R. Hilt and F. Klopping gave
for the FG5 in "A new generation of absolute gravimeters", Metrologia 32, 159-180 (1995), doi:10.1088/0026-1394/32/3/004.
That paper is not open access, so the extract was typed from the open reproduction, and the numbers were not compared
with the paper of 1995.

The FG5 drops a corner cube in a vacuum chamber and tracks it with a laser interferometer against a rubidium clock.
Table 2 lists fifteen sources of error of the instrument, each with a standard uncertainty in microgal
(1 microGal = 1e-8 m/s^2 = 10 nm/s^2), and a total of 1.1 microGal. The table gives no values of the corrections,
does not say which terms are Type A or Type B, and has no geophysical terms (tides, ocean loading, air pressure,
polar motion) and no term for the vertical gravity gradient or the set-up beyond those it lists. A few numbers from
the text of the paper are kept in conditions.json under "from_the_text".

The paper gives its data as a printed table, not as a data file, so there is nothing to download as data. The
fifteen rows below were typed from Table 2. The names and comments are as the table prints them, misspellings
included; the table prints decimal commas, typed here as points. The PDF that they were typed from had the SHA-256
sum PDF_SHA256 (https://revistas.ucm.es/index.php/FITE/en/article/download/FITE0505110147A/11714, read on
2026-12-22).

Run: python fetch.py           writes extract/budget.csv and extract/conditions.json, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import csv
import hashlib
import io
import json
import os
import sys
from decimal import Decimal, ROUND_HALF_UP

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("budget.csv", "conditions.json")
PDF_SHA256 = "bf99340ff2482b6173329ea153ae18eaf162a92dc1775518723003e7173a587c"

NM_PER_UGAL = Decimal(10)          # 1 microGal = 1e-8 m/s^2 = 10 nm/s^2
TOTAL_PRINTED = Decimal("1.1")     # "Total uncertainty", microGal

# (error source as printed, what it is in plain words, standard uncertainty in microGal, comment as printed)
TABLE = [
    ("Residual air pressure",
     "drag of the gas left in the vacuum chamber on the falling corner cube", "0.1", "Pressure dependent"),
    ("Differential temperature",
     "gas forces on the falling cart from a difference of temperature across the chamber", "0.1",
     "Temperature and pressure dependent"),
    ("Magnetic field gradient",
     "force of a non-uniform magnetic field on the falling cart", "0.1", "Difficult to estimate"),
    ("Electrostatics",
     "electric forces between charges on the falling cart and the chamber", "0.1", "Difficult to estimate"),
    ("Atraction of apparatus",
     "the gravitational pull of the gravimeter's own mass on the falling corner cube", "0.1",
     "Fixed bias in instrument design"),
    ("Verticality",
     "tilt of the laser beam from the vertical, so the beam measures g times the cosine of the tilt", "0.1",
     "Operator-dependent, always negative"),
    ("Air gap modulation",
     "change of the light path in the air between the chamber and the interferometer as the instrument moves",
     "0.6", "Set-up dependent"),
    ("Laser wavelentgh",
     "error of the wavelength of the laser, the standard of length", "0.1", "Iodine-stabilized laser"),
    ("Corner-cube rotation",
     "rotation of the falling corner cube about a point that is not its optical centre", "0.3",
     "Can degrade with time"),
    ("Coriolis effect",
     "vertical Coriolis acceleration of a corner cube that also moves east or west", "0.4",
     "strong latitude and set-up dependence"),
    ("Floor recoil and tilt",
     "motion and tilt of the floor under the kick of the dropping mechanism", "0.1", "site dependent"),
    ("electronic phase shift",
     "delay of the fringe signal in the electronics that changes as the fringe rate rises during the drop",
     "0.6", ""),
    ("Frequency standard",
     "error of the frequency of the rubidium clock, the standard of time", "0.2", ""),
    ("Glass wedges",
     "errors of the light path in the wedged glass windows and beam splitters", "0.3", ""),
    ("Difraction limit",
     "the laser beam is not a plane wave, so its fringes are spaced slightly more than half a wavelength apart",
     "0.2",
     "Laser-system dependent"),
]


def rows():
    return [(name, desc, Decimal(u), Decimal(u) * NM_PER_UGAL, comment) for name, desc, u, comment in TABLE]


def rss() -> Decimal:
    return sum(u * u for _, _, u, _, _ in rows()).sqrt()


def table() -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["term", "description", "u_uGal", "u_nm_s2", "comment"])
    for name, desc, u, unm, comment in rows():
        w.writerow([name, desc, f"{u:.1f}", f"{unm:.0f}", comment])
    return buf.getvalue()


CONDITIONS = {
    "source": "Rodriguez Pujol 2005, Fisica de la Tierra 17, 147-163, Table 2 'FG5 budget estimate (Niebauer 1995)' "
              "(CC BY 4.0)",
    "original": "Niebauer, Sasagawa, Faller, Hilt and Klopping 1995, Metrologia 32, 159-180, "
                "doi:10.1088/0026-1394/32/3/004 (not open access; not compared with the extract)",
    "instrument": "FG5 absolute gravimeter (Micro-g Solutions, now Micro-g LaCoste): a corner cube falls in a vacuum "
                  "chamber and an iodine-stabilized He-Ne laser interferometer with a rubidium clock tracks it",
    "quantity": "the standard uncertainty of each source of instrumental error of one measurement of g",
    "unit": "microGal; 1 microGal = 1e-8 m/s^2 = 10 nm/s^2",
    "columns": {
        "term": "the error source as Table 2 prints it (misspellings kept)",
        "description": "what the term is, in plain words (written for this extract, not from the table)",
        "u_uGal": "the standard uncertainty that Table 2 prints, in microGal (decimal comma typed as a point)",
        "u_nm_s2": "the same uncertainty in nm/s^2",
        "comment": "the comment that Table 2 prints, empty where it prints none",
    },
    "not_in_the_table": "values of the corrections; Type A or Type B; tides, ocean loading, air pressure, polar "
                        "motion, the vertical gravity gradient and the scatter of the drops",
    "total_printed_uGal": str(TOTAL_PRINTED),
    "total_rss_uGal": f"{rss():.4f}",
    "total_linear_sum_uGal": str(sum(u for _, _, u, _, _ in rows())),
    "from_the_text": {
        "nominal_accuracy": "the FG5 reaches a nominal accuracy of 1.1 microGal; the A10 field gravimeter 10 microGal",
        "speed_of_light": "the finite speed of light is corrected by retarded times, about -11 microGal",
        "verticality": "the telescope and optics resolve 12 microradian of tilt, equivalent to 0.07 microGal",
        "clock": "the rubidium clock has a stability of the order of 1e-10; a maser and a caesium calibration "
                 "differ by the equivalent of 0.4 microGal",
        "air_pressure": "the correction is A (Po - Pn) with the admittance A between -0.30 and -0.42 microGal/hPa, "
                        "typically -0.30",
        "ocean_loading": "ocean tide loading models are good to the 2 to 5 microGal level in Spain",
    },
    "rows": len(TABLE),
}


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    assert len(TABLE) == 15 and len({r[0] for r in TABLE}) == 15
    assert all(Decimal("0") < u <= TOTAL_PRINTED for _, _, u, _, _ in rows())
    assert sum(u * u for _, _, u, _, _ in rows()) == Decimal("1.22")
    # the root sum of squares of the fifteen terms, rounded as the table rounds, is the printed total
    assert rss().quantize(Decimal("0.1"), rounding=ROUND_HALF_UP) == TOTAL_PRINTED, rss()
    assert sum(u for _, _, u, _, _ in rows()) == Decimal("3.4")


def write():
    checks()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "budget.csv"), "w", newline="\n") as f:
        f.write(table())
    with open(os.path.join(OUT, "conditions.json"), "w", newline="\n") as f:
        json.dump(CONDITIONS, f, indent=2, ensure_ascii=False)
        f.write("\n")
    with open(os.path.join(HERE, "SHA256SUMS"), "w", newline="\n") as f:
        for name in FILES:
            f.write(f"{sha(os.path.join(OUT, name))}  extract/{name}\n")


def check():
    checks()
    sums = dict(reversed(line.split("  ")) for line in open(os.path.join(HERE, "SHA256SUMS")).read().splitlines())
    for name in FILES:
        assert sums[f"extract/{name}"] == sha(os.path.join(OUT, name)), name
    assert open(os.path.join(OUT, "budget.csv")).read() == table()
    print(f"fg5-budget: the extract matches SHA256SUMS and the table; root sum of squares {rss():.4f} microGal, "
          f"printed {TOTAL_PRINTED}")


if __name__ == "__main__":
    check() if "--check" in sys.argv else write()
