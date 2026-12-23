"""Fetch four recordings of the note A4 from the University of Iowa Musical Instrument Samples, and measure the
strengths of their harmonics and the envelope of the guitar note.

The recordings (https://theremin.music.uiowa.edu/MIS.html, by Lawrence Fritts and the Electronic Music Studios of
the University of Iowa) are AIFF files. Four are used, each played fortissimo:

    flute     Flute.nonvib.ff.A4.stereo.aif        a flute without vibrato, one note
    clarinet  BbClarinet.ff.A4.stereo.aif          a B-flat clarinet, one note (named by its sounding pitch)
    violin    Violin.arco.ff.sulA.A4.stereo.aif    a violin, bowed, the open A string
    guitar    Guitar.ff.sul_E.E4B4.mono.aif        a guitar, plucked, the eight notes E4 to B4 up the high E
                                                   string; the sixth note is A4, at the fifth fret

For each note the program takes a stretch of 0.50 s (the steady part of a held note, or the guitar note from
0.10 s after the pluck), multiplies it by a Hann window, finds the fundamental f1 as the frequency between 400 and
480 Hz with the most power, and then the amplitude at each harmonic n f1 for n = 1 to 12 (the highest of a small
range of frequencies within 0.4 percent of n f1, which allows for a slightly sharp overtone). The amplitudes come
from a direct sum over the samples (the Goertzel sum), so nothing beyond the standard library is needed.

extract/harmonics.csv       instrument, f1_Hz (the measured fundamental), n, f_Hz (the frequency of the peak) and
                            level_dB (the amplitude of harmonic n against the strongest harmonic of that note, in
                            decibels, 20 log10 of the amplitude ratio, rounded to 0.1 dB). A level below -60 dB is
                            at the noise of the recording and is written as -60.
extract/guitar-envelope.csv t_s (the time from the pluck to the middle of a window of 0.05 s, in steps of 0.05 s)
                            and h1_dB, h2_dB, h3_dB (the amplitudes of harmonics 1, 2 and 3 of the guitar A4 in that
                            window, against the largest amplitude of harmonic 1, rounded to 0.1 dB; a level below
                            -60 dB is written as -60). The recording has a slow rumble below 50 Hz that is stronger
                            than the note after the first second, so the envelope follows the harmonics one by one
                            and not the root mean square of the whole signal.

The levels are measured by this program from the recordings; the uncertainty of a level is about 1 dB for the
strong harmonics and grows near -60 dB, and the fundamental is found to 0.25 Hz. The microphone, the room and the
player shape the spectrum too, so one recording is one example of each instrument, not the instrument itself.

Use:
    python3 -I fetch.py --raw DIR           download the files to DIR (if not there), check their SHA-256, measure,
                                            and compare with extract/ and SHA256SUMS
    python3 -I fetch.py --raw DIR --write   the same, and write extract/ and SHA256SUMS again
"""

import csv
import hashlib
import io
import math
import os
import struct
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://theremin.music.uiowa.edu/sound%20files/"
FILES = [
    ("flute", "MIS%20Pitches%20-%202014/Woodwinds/Flute/Flute.nonvib.ff.A4.stereo.aif",
     "8d88e7d45739499a0feb0edadd9179486f0bf66bff641af7b84fb1bce9ab7e40", None),
    ("clarinet", "MIS%20Pitches%20-%202014/Woodwinds/Bb%20Clarinet//BbClarinet.ff.A4.stereo.aif",
     "afeb4feed0505362eda4aad5f070d4f966d0db710fe4bc4511f113d1fcd20f3f", None),
    ("violin", "MIS%20Pitches%20-%202014/Strings/Violin/Violin.arco.ff.sulA.A4.stereo.aif",
     "d6da87eedece3fd1d170fef8096c57fa37d0512bf17bcc0cad456e7fbbe8eea1", None),
    ("guitar", "MIS/Piano_Other/guitar/Guitar.ff.sul_E.E4B4.mono.aif",
     "8e2acd05d89e3d9e784f4e2846de89af915b6daa566bf6e9302bab40aacb0b6b", 6),
]
NHARM = 12
SPAN = 0.50
FLOOR = -60.0
STEP = 0.05
AGENT = "Mozilla/5.0 (data check)"


