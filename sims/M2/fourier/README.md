# fourier

The discrete Fourier transform X_k = sum x_n e^{-2 pi i k n/N} of sampled signals, and of one month of hourly sea level at Boston. The program computes the DFT by the direct sum and by a radix-2 FFT, and the one-sided amplitude 2 |sum w_n x_n e^{-2 pi i f n dt}| / sum w_n at any frequency f with the rectangular window (no window) or the Hann window. A tone of amplitude A on a bin gives the height A with each window. It shows:

- Parseval's identity and the inverse transform;
- one peak for a pure tone on a bin, and the leakage of a tone half way between two bins, with and without the Hann window;
- aliasing above the Nyquist frequency f_s/2;
- the width of the spectrum of a tone burst against its length, Delta t Delta f = 1;
- the Lorentzian of a decaying note, with the full width gamma/pi at half height;
- the tidal lines in the hourly record of January 2025 at Boston.

It is the simulation `fourier` of M2, Chapter 9. With `-wav` it reads a recording instead, for the lab of that chapter.

## Run

```sh
cd sims
go run ./M2/fourier -out M2/fourier/out
```

Flags: `-tide` (the hourly record, "../data/M1/boston-tide-2025/extract/hourly.csv"), `-gamma` (the decay rate of the note, 2 per second, from 0.5 to 20), `-cycles` (the cycles of the tone bursts, "3,10,30", each from 1 to 100) and `-out` (the output folder). The record must have one value each hour with no gaps.

To analyse a recording, as in the lab `lab:fou-voice-spectrum`:

```sh
go run ./M2/fourier -wav vowels.wav -from 3.5 -dur 0.25 -out mine
```

The file must be a WAV file of 16-bit samples (the program takes the first channel). `-from` and `-dur` choose the piece in seconds (0.5 and 0.25), `-fmax` the highest frequency written (4000 Hz), and `-step` the step in frequency (0, the bin width 1/dur). The program writes `wav.csv` (the Hann amplitude and the level in dB below the largest) and `wav_peaks.csv` (the peaks less than 50 dB below the largest, refined by a parabola), and prints the peaks.

## Output

- `tone.csv`: the spectra of 1 s of signal at 1024 samples per second (resolution 1 Hz): a tone at 100 Hz with no window, and a tone at 100.5 Hz with no window and with the Hann window.
- `aliasing.csv`: for tones from 10 to 790 Hz sampled 400 times per second for 1 s (the accelerometer of a phone), the frequency of the largest peak and the alias |f - f_s round(f/f_s)|.
- `burst.csv`: the spectra of bursts of 3, 10 and 30 cycles of a tone at 100 Hz, at 1000 samples per second in a record of 4 s, each divided by its value at 100 Hz, from 0 to 200 Hz.
- `decay.csv`: the power spectrum of the note e^{-gamma t} cos(2 pi 100 t) for 16 s at 1000 samples per second, divided by its value at 100 Hz, and the Lorentzian 1/(1 + (2 pi (f - 100)/gamma)^2), from 96 to 104 Hz.
- `tide.csv`: the amplitude spectrum of the sea level with the mean removed, with no window and with the Hann window, from 0 to 3 cycles per day (cpd) in steps of 0.002 cpd.
- `tide_peaks.csv`: the peaks above 0.1 m from 0.5 to 2.5 cpd with each window, refined by a parabola through three points. A peak within half the resolution of a constituent (O1, K1, N2, M2 or S2) has its name; the other peaks have no name.
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- The FFT agrees with the direct sum to 7.6e-13 for 1024 samples, the inverse gives back the signal to 3.3e-15, and Parseval's identity sum |X_k|^2 = N sum |x_n|^2 holds to 2.1e-15.
- A tone on a bin gives one peak of height 1.000000000000; the largest other bin is 1.3e-14.
- A tone half way between two bins gives the peak 0.6383 with no window (2/pi = 0.6366 for one tone; the image at -f adds a little) and 0.8488 with the Hann window. 20 bins away the leakage is 1.8e-2 with no window and 4.3e-5 with the Hann window.
- At 400 samples per second, each tone from 10 to 790 Hz has its peak at the alias, with error 0. A tone at 300 Hz is seen at 100 Hz. The samples of cos(2 pi 130 t) and cos(2 pi 270 t) agree to 3.7e-13.
- The first zero of the spectrum of a burst is at 33.3333, 10.0000 and 3.3333 Hz from the tone for 3, 10 and 30 cycles (lengths 0.03, 0.1 and 0.3 s). The length times this width is 1.0000 for each burst.
- The decaying note with gamma = 2 per second has the full width 0.636622 Hz at half power; gamma/pi = 0.636620. Its Q is 100 Hz divided by the width, 157.08.
- The tide record has 744 hours with the mean 0.0716 m. The resolution 1/T is 1/31 cpd = 0.0323 cpd, and Parseval's identity holds to 2.2e-15. The peaks:

  | window | peak (cpd) | period (h) | amplitude (m) | constituent | period of the constituent (h) |
  | --- | --- | --- | --- | --- | --- |
  | Hann | 0.9341 | 25.69 | 0.132 | O1 | 25.82 |
  | Hann | 1.0008 | 23.98 | 0.181 | K1 | 23.93 |
  | Hann | 1.9318 | 12.42 | 1.335 | M2 | 12.42 |
  | none | 0.9298 | 25.81 | 0.138 | O1 | 25.82 |
  | none | 1.0007 | 23.98 | 0.191 | K1 | 23.93 |
  | none | 1.8869 | 12.72 | 0.341 | N2 | 12.66 |
  | none | 1.9316 | 12.42 | 1.333 | M2 | 12.42 |
  | none | 2.0088 | 11.95 | 0.332 | S2 | 12.00 |

  With no window there are 6 more peaks above 0.1 m near M2, at 1.82, 1.85, 1.98, 2.04, 2.08 and 2.11 cpd. They are side lobes of M2, spaced by about 1/T. The Hann window removes them.

