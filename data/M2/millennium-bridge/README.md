# The London Millennium Footbridge: modes, damping and walkers

Typed values from Dallard et al. (2001), the report of the engineers on the sway of the bridge after its opening on 10 June 2000. `fetch.py` holds the values and writes the extract; it downloads nothing.

- `extract/modes.csv`: Table 3 of the paper. Columns `mode` (CL central span lateral, CV central span vertical, SL south span lateral, NL north span lateral), `f_meas_hz` and `f_anal_hz` (measured and computed frequency in Hz), `m_meas_lo_t` and `m_meas_hi_t` (measured modal mass in t, as a range; empty for NL1), `m_anal_t` (computed modal mass in t).
- `extract/facts.json`: the measured damping (0.6 to 0.8 per cent of critical), the walking force coefficient (300 N s/m from 0.5 to 1.0 Hz), the formula of the limiting number of walkers, the crowd tests, the opening day and the retrofit.

M2, Chapter 3 (Section 3.6) uses these values for the limiting number of walkers and for the figure `m2-03-millennium`. That figure is a model drawn from these values, not a record of the sway: the published papers give no table of the sway against the number of walkers. A real record of that kind would be welcome: see the doubt issue https://github.com/tamnd/physics3-handbook/issues/458.

Run `python fetch.py` (standard library only) to write the extract again; `python fetch.py --check` checks it against `SHA256SUMS`.
