# Simulated log of the satellite lab

The file `extract/gnss-log.csv` holds **simulated readings**, not a measurement. `fetch.py` computes them from a model of the phone of `lab:dop-gnss` in R1, Chapter 10 (Section 10.6), with random errors, and fetches nothing. The book says so in the text of the lab and in the caption of `fig:dop-gnss`, which plots the same readings after the drift of the clock is taken off.

The model: a phone lies at latitude 45 degrees on an Earth that turns. Four satellites of GPS move on circles of radius 26 562 km at 55 degrees to the equator, and the phone logs each of them every 30 s for one hour while it is more than 10 degrees above the horizon. The true rate of change of the distance gets a random error of standard deviation 0.2 m/s (seed 10), and the drift of the phone's clock, 650 ns/s plus 0.5 ns/s per minute, adds 0.2998 m/s per ns/s to every rate. The docstring of `fetch.py` gives the details.

- `extract/gnss-log.csv`: the 443 rows of GPS, already taken from the rows "Raw" of a log, with the columns `TimeSeconds` (from the start of the log; a real log gives the time in nanoseconds), `Svid`, `ConstellationType`, `CarrierFrequencyHz`, `PseudorangeRateMetersPerSecond` (uncorrected, positive away), `PseudorangeRateUncertaintyMetersPerSecond`, `DriftNanosPerSecond` and `Cn0DbHz`.

Use it for steps 3 to 6 of the lab. A real log should take its place.

Run `python fetch.py` (standard library only) to make the file again; `SHA256SUMS` checks it.