def ext80(b):
    """The IEEE 754 80-bit extended float of AIFF (the sample rate)."""
    exp, hi, lo = struct.unpack(">HII", b)
    sign = -1 if exp & 0x8000 else 1
    exp &= 0x7FFF
    if exp == 0 and hi == 0 and lo == 0:
        return 0.0
    return sign * (hi * 2.0 ** -31 + lo * 2.0 ** -63) * 2.0 ** (exp - 16383)


def read_aiff(data):
    """The first channel of an AIFF file as a list of floats in -1..1, and the sample rate."""
    if data[:4] != b"FORM" or data[8:12] != b"AIFF":
        raise ValueError("not an AIFF file")
    pos, comm, ssnd = 12, None, None
    while pos + 8 <= len(data):
        cid, size = data[pos:pos + 4], struct.unpack(">I", data[pos + 4:pos + 8])[0]
        body = data[pos + 8:pos + 8 + size]
        if cid == b"COMM":
            ch, frames, bits = struct.unpack(">hIh", body[:8])
            comm = (ch, frames, bits, ext80(body[8:18]))
        elif cid == b"SSND":
            off = struct.unpack(">I", body[:4])[0]
            ssnd = body[8 + off:]
        pos += 8 + size + (size & 1)
    ch, frames, bits, rate = comm
    width = (bits + 7) // 8
    step = width * ch
    full = float(1 << (8 * width - 1))
    out = []
    for i in range(frames):
        b = ssnd[i * step:i * step + width]
        out.append(int.from_bytes(b, "big", signed=True) / full)
    return out, rate


def rms_frames(x, rate, dt):
    """The root mean square of x over frames of dt seconds."""
    m = max(1, int(round(dt * rate)))
    return [math.sqrt(sum(v * v for v in x[i:i + m]) / m) for i in range(0, len(x) - m + 1, m)]


def onsets(env, jump=4.0, back=5, gap=150):
    """The frames where the envelope grows by the factor jump (12 dB) within back frames, at least gap frames
    after the last one, and above 0.3 times its largest value: the plucks of the guitar, which come some 7 s apart."""
    out, last, top = [], -gap, max(env)
    if max(env[:back]) > 0.3 * top:          # a recording that starts with a pluck
        out, last = [0], 0
    for i in range(back, len(env)):
        if env[i] > 0.3 * top and env[i] > jump * env[i - back] and i - last >= gap:
            out.append(i)
            last = i
    return out


def amplitude(seg, rate, f):
    """The amplitude of the frequency f in the windowed segment seg (Goertzel)."""
    w = 2.0 * math.pi * f / rate
    c = 2.0 * math.cos(w)
    s1 = s2 = 0.0
    for v in seg:
        s1, s2 = v + c * s1 - s2, s1
    re = s1 - s2 * math.cos(w)
    im = s2 * math.sin(w)
    return math.hypot(re, im)


