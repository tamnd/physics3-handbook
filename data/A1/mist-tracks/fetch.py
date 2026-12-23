"""Fetch MIST v1.2 evolutionary tracks of solar metallicity for A1 Chapter 9 (How stars die): five stars of 1, 2, 5,
15 and 25 solar masses from the pre-main sequence to the white dwarf (the low-mass ones) or to the ignition of carbon
in the core (the massive ones), with the start and the length of each phase.

Sources, fetched on 2026-12-23:
1. The packaged EEP tracks of MIST v1.2 (MESA Isochrones and Stellar Tracks; Choi et al. 2016, ApJ 823, 102; Dotter
   2016, ApJS 222, 8) for [Fe/H] = 0, [alpha/Fe] = 0 and initial rotation v/vcrit = 0.4, the tarball
   https://mist.science/data/tarballs_v1.2/MIST_v1.2_feh_p0.00_afe_p0.0_vvcrit0.4_EEPS.txz (112 MB; the old address
   https://waps.cfa.harvard.edu/MIST/data/tarballs_v1.2/ redirects there), checked by SHA-256. Only the members
   00100M, 00200M, 00500M, 01500M, 02400M and 02600M.track.eep are read, in memory; nothing is unpacked to disk.
   Rotation v/vcrit = 0.4 is the default of MIST (the first choice of its web interpolator); MIST turns the rotation
   off at low mass: just after the ZAMS the 1 solar mass track has no surface rotation.
2. The grid has no track of 25 solar masses (above 20 it has 22, 24, 26 and so on). The 25 solar mass track comes
   from the web interpolator of MIST, https://mist.science/interp_tracks.html, with version 1.2, v/vcrit = 0.4,
   a single mass of 25 and [Fe/H] = 0, theoretical output: the form posts to https://mist.science/track_form.php,
   which answers with a link to a zip file under https://mist.science/output/ holding 0250000M.track.eep. The
   script checks the SHA-256 of that file and that at each primary EEP its age and mass lie between those of the
   24 and 26 solar mass grid tracks.

What the script does (standard library only):
- Reads each track: the header (MIST version 1.2, Yinit 0.2703, Zinit 0.0142857, [Fe/H] 0, v/vcrit 0.4, the
  initial mass, the number of points and the primary EEPs) and the 77 columns.
- Writes extract/track-<mass>.csv with the columns eep, star_age, star_mass, log_L, log_Teff, log_R, phase,
  center_h1, center_he4, log_center_T, log_center_Rho, he_core_mass, c_core_mass, surface_he4. The tracks of 15 and
  25 solar masses (808 rows) are kept whole. The tracks of 1, 2 and 5 solar masses (1710 rows) are thinned to
  about 1460 rows: on the pre-main sequence (EEP 2 to 201) and after the AGB (EEP 1410 to 1709) every second
  (even-numbered) EEP is left out, except the primary EEPs, the first and last row of each phase, the rows of the
  events in events.csv and the rows of the largest and smallest log_L, log_R and log_Teff, which are always kept.
- Writes extract/phases.csv: for each track and each MIST phase code the first EEP, the EEP where the next phase
  starts, the ages there and the length, the mass at both ends, the largest log_L and log_R over the rows from
  the first EEP of the phase to the first EEP of the next phase (both included, so the RGB includes its tip at
  EEP 605, which MIST already codes as CHeB), and the final mass of the track.
- Writes extract/events.csv: the state of each star at the primary EEPs and at the largest luminosity and radius
  on the red giant branch (EEP 454 to 605), on the AGB (EEP 707 to 1409, low-mass tracks) and over the whole
  track after the ZAMS.

Run: python -I fetch.py  (the cache is $XDG_CACHE_HOME/physics3/mist-tracks)
"""
import csv
import hashlib
import io
import os
import re
import socket
import tarfile
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile

