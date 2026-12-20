# Simulated readings of the coupled pendulums lab

The files of `extract/` are **simulated readings**, not a measurement. `fetch.py` computes them from the model of the cord of `lab:cpl-coupled-pendulums` in M2, Chapter 4 (Section 4.6, `eq:cpl-lab-modes`), with random errors, and fetches nothing. The book says so in the text and in the caption and the ALT of every figure that uses them.

The model: two equal bottles hang on threads of L = 0.50 m from two knots on a cord. The cord is tied at two points D = 1.20 m apart, has the length S = 1.22 m between the ties and does not stretch. The knots are d apart, at equal distances from the middle, so each one hangs h = sqrt(((S - d)/2)^2 - ((D - d)/2)^2) below the line between the ties. With g = 9.81 m/s^2 the modes have omega1 = sqrt(g/(L + h)) and omega2 = sqrt(g/(L + h d/D)), and the beat period is T_b = 2 pi/(omega2 - omega1). No input is rounded. Each sag that is read has a random error of 1.5 mm, each time of 20 swings one of 0.03 s, and each time of rest one of 0.5 s. The docstring of `fetch.py` gives the details.

- `extract/runs.csv`: one row for each of the five runs, d = 0.20, 0.35, 0.50, 0.65 and 0.80 m. The columns are `d_m` (the distance between the knots in m), `h_cm` (the sag that was read, in cm), `t20_mode1_s` and `t20_mode2_s` (the times of 20 swings of each pure mode, in s).
- `extract/rest.csv`: the times of rest of bottle 1 in the beats, four for each run with T_b < 40 s and three for the others. The columns are `d_m`, `n` (0, 1, 2, ...) and `t_s` (the time in s).

A real run of the lab should take the place of these files: see the doubt issue https://github.com/tamnd/physics3-handbook/issues/446.

Run `python fetch.py` (standard library only) to make the files again; `SHA256SUMS` checks them.