def measure(x, rate, note):
    """The fundamental, the harmonics and (for a plucked note) the envelope of one recording."""
    dt = 0.02
    env = rms_frames(x, rate, dt)
    starts = onsets(env)
    if note is None:
        top = max(range(len(env)), key=lambda i: env[i])
        held = [i for i in range(len(env)) if env[i] >= 0.5 * env[top]]
        mid = (held[0] + held[-1]) // 2
        i0 = int((mid * dt - SPAN / 2) * rate)
        stop = None
    else:
        on = starts[note - 1]
        i0 = int((on * dt + 0.10) * rate)
        stop = starts[note] if len(starts) > note else len(env)
    n = int(SPAN * rate)
    seg = [x[i0 + k] * (0.5 - 0.5 * math.cos(2.0 * math.pi * k / (n - 1))) for k in range(n)]
    best = max((amplitude(seg, rate, 400.0 + 0.25 * j), 400.0 + 0.25 * j) for j in range(321))
    f1 = best[1]
    harm = []
    for k in range(1, NHARM + 1):
        cand = [k * f1 * (1.0 + 0.001 * j) for j in range(-4, 5)]
        a, f = max((amplitude(seg, rate, fc), fc) for fc in cand)
        harm.append((k, f, a))
    top = max(a for _, _, a in harm)
    rows = [(k, round(f, 1), max(FLOOR, round(20.0 * math.log10(a / top), 1))) for k, f, a in harm]
    envelope = None
    if note is not None:
        on = starts[note - 1] * dt
        end = stop * dt - 0.10
        m = int(STEP * rate)
        win = [0.5 - 0.5 * math.cos(2.0 * math.pi * k / (m - 1)) for k in range(m)]
        amps = []
        t = 0.0
        while on + t + STEP <= end:
            j0 = int((on + t) * rate)
            seg = [x[j0 + k] * win[k] for k in range(m)]
            amps.append((t + STEP / 2, [amplitude(seg, rate, k * f1) for k in (1, 2, 3)]))
            t = round(t + STEP, 6)
        peak = max(a[0] for _, a in amps)
        envelope = [(tm, [max(FLOOR, round(20.0 * math.log10(max(v, 1e-12) / peak), 1)) for v in a])
                    for tm, a in amps]
    return f1, rows, envelope


def fetch(raw, name, sha):
    path = os.path.join(raw, os.path.basename(name).replace("%20", " "))
    if not os.path.exists(path):
        req = urllib.request.Request(BASE + name, headers={"User-Agent": AGENT})
        with urllib.request.urlopen(req, timeout=120) as r:
            data = r.read()
        with open(path, "wb") as f:
            f.write(data)
    data = open(path, "rb").read()
    got = hashlib.sha256(data).hexdigest()
    if got != sha:
        raise SystemExit("checksum of %s is %s, not %s" % (path, got, sha))
    return data


def tables(raw):
    harm, env = [], None
    for inst, name, sha, note in FILES:
        x, rate = read_aiff(fetch(raw, name, sha))
        f1, rows, envelope = measure(x, rate, note)
        for k, f, lev in rows:
            harm.append((inst, "%.2f" % f1, k, "%.1f" % f, "%.1f" % lev))
        if envelope is not None:
            env = [("%.3f" % t,) + tuple("%.1f" % v for v in lev) for t, lev in envelope]
    return {"harmonics.csv": (["instrument", "f1_Hz", "n", "f_Hz", "level_dB"], harm),
            "guitar-envelope.csv": (["t_s", "h1_dB", "h2_dB", "h3_dB"], env)}


def as_text(head, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return buf.getvalue()


def main():
    args = sys.argv[1:]
    if "--raw" not in args:
        raise SystemExit(__doc__)
    raw = args[args.index("--raw") + 1]
    os.makedirs(raw, exist_ok=True)
    out = {k: as_text(*v) for k, v in tables(raw).items()}
    sums = []
    for k in sorted(out):
        path = os.path.join(HERE, "extract", k)
        if "--write" in args:
            with open(path, "w") as f:
                f.write(out[k])
        elif open(path).read() != out[k]:
            raise SystemExit("extract/%s differs from the measurement" % k)
        sums.append("%s  extract/%s\n" % (hashlib.sha256(out[k].encode()).hexdigest(), k))
    if "--write" in args:
        with open(os.path.join(HERE, "SHA256SUMS"), "w") as f:
            f.writelines(sums)
    elif open(os.path.join(HERE, "SHA256SUMS")).read() != "".join(sums):
        raise SystemExit("SHA256SUMS differs")
    print("ok: %d files" % len(out))


if __name__ == "__main__":
    main()
