# Simulated readings of the wine glass lab

The files of `extract/` are **simulated readings**, not a measurement. `fetch.py` computes them from a model of the wine glass of `lab:rsn-glass-resonance` in M2, Chapter 3 (Section 3.7), with random errors, and fetches nothing. The book says so in the text, in the caption and the ALT of every figure that uses them, and in the exercise that uses `second.csv`.

The model: the lowest mode of the rim of the glass has f0 = 810.0 Hz and Q = 900, so its full width is f0/Q = 0.900 Hz and a free ring decays as exp(-gamma t/2) with gamma = 2 pi f0/Q = 5.655 1/s. The docstring of `fetch.py` gives the details.

- `extract/sweep.csv` (columns `f_hz`, `amplitude`): the stepped sweep. One phone plays a steady tone from 808.0 Hz to 812.0 Hz in steps of 0.1 Hz; the other reads the amplitude of the sound near the rim once the glass has settled. The microphone also hears the tone itself, with an amplitude of 0.030 of the peak, and each reading has a random error of 1.5 %.
- `extract/ring.csv` (columns `t_s`, `amplitude`): the ring-down after a gentle tap, the amplitude of the ring every 0.05 s from 0 to 1.50 s. The noise of the room, 0.004, adds to it in quadrature, and each reading has a random error of 2 %.
- `extract/second.csv` (columns `t_s`, `amplitude`): the ring-down of a second glass with f0 = 1240.0 Hz and Q = 700, every 0.05 s from 0 to 0.60 s, with the same noise and errors, for `exr:rsn-glass-data`.

The amplitudes are in arbitrary units: a phone reports the level of a sound in units of its own.

A real run of the lab should take the place of these files: see the doubt issue https://github.com/tamnd/physics3-handbook/issues/458.

Run `python fetch.py` (standard library only) to make the files again; `SHA256SUMS` checks them.
