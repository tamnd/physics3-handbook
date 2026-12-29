"""F5, Chapter 10, fig:fft-leakage. Leakage, the Hann window and padding with zeros.

(a) As Example_leakage of sampling_test.go (fft, amplitudes and hann of _f5_10): a sine of 440 Hz and amplitude 1,
4096 samples at 48 kHz, its amplitudes in decibels for bins 0 to 120 (0 to 1406 Hz), without a window (black) and
with the Hann window times 2 (accent). (b) As Example_padding: 440 and 446 Hz, amplitude 1 each, with the Hann window
and no factor 2, each spectrum times pad/n so that padding keeps the height; 4096 samples (black dots, bins 34 to 41), the same padded to 65536 (black line), and 32768 samples
(accent), from 400 to 490 Hz. The peaks found by the rule of Example_padding are asserted.
"""

import math

from _f5_10 import amplitudes, db, fft, hann

from phb.figlib import FULL, figure, style
from phb.figlib import physics as ph

FS, N = 48000.0, 4096
W = hann(N)
X = [math.sin(2 * math.pi * 440 * j / FS) for j in range(N)]
PLAIN = amplitudes(fft(X))
HANN = amplitudes(fft([2 * W[j] * X[j] for j in range(N)]))
assert [f"{PLAIN[k]:.1e}" for k in (38, 85, 170)] == ["6.9e-01", "4.2e-03", "9.7e-04"]
assert [f"{HANN[k]:.1e}" for k in (38, 85, 170)] == ["8.7e-01", "2.8e-06", "1.0e-07"]
KS = list(range(121))
DF = FS / N


def spectrum(n, pad):
    w = hann(n)
    x = [w[j] * (math.sin(2 * math.pi * 440 * j / FS) + math.sin(2 * math.pi * 446 * j / FS)) for j in range(n)]
    a = [v * pad / n for v in amplitudes(fft(x + [0.0] * (pad - n)))]
    df = FS / pad
    lo, hi = int(400 / df), int(500 / df)
    top = max(a[lo:hi])
    peaks = [f"{k * df:.1f}" for k in range(lo + 1, hi) if a[k] > a[k - 1] and a[k] >= a[k + 1] and a[k] > top / 2]
    ks = [k for k in range(len(a)) if 400 <= k * df <= 490]
    return [k * df for k in ks], [a[k] for k in ks], peaks


S1 = spectrum(4096, 4096)
S2 = spectrum(4096, 65536)
S3 = spectrum(32768, 32768)
assert (S1[2], S2[2], S3[2]) == (["445.3"], ["443.1"], ["439.5", "445.3"])
TOP = max(max(S1[1]), max(S2[1]), max(S3[1]))
assert TOP < 0.75

ALT = ("Two plots side by side. Left, the amplitude in decibels, from -150 to 0, against the frequency from 0 to "
       "1400 Hz. Both curves peak near 440 Hz at about 0 dB. The black curve, without a window, falls slowly on "
       "both sides and is still near -50 dB at 1000 Hz. The accent curve, with the Hann window, falls much faster, "
       "below -100 dB from about 900 Hz on. Right, the amplitude from 0 to 0.75 against the frequency from 400 to 490 "
       "Hz. A few black dots and a smooth black curve through them make a single broad hump with its top near 443 "
       "Hz. An accent curve shows two narrow peaks, near 440 and 446 Hz.")


@figure("f5-10-leakage", size=(FULL, 2.4), panels=2, share=False, alt=ALT)
def leakage_fig(a, b):
    g = ph.Frame(a, (0, 1450), (-155, 8), box=(0, 0, 2.3, 1.8))
    g.axes("f", "\\text{amplitude}", "Hz", "dB", xticks=[0, 500, 1000], yticks=[-150, -100, -50, 0], grid=False)
    g.curve(([k * DF for k in KS], [db(PLAIN[k]) for k in KS]), color="ink", width=style.CTRL)
    g.curve(([k * DF for k in KS], [db(HANN[k]) for k in KS]), color="accent", width=style.CTRL)
    a.text(g(1000, -40), "no window", pos="above")
    a.text(g(1000, -125), "Hann", pos="above", color="accent")
    a.caption = "one tone of 440 Hz"
    h = ph.Frame(b, (398, 492), (0, 0.8), box=(0, 0, 2.3, 1.8))
    h.axes("f", "\\text{amplitude}", "Hz", "", xticks=[400, 420, 440, 460, 480], yticks=[0, 0.25, 0.5, 0.75], grid=False)
    h.curve((S2[0], S2[1]), color="ink", width=style.CTRL)
    for f, v in zip(S1[0], S1[1]):
        h.point(f, v, r=1.9)
    h.curve((S3[0], S3[1]), color="accent", width=style.CURVE)
    b.caption = "tones of 440 and 446 Hz"