SITE = "https://mist.science/"
TARBALL = "MIST_v1.2_feh_p0.00_afe_p0.0_vvcrit0.4_EEPS.txz"
TAR_SHA = "64644c1be477ae72121bd822b5f0eb67538e7ad8e5374109f52bec8733f32fcb"
INTERP_SHA = "d7e19fa2135c4f024de784ef0c4652061fa18e252e59fcb133e58a265085a686"
GRID = {1.0: "00100M", 2.0: "00200M", 5.0: "00500M", 15.0: "01500M", 24.0: "02400M", 26.0: "02600M"}
MASSES = [1.0, 2.0, 5.0, 15.0, 25.0]
HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(os.environ.get("XDG_CACHE_HOME", os.path.expanduser("~/.cache")), "physics3", "mist-tracks")
EXTRACT = os.path.join(HERE, "extract")
UA = {"User-Agent": "Mozilla/5.0 (data check)"}
PHASE = {-1: "PMS", 0: "MS", 2: "RGB", 3: "CHeB", 4: "EAGB", 5: "TPAGB", 6: "postAGB"}
EEP_LOW = [(1, "PMS_start"), (202, "ZAMS"), (353, "IAMS"), (454, "TAMS"), (605, "RGB_tip"), (631, "ZACHeB"),
           (707, "TACHeB"), (808, "TPAGB_start"), (1409, "postAGB_start"), (1710, "WD_cooling_start")]
EEP_HIGH = EEP_LOW[:7] + [(808, "C_burn_start")]
COLS = ["star_age", "star_mass", "log_L", "log_Teff", "log_R", "phase", "center_h1", "center_he4", "log_center_T",
        "log_center_Rho", "he_core_mass", "c_core_mass", "surface_he4"]
EV_COLS = ["star_age", "star_mass", "log_L", "log_Teff", "log_R", "he_core_mass", "c_core_mass", "center_h1",
           "center_he4", "log_center_T", "log_center_Rho"]

# Where IPv6 does not work, urllib waits for its time-out before it tries IPv4. So try IPv4 first.
_getaddrinfo = socket.getaddrinfo
socket.getaddrinfo = lambda *a, **k: sorted(_getaddrinfo(*a, **k), key=lambda x: x[0] != socket.AF_INET)


def fetch(url: str, data: bytes | None = None) -> bytes:
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, data=data, headers=UA)
            with urllib.request.urlopen(req, timeout=600) as r:
                return r.read()
        except (urllib.error.URLError, OSError):
            if attempt == 4:
                raise
        time.sleep(5 * (attempt + 1))
    raise AssertionError


def cached(name: str, url: str) -> bytes:
    path = os.path.join(RAW, name)
    if not os.path.exists(path):
        data = fetch(url)
        with open(path, "wb") as f:
            f.write(data)
    return open(path, "rb").read()


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def grid_tracks() -> dict[float, str]:
    path = os.path.join(RAW, TARBALL)
    if not os.path.exists(path):
        cached(TARBALL, SITE + "data/tarballs_v1.2/" + TARBALL)
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    assert h.hexdigest() == TAR_SHA, ("the tarball changed", h.hexdigest())
    want = {f"{TARBALL[:-4]}/{stem}.track.eep": m for m, stem in GRID.items()}
    out = {}
    with tarfile.open(path, "r:xz") as tf:
        for member in tf:
            if member.name in want and member.isfile():
                out[want[member.name]] = tf.extractfile(member).read().decode("ascii")
    assert len(out) == len(GRID), sorted(out)
    return out


def interpolated_25() -> str:
    path = os.path.join(RAW, "interp-25.zip")
    if not os.path.exists(path):
        form = urllib.parse.urlencode({
            "version": "MIST1", "v_div_vcrit": "vvcrit0.4", "mass_type": "single", "mass_value": "25",
            "mass_range_low": "", "mass_range_high": "", "mass_range_delta": "", "mass_list": "",
            "new_met_value": "0", "alpha_value": "p0", "output_option": "theory", "output": "UBVRIplus",
            "Av_value": "0"}).encode()
        page = fetch(SITE + "track_form.php", form).decode("latin-1")
        link = re.search(r'href="(output/MIST_eep_[0-9a-f]+\.zip)"', page)
        assert link, page[:500]
        with open(path, "wb") as f:
            f.write(fetch(SITE + link[1]))
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        assert names == ["./0250000M.track.eep"], names
        data = z.read(names[0])
    assert sha(data) == INTERP_SHA, ("the interpolated track changed", sha(data))
    return data.decode("ascii")


