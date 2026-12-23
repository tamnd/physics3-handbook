"""Write the extract of the timing and noise specifications of two phone accelerometers, and check it.

Sources: two data sheets of the makers, which give their values as printed tables, not as data files.

- Bosch Sensortec, "BMI160: small, low power inertial measurement unit", data sheet BST-BMI160-DS000-09,
  revision 1.0, November 2020, https://www.bosch-sensortec.com/media/boschsensortec/downloads/datasheets/bst-bmi160-ds000.pdf
  (read on 2026-12-22, SHA-256 of the PDF BMI160_SHA256). Table 1 (accelerometer), Table 12 (the 3 dB cutoff
  frequency for each output data rate in the normal filter mode) and Table 13 (the RMS noise for each output data
  rate in the normal filter mode, range ±8 g).
- STMicroelectronics, "LSM6DSO: iNEMO inertial module", datasheet DS12140, revision 3, June 2024,
  https://www.st.com/resource/en/datasheet/lsm6dso.pdf (read on 2026-12-22, SHA-256 of the PDF LSM6DSO_SHA256).
  Table 3 (mechanical characteristics), Table 44 (the output data rates), the timestamp registers and the
  register INTERNAL_FREQ_FINE (63h).

The values were typed from the tables. The noise of Table 13 is printed once for all three axes from 12.5 Hz to
400 Hz, and separately for the x and y axes and for the z axis at 800 Hz and 1600 Hz; Table 12 does the same for
the cutoff frequency from 400 Hz up.

Run: python fetch.py           writes extract/bmi160-noise.csv and extract/conditions.json, then SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the tables, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("bmi160-noise.csv", "conditions.json")
BMI160_SHA256 = "0c3dca28517322bdcfcef9be8b1dd2b872ff9df9464d0088c17ccc4a67472f3b"
LSM6DSO_SHA256 = "dd899e37f2fc33b8592fbf6b5b9d9caa94b47c455d4d2edc3512ba2a5c3f0055"

# BMI160, Tables 12 and 13: (output data rate in Hz, 3 dB cutoff x and y in Hz, cutoff z in Hz,
# RMS noise x and y in mg, RMS noise z in mg), normal filter mode, range ±8 g, typical values.
BMI160 = [
    ("12.5", "5.06", "5.06", "0.5", "0.5"),
    ("25", "10.12", "10.12", "0.6", "0.6"),
    ("50", "20.25", "20.25", "0.9", "0.9"),
    ("100", "40.5", "40.5", "1.3", "1.3"),
    ("200", "80", "80", "1.8", "1.8"),
    ("400", "162", "155", "2.5", "2.5"),
    ("800", "324", "262", "3.6", "3.2"),
    ("1600", "684", "353", "5.2", "3.7"),
]
BMI160_NOISE_DENSITY = (180, 300)       # µg/√Hz, typical and maximum, Table 1


def table() -> str:
    lines = ["odr_Hz,cutoff_xy_Hz,cutoff_z_Hz,noise_xy_mg,noise_z_mg"]
    lines += [",".join(row) for row in BMI160]
    return "\n".join(lines) + "\n"


CONDITIONS = {
    "sources": [
        "Bosch Sensortec, BMI160 data sheet, BST-BMI160-DS000-09, revision 1.0, November 2020, Tables 1, 12 and 13",
        "STMicroelectronics, LSM6DSO datasheet, DS12140, revision 3, June 2024, Table 3, Table 44 and section 9",
    ],
    "file": "bmi160-noise.csv: the BMI160 accelerometer in the normal filter mode, range ±8 g, typical values",
    "columns": {
        "odr_Hz": "the output data rate, the number of samples a second",
        "cutoff_xy_Hz": "the 3 dB cutoff frequency of the digital filter for the x and y axes (Table 12)",
        "cutoff_z_Hz": "the same for the z axis",
        "noise_xy_mg": "the RMS noise of the output for the x and y axes, in mg, 1 mg = 0.00980665 m/s^2 (Table 13)",
        "noise_z_mg": "the same for the z axis",
    },
    "bmi160": {
        "output_data_rate_Hz": "12.5 to 1600, in steps of a factor 2",
        "output_data_rate_accuracy": "±1 percent, typical, normal mode, over the whole operating temperature range",
        "noise_density_ug_per_rtHz": "180 typical, 300 maximum, normal mode, range ±8 g, 25 °C",
        "rms_noise_mg": "1.8, filter setting 80 Hz, output data rate 200 Hz",
        "zero_g_offset_mg": "±40, soldered on a board",
        "internal_rate_Hz": "the accelerometer samples at 1600 Hz and filters down to the output data rate",
    },
    "lsm6dso": {
        "output_data_rate_Hz": "1.6 (low power only), 12.5, 26, 52, 104, 208, 416, 833, 1666, 3332, 6664",
        "noise_density_ug_per_rtHz": "70 at ±2 g, 75 at ±4 g, 80 at ±8 g, 110 at ±16 g, typical, high-performance mode,"
                                     " independent of the output data rate",
        "rms_noise_mg": "1.8 at ±2 g, 2.0 at ±4 g, 2.4 at ±8 g, normal and low-power modes, bandwidth half the rate",
        "timestamp_resolution_us": "25",
        "internal_freq_fine": "the difference of the effective output data rate (and timestamp rate) from the typical,"
                              " in steps of 0.15 percent, as an 8-bit number with a sign",
    },
    "rows": len(BMI160),
}


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    assert len(BMI160) == 8
    rates = [float(r[0]) for r in BMI160]
    assert all(b == 2 * a for a, b in zip(rates, rates[1:]))
    for odr, fxy, fz, nxy, nz in BMI160:
        for f, n in ((fxy, nxy), (fz, nz)):
            assert float(f) < float(odr) / 2 + 1e-9, odr              # the filter cuts below half the rate
            ratio = float(n) / math.sqrt(float(f))                    # mg per root hertz of the cutoff
            assert 0.18 < ratio < 0.23, (odr, ratio)                  # white noise: the RMS noise grows as the root
    assert BMI160_NOISE_DENSITY[0] / 1000 < 0.19                      # of the bandwidth, a little above 0.180 mg/√Hz


def write():
    checks()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "bmi160-noise.csv"), "w", newline="\n") as f:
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
    assert open(os.path.join(OUT, "bmi160-noise.csv")).read() == table()
    print("accelerometer-specs: the extract matches SHA256SUMS and the tables")


if __name__ == "__main__":
    check() if "--check" in sys.argv else write()