### What one month can and cannot show

N2 is 0.036 cpd from M2 and S2 is 0.068 cpd from M2, so they are 1.1 and 2.1 resolution widths away. The Hann window makes the main lobe 2/T wide on each side, so N2 merges with M2 and S2 shows only as a shoulder on its side: the Hann spectrum has peaks only at O1, K1 and M2. With no window, the spectrum has peaks near N2 and S2, but the side lobes of M2 fall at the same frequencies and have heights of the same order, so the heights 0.34 and 0.33 m are not the amplitudes of N2 and S2. The amplitudes at the exact frequencies with no window are 0.138 (O1), 0.189 (K1), 0.246 (N2), 1.332 (M2) and 0.248 m (S2). To separate N2 and S2 from M2 a longer record is necessary (a resolution of 1/T much smaller than 0.036 cpd, so T of several months), or a least-squares fit of the five lines with their known frequencies, as in M1, Chapter 13.

## Tests

- The FFT of 256 complex samples agrees with the direct sum to 1e-10, the inverse gives back the samples to 1e-12, and Parseval's identity holds to 1e-13.
- A tone on a bin gives the height 1 in that bin and 0 in the others to 1e-12. A tone half way between two bins gives about 2/pi with no window and 0.8488 with the Hann window, the Hann window cuts the leakage 20 bins away by more than 100 times, and the amplitude at any frequency agrees with the FFT on a bin.
- cos at 37 Hz and at 63 Hz give the same samples at 100 samples per second, and 300 Hz at 400 samples per second has its peak at 100 Hz.
- The parabola through three points finds the top of a sampled parabola to 1e-12.
- The reader refuses a record with a missing hour, and reads 744 hours from the record of January 2025.
- The command writes the files; the summary has the FFT, Parseval, aliasing and decay results, the product 1 for each burst, and the peaks of O1, K1 and M2 with both windows, M2 near 1.932 cpd with an amplitude from 1.2 to 1.5 m, and no peak without a name in the Hann spectrum. The command refuses 0 cycles, gamma = 100 and a missing file.
- A WAV file of eight harmonics of 125 Hz, mono and stereo, reads back with its sample rate, and its spectrum has eight peaks within 0.5 Hz of 125n Hz. The reader refuses a file that is not WAV, and the command refuses a piece past the end of the recording.

## Data

The tide record is `data/M1/boston-tide-2025` (NOAA CO-OPS station 8443970, verified hourly heights for January 2025, in metres above mean sea level; `refs/noaa2026.yaml`). This program reads it from that folder and does not copy it.