def parse(text: str, mass: float) -> dict:
    lines = text.splitlines()
    assert lines[0].split("=")[1].strip() == "1.2", lines[0]
    y, z, feh, afe, vv = (float(v) for v in lines[4][1:].split())
    assert (y, z, feh, afe, vv) == (0.2703, 1.42857e-02, 0.0, 0.0, 0.4), lines[4]
    m0, npts, neep, ncol, _, kind = lines[7][1:].split()
    assert float(m0) == mass, (m0, mass)
    eeps = [int(v) for v in lines[8].split(":")[1].split()]
    names = lines[11][1:].split()
    assert len(names) == int(ncol) and names[-1] == "phase", names
    rows = [[float(v) for v in l.split()] for l in lines[12:] if l.strip()]
    assert len(rows) == int(npts) == eeps[-1] and all(len(r) == len(names) for r in rows)
    cols = {n: [r[i] for r in rows] for i, n in enumerate(names)}
    assert all(p == int(p) and int(p) in PHASE for p in cols["phase"])
    ages = cols["star_age"]
    assert all(b > a for a, b in zip(ages, ages[1:]))
    return {"mass": mass, "kind": kind, "eeps": eeps, "c": cols, "n": len(rows)}


def g7(x: float) -> str:
    return f"{x:.7g}"


def events(t: dict) -> list[tuple[str, int]]:
    c, n = t["c"], t["n"]
    out = [(name, e) for e, name in (EEP_LOW if t["kind"] == "low-mass" else EEP_HIGH)]
    assert [e for _, e in out] == t["eeps"], (t["mass"], t["eeps"])

    def arg(col: str, a: int, b: int, sign: int = 1) -> int:  # EEP of the largest value, EEPs a to b
        best = max(range(a - 1, b), key=lambda i: (sign * c[col][i], -i))
        return best + 1

    out.append(("RGB_max_L", arg("log_L", 454, 605)))
    out.append(("RGB_max_R", arg("log_R", 454, 605)))
    if t["kind"] == "low-mass":
        out.append(("AGB_max_L", arg("log_L", 707, 1409)))
        out.append(("AGB_max_R", arg("log_R", 707, 1409)))
    out.append(("max_L_after_ZAMS", arg("log_L", 202, n)))
    out.append(("max_R_after_ZAMS", arg("log_R", 202, n)))
    out.append(("final", n))
    return out


def write_track(t: dict, path: str) -> int:
    c, n = t["c"], t["n"]
    keep = [True] * n
    if n > 1500:
        for e in list(range(2, 202)) + list(range(1410, 1710)):
            if e % 2 == 0:
                keep[e - 1] = False
        must = set(t["eeps"]) | {e for _, e in events(t)}
        ph = c["phase"]
        for i in range(n):
            if (i > 0 and ph[i] != ph[i - 1]) or (i < n - 1 and ph[i] != ph[i + 1]):
                must.add(i + 1)
        for col in ("log_L", "log_R", "log_Teff"):
            must.add(max(range(n), key=lambda i: c[col][i]) + 1)
            must.add(min(range(n), key=lambda i: c[col][i]) + 1)
        for e in must:
            keep[e - 1] = True
    with open(path, "w", newline="") as f:
        f.write(f"# MIST v1.2, [Fe/H] = 0, v/vcrit = 0.4, initial mass {t['mass']:g} M_sun "
                f"({'web interpolator' if t['mass'] == 25.0 else 'packaged EEP track'}); Choi et al. 2016, Dotter 2016\n")
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["eep"] + COLS)
        k = 0
        for i in range(n):
            if not keep[i]:
                continue
            k += 1
            w.writerow([i + 1, f"{c['star_age'][i]:.10g}"] + [str(int(c[x][i])) if x == "phase" else g7(c[x][i])
                                                               for x in COLS[1:]])
    return k


