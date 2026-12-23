"""Fetch the density, heat capacity and thermal conductivity of liquid water, and its saturation curve, from the NIST
Chemistry WebBook (B1 Chapter 6, Cooking, Chapter 7, Boiling, freezing and pressure, and Chapter 8, Water at small scales).

Source: E. W. Lemmon, I. H. Bell, M. L. Huber and M. O. McLinden, "Thermophysical Properties of Fluid Systems", in
NIST Chemistry WebBook, NIST Standard Reference Database Number 69, https://webbook.nist.gov/chemistry/fluid/.
The WebBook computes the properties of water from the IAPWS-95 formulation of Wagner and Pruss, J. Phys. Chem. Ref.
Data 31, 387 (2002), the thermal conductivity from the IAPWS formulation of 2011, the viscosity from the IAPWS
formulation of 2008 and the surface tension from the IAPWS release of 2014. Fetched on 2026-12-23:

- an isobar at 0.101325 MPa (one standard atmosphere) from 5 °C to 95 °C in steps of 5 °C;
- the saturation curve, of which the extract keeps the rows from 80 °C to 101 °C (water-boiling.csv, Chapter 6) and
  the rows from 0.01 °C to 150 °C (water-saturation.csv, Chapter 7) and the rows from 0.01 °C to 100.35 °C with the
  viscosity and the surface tension (water-surface.csv, Chapter 8).

The WebBook gives the saturation curve in fixed steps of about 0.62 °C whatever range the query asks for, so the
script downloads the whole curve and keeps the rows it needs.

The extract has, on the isobar, the temperature (°C), the density (kg/m³), the heat capacity c_p (J/(g K)) and the
thermal conductivity (W/(m K)); in water-boiling.csv, the temperature (°C) and the pressure (kPa); in water-saturation.csv,
the temperature (°C), the pressure (kPa), the densities of the liquid and the vapour (kg/m³) and the enthalpies of the
liquid and the vapour (kJ/kg); in water-surface.csv, the temperature (°C), the density of the liquid (kg/m³), its
viscosity (Pa s) and its surface tension (N/m). The values are as the WebBook gives them, to five significant digits.

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/water-properties.
"""
import csv
import hashlib
import os
import urllib.parse
import urllib.request

UNITS = {"RefState": "DEF", "TUnit": "C", "DUnit": "kg/m3", "HUnit": "kJ/kg", "WUnit": "m/s", "VisUnit": "Pa*s",
         "STUnit": "N/m"}
ISOBAR = {"Action": "Data", "Wide": "on", "ID": "C7732185", "Type": "IsoBar", "Digits": "5", "P": "0.101325",
          "THigh": "95", "TLow": "5", "TInc": "5", "PUnit": "MPa", **UNITS}
SATURATION = {"Action": "Data", "Wide": "on", "ID": "C7732185", "Type": "SatP", "Digits": "5", "PUnit": "kPa", **UNITS}
URLS = {name: "https://webbook.nist.gov/cgi/fluid.cgi?" + urllib.parse.urlencode(q)
        for name, q in (("isobar", ISOBAR), ("saturation", SATURATION))}
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "water-properties")
FILES = ("water-isobar.csv", "water-boiling.csv", "water-saturation.csv", "water-surface.csv")


