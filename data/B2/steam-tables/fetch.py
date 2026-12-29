"""Fetch the steam tables of B2 Chapter 4 from the NIST Chemistry WebBook: water on the line of saturation at chosen
pressures, isobars of water and steam from 400 K to 950 K, and the compressed liquid at the feed pump.

Source: E. W. Lemmon, I. H. Bell, M. L. Huber and M. O. McLinden, "Thermophysical Properties of Fluid Systems", in
NIST Chemistry WebBook, NIST Standard Reference Database Number 69, https://webbook.nist.gov/chemistry/fluid/.
The WebBook computes water from the IAPWS-95 formulation (Wagner and Pruss 2002). Fetched on 2026-12-29, with
eight digits:

  saturation.csv  water on the line of saturation at 0.005, 0.01, 0.02, 0.05, 0.1, 0.5, 1, 2, 4, 6, 8, 10, 12, 14,
                  16, 18, 20 and 22 MPa: the temperature in K, the specific volume of the liquid in m3/kg, and the
                  specific enthalpy in kJ/kg and the specific entropy in kJ/(kg K) of the liquid and of the vapour.
  isobars.csv     water and steam at 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 25 and 30 MPa, from 398.15 K to 948.15 K in
                  steps of 5 K (125 °C to 675 °C): the density in kg/m3, the specific enthalpy in kJ/kg, the
                  specific entropy in kJ/(kg K) and the phase. The WebBook adds the two states of saturation to each
                  subcritical isobar.
  feed.csv        liquid water at 10 MPa from 315 K to 325 K in steps of 0.5 K, for the work of the feed pump.

The enthalpy and the entropy count from the reference state of IAPWS-95 (zero for the liquid at the triple point),
the same as data/T1/nist-webbook-fluids/extract/water-saturation.csv. An entropy in J/(g K) is the same number in
kJ/(kg K).

Run: python3 -I fetch.py  (standard library only). The cache is $XDG_CACHE_HOME/physics3/steam-tables.
"""
import csv
import hashlib
import os
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "steam-tables")
SAT_P = ["0.005", "0.01", "0.02", "0.05", "0.1", "0.5", "1", "2", "4", "6", "8", "10", "12", "14", "16", "18", "20",
         "22"]
ISO_P = ["2", "4", "6", "8", "10", "12", "14", "16", "18", "20", "22", "25", "30"]
BASE = {"Action": "Data", "Wide": "on", "ID": "C7732185", "Digits": "8", "RefState": "DEF", "TUnit": "K",
        "PUnit": "MPa", "DUnit": "kg/m3", "HUnit": "kJ/kg", "WUnit": "m/s", "VisUnit": "uPa*s", "STUnit": "N/m"}


def url(extra: dict) -> str:
    q = dict(BASE)
    q.update(extra)
    return "https://webbook.nist.gov/cgi/fluid.cgi?" + urllib.parse.urlencode(q)