def main():
    os.makedirs(RAW, exist_ok=True)
    os.makedirs(EXTRACT, exist_ok=True)
    texts = grid_tracks()
    texts[25.0] = interpolated_25()
    tracks = {m: parse(texts[m], m) for m in texts}

    # The interpolated 25 solar mass track against its neighbours in the grid.
    lo, mid, hi = tracks[24.0], tracks[25.0], tracks[26.0]
    for e in mid["eeps"]:
        for col in ("star_age", "star_mass"):
            a, b, x = lo["c"][col][e - 1], hi["c"][col][e - 1], mid["c"][col][e - 1]
            assert min(a, b) <= x <= max(a, b), (e, col, a, x, b)
    print("25 M_sun (interpolated): age and mass at every primary EEP lie between the 24 and 26 M_sun tracks")

    phase_rows, event_rows = [], []
    for m in MASSES:
        t = tracks[m]
        c, n = t["c"], t["n"]
        k = write_track(t, os.path.join(EXTRACT, f"track-{m:.1f}.csv"))
        final = c["star_mass"][-1]
        ph = [int(p) for p in c["phase"]]
        starts = [i for i in range(n) if i == 0 or ph[i] != ph[i - 1]]
        assert len(starts) == len(set(ph[i] for i in starts)), (m, starts)  # each phase is one run
        print(f"{m:g} M_sun: {n} rows, {k} kept; {t['kind']}; final mass {final:.4f}")
        for j, s in enumerate(starts):
            e = starts[j + 1] if j + 1 < len(starts) else n - 1
            span = range(s, e + 1)
            lmax = max(c["log_L"][i] for i in span)
            rmax = max(c["log_R"][i] for i in span)
            dur = c["star_age"][e] - c["star_age"][s]
            phase_rows.append([f"{m:g}", ph[s], PHASE[ph[s]], s + 1, e + 1, f"{c['star_age'][s]:.10g}",
                               f"{c['star_age'][e]:.10g}", f"{dur:.6g}", g7(c["star_mass"][s]), g7(c["star_mass"][e]),
                               f"{lmax:.4f}", f"{rmax:.4f}", f"{final:.4f}"])
            print(f"  phase {ph[s]:2d} {PHASE[ph[s]]:8s} EEP {s + 1:5d} to {e + 1:5d}: start {c['star_age'][s]:.6e} yr, "
                  f"lasts {dur:.4e} yr; max log L {lmax:.3f}, max log R {rmax:.3f}")
        for name, e in events(t):
            i = e - 1
            event_rows.append([f"{m:g}", name, e, ph[i]] + [f"{c['star_age'][i]:.10g}"] + [g7(c[x][i]) for x in EV_COLS[1:]])
            print(f"  {name:18s} EEP {e:5d} phase {ph[i]:2d} age {c['star_age'][i]:.6e} M {c['star_mass'][i]:.4f} "
                  f"L {10 ** c['log_L'][i]:.4g} R {10 ** c['log_R'][i]:.4g} Teff {10 ** c['log_Teff'][i]:.0f} "
                  f"Mhe {c['he_core_mass'][i]:.4f} Mc {c['c_core_mass'][i]:.4f}")

    with open(os.path.join(EXTRACT, "phases.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["initial_mass", "phase", "phase_name", "eep_start", "eep_end", "age_start_yr", "age_end_yr",
                    "duration_yr", "mass_start", "mass_end", "log_L_max", "log_R_max", "final_mass"])
        w.writerows(phase_rows)
    with open(os.path.join(EXTRACT, "events.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["initial_mass", "event", "eep", "phase"] + EV_COLS)
        w.writerows(event_rows)

    out = sorted(os.listdir(EXTRACT))
    sums = os.path.join(HERE, "SHA256SUMS")
    new = "".join(f"{sha(open(os.path.join(EXTRACT, p), 'rb').read())}  extract/{p}\n" for p in out)
    if os.path.exists(sums):
        old = open(sums).read()
        print("the extract is as before" if old == new else f"a checksum changed:\nnow\n{new}before\n{old}")
    else:
        with open(sums, "w") as f:
            f.write(new)


if __name__ == "__main__":
    main()
