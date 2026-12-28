# Simulated readings of the glass lab of F6

The files of `extract/` are **simulated readings**, not a measurement. `fetch.py` computes them from a model of a tapped glass and of the audio spectrum that a phone shows, for `lab:nlf-glass` in F6, Chapter 3 (Section 3.6), and fetches nothing. The book says so in the text, in the caption and the ALT of every figure that uses them, and in the exercises that use them.

The model: a tap starts a free ring of the rim, a sine that decays as exp(-t/tau). Its power spectrum is a Lorentzian of full width Gamma = 1/(pi tau), and its amplitude spectrum is the square root of that curve. The room adds white noise of 0.020 to each sample. The phone samples at 48 000 Hz, takes one block of 16 384 samples (0.341 s, no window), and reports 2000 |X_k| / N at frequencies 2.930 Hz apart, rounded to 0.001. The docstring of `fetch.py` gives the details.

- `extract/held.csv` (columns `f_hz`, `amplitude`): the glass held by its bowl, which the hand damps: f0 = 784.0 Hz, Gamma = 12.0 Hz, so tau = 26.5 ms and Q = 65.3. 137 bins from 600.586 to 999.023 Hz.
- `extract/free.csv` (same columns and bins): the same glass held by its stem, which rings freely: f0 = 790.0 Hz, Gamma = 0.80 Hz, so tau = 0.398 s and Q = 988. Its peak is narrower than one bin and its ring outlasts the block, so a fit of its width measures the block, not the glass; the book uses it to show where the method fails.

The amplitudes are in arbitrary units: a phone reports the level of a sound in units of its own.

A real run of the lab, with a phone and phyphox, should take the place of these files.

Run `python fetch.py` (standard library only) to make the files again; `python fetch.py --check` checks them against `SHA256SUMS`.