def fetch(name: str, link: str) -> list[dict]:
    path = os.path.join(RAW, name + ".txt")
    if not os.path.exists(path):
        req = urllib.request.Request(link, headers={"User-Agent": "Mozilla/5.0 (data check)"})
        with urllib.request.urlopen(req, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    lines = open(path, encoding="utf-8").read().splitlines()
    head = lines[0].split("\t")
    assert head[0] == "Temperature (K)", (name, head[:3])
    return [dict(zip(head, ln.split("\t"))) for ln in lines[1:] if ln.strip()]


def write(name: str, comment: str, header: list[str], rows: list) -> str:
    out = os.path.join(HERE, "extract", name)
    with open(out, "w", newline="") as f:
        f.write("# " + comment + "\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)
    return hashlib.sha256(open(out, "rb").read()).hexdigest()


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    sat_rows = []
    for p in SAT_P:
        rows = fetch(f"sat-{p}", url({"Type": "SatT", "PLow": p, "PHigh": p, "PInc": "1"}))
        assert len(rows) == 1, (p, len(rows))
        r = rows[0]
        assert abs(float(r["Pressure (MPa)"]) - float(p)) < 1e-9, r["Pressure (MPa)"]
        sat_rows.append((p, r["Temperature (K)"], r["Volume (l, m3/kg)"], r["Enthalpy (l, kJ/kg)"],
                         r["Enthalpy (v, kJ/kg)"], r["Entropy (l, J/g*K)"], r["Entropy (v, J/g*K)"]))
    iso_rows = []
    for p in ISO_P:
        rows = fetch(f"iso-{p}", url({"Type": "IsoBar", "P": p, "TLow": "398.15", "THigh": "948.15", "TInc": "5"}))
        assert len(rows) >= 111, (p, len(rows))
        iso_rows += [(p, r["Temperature (K)"], r["Density (kg/m3)"], r["Enthalpy (kJ/kg)"], r["Entropy (J/g*K)"],
                      r["Phase"]) for r in rows]
    feed = fetch("feed-10", url({"Type": "IsoBar", "P": "10", "TLow": "315", "THigh": "325", "TInc": "0.5"}))
    assert len(feed) == 21 and all(r["Phase"] == "liquid" for r in feed), len(feed)
    feed_rows = [(r["Temperature (K)"], r["Density (kg/m3)"], r["Enthalpy (kJ/kg)"], r["Entropy (J/g*K)"])
                 for r in feed]
    # checks against the values that the book prints
    s10k = [r for r in sat_rows if r[0] == "0.01"][0]
    assert s10k[1].startswith("318.956") and s10k[3].startswith("191.80") and s10k[5].startswith("0.649195"), s10k
    top = [r for r in iso_rows if r[0] == "10" and r[1] == "773.15000"]
    assert top and top[0][5] == "vapor", top
    sums = {
        "extract/saturation.csv": write(
            "saturation.csv", "water on the line of saturation at chosen pressures, from the NIST Chemistry WebBook"
            " (SRD 69; IAPWS-95), eight digits, by data/B2/steam-tables/fetch.py; p in MPa, T in K, v_l in m3/kg, h"
            " in kJ/kg, s in kJ/(kg K), l the liquid and v the vapour, from the reference state of IAPWS-95",
            ["p_MPa", "T_K", "v_l", "h_l", "h_v", "s_l", "s_v"], sat_rows),
        "extract/isobars.csv": write(
            "isobars.csv", "water and steam on isobars from 398.15 K to 948.15 K, from the NIST Chemistry WebBook"
            " (SRD 69; IAPWS-95), eight digits, by data/B2/steam-tables/fetch.py; p in MPa, T in K, rho in kg/m3, h in"
            " kJ/kg, s in kJ/(kg K) from the reference state of IAPWS-95; the WebBook adds the states of saturation",
            ["p_MPa", "T_K", "rho_kgm3", "h_kJkg", "s_kJkgK", "phase"], iso_rows),
        "extract/feed.csv": write(
            "feed.csv", "liquid water at 10 MPa from 315 K to 325 K, from the NIST Chemistry WebBook (SRD 69;"
            " IAPWS-95), eight digits, by data/B2/steam-tables/fetch.py; T in K, rho in kg/m3, h in kJ/kg, s in"
            " kJ/(kg K) from the reference state of IAPWS-95",
            ["T_K", "rho_kgm3", "h_kJkg", "s_kJkgK"], feed_rows),
    }
    path = os.path.join(HERE, "SHA256SUMS")
    old = dict(reversed(ln.split()) for ln in open(path) if ln.strip()) if os.path.exists(path) else {}
    for name, digest in sums.items():
        if name in old:
            print(name, "is as before" if old[name] == digest else
                  f"changed: SHA-256 {digest}, before {old[name]}; check the WebBook")
    new = {n: d for n, d in sums.items() if n not in old}
    if new:
        with open(path, "a") as f:
            f.writelines(f"{d}  {n}\n" for n, d in sorted(new.items()))
    print(f"{len(sat_rows)} states of saturation, {len(iso_rows)} rows of isobars, {len(feed_rows)} of the feed")


if __name__ == "__main__":
    main()
