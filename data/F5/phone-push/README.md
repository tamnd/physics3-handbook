# Simulated readings of the phone push lab

The files of `extract/` are **simulated readings**, not a measurement. `fetch.py` computes them from a model of the phone of `lab:drv-phone-push` in F5, Chapter 4 (Section 4.6), with random errors, and fetches nothing. The book says so in the text and in the caption of the figure that uses them.

The model: a finger pushes a phone that lies flat on a table along its long axis. The push gives the acceleration P sin²(π(t - t0)/τ) for t0 < t < t0 + τ, with P = 20 m/s², t0 = 1.003 s and τ = 0.15 s. Kinetic friction gives the deceleration μg with μ = 0.25 and g = 9.81 m/s² while the phone moves. The accelerometer reads every 0.01 s for 4 s, with an offset of 0.018 m/s² and a random error of standard deviation 0.030 m/s² (seed 2026), rounded to 0.001 m/s². The docstring of `fetch.py` gives the details.

- `extract/push.csv`: the 400 readings, with the columns `t_s` (the time in s) and `a_mps2` (the acceleration along the long axis in m/s²).
- `extract/ruler.csv`: the slide distance read with a ruler, in m, and its standard uncertainty in m.

A real run of the lab should take the place of these files.

Run `python fetch.py` (standard library only) to make the files again; `SHA256SUMS` checks them.
