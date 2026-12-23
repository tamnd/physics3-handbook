# The harmonics of four instruments on the note A4, from the University of Iowa recordings

The file `extract/harmonics.csv` gives the strengths of the first twelve harmonics of the note A4 (about 440 Hz) on a flute, a B-flat clarinet, a violin and a guitar, each played fortissimo. The file `extract/guitar-envelope.csv` gives the rise and fall of the first three harmonics of the guitar note over the 7.5 s after the pluck. Both are measured by `fetch.py` from four recordings of the University of Iowa Musical Instrument Samples; the docstring of `fetch.py` gives the method.

The columns of `harmonics.csv` are `instrument`, `f1_Hz` (the measured fundamental), `n` (the number of the harmonic), `f_Hz` (the frequency of its peak) and `level_dB` (its amplitude against the strongest harmonic of the note, in decibels; -60 means at or below the noise). The columns of `guitar-envelope.csv` are `t_s` (the time from the pluck to the middle of a window of 0.05 s) and `h1_dB`, `h2_dB` and `h3_dB` (the amplitudes of harmonics 1, 2 and 3 against the largest amplitude of harmonic 1).

One recording is one example of an instrument. The player, the microphone, the room and the loudness shape the spectrum, so another flute on the same note gives other levels. The measured fundamentals are 444.75 Hz (flute), 440.50 Hz (clarinet), 442.50 Hz (violin) and 434.50 Hz (guitar).

B1 Chapter 9 draws the four spectra side by side and the decay of the guitar note.

Run `python3 -I fetch.py --raw DIR` (standard library only) to download the four AIFF files to `DIR`, check their SHA-256, measure them and compare with `extract/` and `SHA256SUMS`; add `--write` to write them again. The raw files, some 18 MB, are not in the repository.