def fetch(name: str) -> list[dict]:
    path = os.path.join(RAW, f"water-{name}.txt")
    if not os.path.exists(path):
        req = urllib.request.Request(URLS[name], headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    lines = open(path, encoding="utf-8").read().splitlines()
    head = lines[0].split("\t")
    assert head[0] == "Temperature (C)", head
    return [dict(zip(head, ln.split("\t"))) for ln in lines[1:] if ln.strip()]


def write(name: str, comment: str, header: list[str], rows: list[tuple]) -> str:
    path = os.path.join(HERE, "extract", name)
    with open(path, "w", newline="") as f:
        f.write(f"# {comment}\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    iso = fetch("isobar")
    assert all(r["Phase"] == "liquid" for r in iso)
    iso = [(r["Temperature (C)"], r["Density (kg/m3)"], r["Cp (J/g*K)"], r["Therm. Cond. (W/m*K)"]) for r in iso]
    assert len(iso) == 19 and iso[0] == ("5.0000", "999.97", "4.2050", "0.56779"), (len(iso), iso[0])
    curve = fetch("saturation")
    sat = [(r["Temperature (C)"], r["Pressure (kPa)"]) for r in curve if 80 <= float(r["Temperature (C)"]) <= 101]
    assert len(sat) == 34 and ("89.755", "69.530") in sat and ("99.726", "100.43") in sat, (len(sat), sat[:2])
    wide = [(r["Temperature (C)"], r["Pressure (kPa)"], r["Density (l, kg/m3)"], r["Density (v, kg/m3)"],
             r["Enthalpy (l, kJ/kg)"], r["Enthalpy (v, kJ/kg)"]) for r in curve if float(r["Temperature (C)"]) <= 150]
    assert len(wide) == 241 and wide[0][:2] == ("0.010000", "0.61165"), (len(wide), wide[0])
    assert ("100.35", "102.69", "958.10", "0.60518", "420.64", "2676.1") in wide, wide[161]
    surf = [(r["Temperature (C)"], r["Density (l, kg/m3)"], r["Viscosity (l, Pa*s)"], r["Surf. Tension (l, N/m)"])
            for r in curve if float(r["Temperature (C)"]) <= 100.5]
    assert len(surf) == 162 and surf[0] == ("0.010000", "999.79", "0.0017914", "0.075646"), (len(surf), surf[0])
    assert ("19.953", "998.17", "0.0010028", "0.072743") in surf and surf[-1][0] == "100.35", surf[-1]
    sums = {
        FILES[0]: write(FILES[0], "Liquid water at 0.101325 MPa from the NIST Chemistry WebBook (SRD 69; IAPWS-95), by"
                        " data/B1/water-properties/fetch.py; T in degC, density in kg/m3, c_p in J/(g K),"
                        " thermal conductivity in W/(m K)", ["T_C", "rho_kg_m3", "cp_J_gK", "k_W_mK"], iso),
        FILES[1]: write(FILES[1], "Water on the saturation curve from 80 degC to 101 degC, from the NIST Chemistry"
                        " WebBook (SRD 69; IAPWS-95), by data/B1/water-properties/fetch.py; T in degC, p in kPa",
                        ["T_C", "p_kPa"], sat),
        FILES[2]: write(FILES[2], "Water on the saturation curve from 0.01 degC to 150 degC, from the NIST Chemistry"
                        " WebBook (SRD 69; IAPWS-95), by data/B1/water-properties/fetch.py; T in degC, p in kPa,"
                        " densities of the liquid and the vapour in kg/m3, enthalpies of the liquid and the vapour"
                        " in kJ/kg", ["T_C", "p_kPa", "rho_l_kg_m3", "rho_v_kg_m3", "h_l_kJ_kg", "h_v_kJ_kg"], wide),
        FILES[3]: write(FILES[3], "Liquid water on the saturation curve from 0.01 degC to 100.35 degC, from the NIST"
                        " Chemistry WebBook (SRD 69; IAPWS-95, IAPWS 2008 viscosity, IAPWS 2014 surface tension), by"
                        " data/B1/water-properties/fetch.py; T in degC, density in kg/m3, viscosity in Pa s, surface"
                        " tension in N/m", ["T_C", "rho_l_kg_m3", "eta_Pa_s", "gamma_N_m"], surf),
    }
    path = os.path.join(HERE, "SHA256SUMS")
    old = {}
    if os.path.exists(path):
        old = dict(reversed(line.split()) for line in open(path) if line.strip())
    same = all(old.get(f"extract/{n}", d) == d for n, d in sums.items())
    print("the extract is as before" if same else "the extract changed; check the WebBook")
    if any(f"extract/{n}" not in old for n in sums):
        with open(path, "w") as f:
            for n, d in sums.items():
                f.write(f"{old.get(f'extract/{n}', d)}  extract/{n}\n")
    print(f"{len(iso)} temperatures on the isobar, {len(sat)} points on the boiling curve, "
          f"{len(wide)} points on the saturation curve, {len(surf)} points with the surface tension")


if __name__ == "__main__":
    main()
