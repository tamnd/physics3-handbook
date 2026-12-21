"""Write the extract of the density of the Preliminary Reference Earth Model (PREM), and check it.

Source: A. M. Dziewonski and D. L. Anderson, "Preliminary reference Earth model", Physics of the Earth and Planetary
Interiors 25 (4), 297-356 (1981), doi:10.1016/0031-9201(81)90046-7. Table 1 of the paper gives the model as
polynomials in the normalised radius x = r/a, with a = 6371 km, one polynomial for each region between two radii.

The paper gives the model as a printed table, not as a data file, so there is nothing to download. The bounds of the
regions (in km) and the coefficients of the density (in g/cm^3) below were typed from Table 1. The density in a region
is rho = c0 + c1 x + c2 x^2 + c3 x^3. Regions that share one polynomial for the density (the three parts of the lower
mantle, the low-velocity zone and the lid) are typed as the paper lists them. Only the density is typed; the wave
speeds and the quality factors of the table are left out.

The script writes two files:
  extract/prem-density.csv   the regions with their bounds and coefficients, as in Table 1
  extract/prem-profile.csv   the density every 10 km from the centre to the surface, with both values at a radius
                             where the density jumps, and the mass inside each radius
It checks that the model gives the mass of the Earth, 5.973e24 kg, and the moment of inertia factor
I/(M a^2) = 0.3308, by exact integration of the polynomials.

Run: python fetch.py           writes the extract and SHA256SUMS
     python fetch.py --check   checks the extract against SHA256SUMS and the table, and writes nothing
The script needs only the Python standard library.
"""
import hashlib
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "extract")
FILES = ("prem-density.csv", "prem-profile.csv")
A_KM = 6371.0   # radius of the model, km

# (name, inner radius km, outer radius km, c0, c1, c2, c3), density in g/cm^3, x = r/a (Dziewonski and Anderson 1981,
# Table 1)
REGIONS = [
    ("inner core", 0.0, 1221.5, 13.0885, 0.0, -8.8381, 0.0),
    ("outer core", 1221.5, 3480.0, 12.5815, -1.2638, -3.6426, -5.5281),
    ("lower mantle (D'')", 3480.0, 3630.0, 7.9565, -6.4761, 5.5283, -3.0807),
    ("lower mantle", 3630.0, 5600.0, 7.9565, -6.4761, 5.5283, -3.0807),
    ("lower mantle (top)", 5600.0, 5701.0, 7.9565, -6.4761, 5.5283, -3.0807),
    ("transition zone", 5701.0, 5771.0, 5.3197, -1.4836, 0.0, 0.0),
    ("transition zone", 5771.0, 5971.0, 11.2494, -8.0298, 0.0, 0.0),
    ("transition zone", 5971.0, 6151.0, 7.1089, -3.8045, 0.0, 0.0),
    ("low-velocity zone", 6151.0, 6291.0, 2.6910, 0.6924, 0.0, 0.0),
    ("lid", 6291.0, 6346.6, 2.6910, 0.6924, 0.0, 0.0),
    ("lower crust", 6346.6, 6356.0, 2.900, 0.0, 0.0, 0.0),
    ("upper crust", 6356.0, 6368.0, 2.600, 0.0, 0.0, 0.0),
    ("ocean", 6368.0, 6371.0, 1.020, 0.0, 0.0, 0.0),
]


def density(reg, r_km):
    """Density in kg/m^3 of a region at radius r_km."""
    x = r_km / A_KM
    c = reg[3:]
    return 1000.0 * (c[0] + c[1] * x + c[2] * x * x + c[3] * x ** 3)


def moment(reg, r_km, p):
    """Integral of rho r^p dr from the inner bound of the region to r_km, in SI units, done exactly."""
    a = A_KM * 1000.0
    x0, x1 = reg[1] / A_KM, r_km / A_KM
    s = sum(ck * (x1 ** (k + p + 1) - x0 ** (k + p + 1)) / (k + p + 1) for k, ck in enumerate(reg[3:]))
    return 1000.0 * s * a ** (p + 1)


def mass_inside(r_km):
    m = 0.0
    for reg in REGIONS:
        if r_km <= reg[1]:
            break
        m += 4 * math.pi * moment(reg, min(r_km, reg[2]), 2)
    return m


def totals():
    m = sum(4 * math.pi * moment(reg, reg[2], 2) for reg in REGIONS)
    i = sum(8 * math.pi / 3 * moment(reg, reg[2], 4) for reg in REGIONS)
    return m, i


def coefficients() -> str:
    lines = ["region,r_inner_km,r_outer_km,c0_g_cm3,c1_g_cm3,c2_g_cm3,c3_g_cm3"]
    for name, lo, hi, *c in REGIONS:
        lines.append(f"{name},{lo:.1f},{hi:.1f}," + ",".join(f"{v:.4f}" for v in c))
    return "\n".join(lines) + "\n"


def profile() -> str:
    lines = ["r_km,density_kg_m3,mass_inside_kg,region"]
    bounds = sorted({reg[1] for reg in REGIONS} | {reg[2] for reg in REGIONS})
    radii = sorted(set([10.0 * k for k in range(638)]) | set(bounds))
    radii = [r for r in radii if r <= A_KM]
    for r in radii:
        for reg in REGIONS:
            if reg[1] <= r <= reg[2]:
                if r == reg[1] and r > 0 and density(reg, r) == density(prev_region(reg), r):
                    continue   # no jump: the row of the region below already gives this radius
                lines.append(f"{r:.1f},{density(reg, r):.1f},{mass_inside(r):.5e},{reg[0]}")
    return "\n".join(lines) + "\n"


def prev_region(reg):
    return REGIONS[REGIONS.index(reg) - 1]


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def checks():
    for a, b in zip(REGIONS, REGIONS[1:]):
        assert a[2] == b[1], (a, b)
    assert REGIONS[0][1] == 0 and REGIONS[-1][2] == A_KM
    m, i = totals()
    a = A_KM * 1000.0
    assert abs(m - 5.973e24) < 0.001e24, m
    assert abs(i / (m * a * a) - 0.3308) < 0.00005, i / (m * a * a)
    assert abs(density(REGIONS[0], 0.0) - 13088.5) < 0.1
    assert abs(mass_inside(3480.0) / m - 0.325) < 0.001
    return m, i


if __name__ == "__main__":
    m, i = checks()
    if "--check" in sys.argv:
        want = dict(reversed(line.split()) for line in open(os.path.join(HERE, "SHA256SUMS")) if line.strip())
        bad = [f for f in FILES if sha(os.path.join(OUT, f)) != want.get(f"extract/{f}")]
        assert open(os.path.join(OUT, "prem-density.csv")).read() == coefficients(), "the extract differs from the table"
        print("ok" if not bad else f"changed: {', '.join(bad)}")
        sys.exit(1 if bad else 0)
    os.makedirs(OUT, exist_ok=True)
    open(os.path.join(OUT, "prem-density.csv"), "w").write(coefficients())
    open(os.path.join(OUT, "prem-profile.csv"), "w").write(profile())
    with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
        for nm in FILES:
            f.write(f"{sha(os.path.join(OUT, nm))}  extract/{nm}\n")
    a = A_KM * 1000.0
    print(f"{len(REGIONS)} regions, M = {m:.5e} kg, I = {i:.5e} kg m^2, I/(M a^2) = {i / (m * a * a):.5f}")
