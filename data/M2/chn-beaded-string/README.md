# Simulated readings of the beaded string lab

The files of `extract/` are **simulated readings**, not a measurement. `fetch.py` computes them from the model of the beaded string of `lab:chn-beaded-string` in M2, Chapter 5 (Section 5.6), with random errors, and fetches nothing. The book says so in the text and in the caption and the ALT of every figure that uses them.

The model: a piece of round elastic cord has two marks l0 = 0.800 m apart when it is slack, and the band constant k_b = 6.0 N/m between them. The marks are clamped D = 1.200 m apart. Five beads, each two nuts of 10 g and two cable ties, together m = 20.6 g, sit on the cord a = D/6 = 0.200 m apart. The total mass of the five beads on a kitchen scale is 103 g. Their weight bends the cord by the angle mg/F at each bead, so the middle bead hangs s = 4.5 a mg/F below the line of the clamps, and the cord is longer than D by dL = 8.75 a (mg/F)^2. With g = 9.81 m/s^2 the tension F = k_b (D + dL - l0) is 2.470 N. The ends are fixed, and mode n has f_n = (omega_0/pi) sin(n pi/12) with omega_0 = sqrt(F/(m a)), and the shape sin(j n pi/6) for the beads j = 1 to 5. No input is rounded. Each length of the calibration and the sag have a random error of 2 mm, each time of 10 swings one of 0.006 s, and each displacement of a bead one of 0.7 mm. The docstring of `fetch.py` gives the details.

- `extract/calibration.csv`: the calibration of the cord, which hangs from one mark with a bag of mass M at the other. The columns are `M_kg` (the mass of the bag in kg) and `l_m` (the length between the marks in m), for M = 0.100 to 0.400 kg.
- `extract/sag.csv`: the column `s_m`, the sag of the middle bead below the line of the clamps, in m.
- `extract/modes.csv`: one row for each mode. The columns are `n` (the mode, 1 to 5) and `t10_s` (the time of 10 free swings of bead 1, in s).
- `extract/shapes.csv`: one row for each mode. The columns are `n` and `y1_mm` to `y5_mm`, the displacements of beads 1 to 5 in the frame of the largest swing, in mm, upward positive.

A real run of the lab should take the place of these files: see the doubt issue https://github.com/tamnd/physics3-handbook/issues/480.

Run `python fetch.py` (standard library only) to make the files again; `SHA256SUMS` checks them.
