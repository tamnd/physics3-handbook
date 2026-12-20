# Simulated readings of the pendulum decay lab

The files of `extract/` are **simulated readings**, not a measurement. `fetch.py` computes them from a model of the pendulum of `lab:dmp-pendulum-decay` in M2, Chapter 2 (Section 2.6), with random errors, and fetches nothing. The book says so in the text and in the caption of every figure that uses them.

The model: a plastic bottle of 0.50 L filled with wet sand, m = 0.950 kg, 6.5 cm across and 20 cm tall, on a thread with its centre L = 1.000 m below the pivot. In air it has a linear loss b = 0.0019 kg/s and the quadratic drag of air with C_D = 1.2. In water it has the buoyancy of 0.50 kg of water, an added mass of 0.50 kg, the quadratic drag of water with C_D = 1.2 and a linear loss b = 0.030 kg/s. The walls of the bucket and the thread under the water are left out. Tracker follows a tape flag on the thread 0.600 m below the pivot; each flag reading has a random error of 0.5 mm. The docstring of `fetch.py` gives the details.

- `extract/air.csv`: the 101 maxima on the side of the release in air (100 swings).
- `extract/water.csv`: the 13 turning points on both sides in water (12 half swings).

The columns are `n` (the number of the swing in air, of the half swing in water), `t_s` (the time in s), `flag_mm` (the amplitude at the flag in mm) and `bob_mm` (the amplitude of the centre of the bottle in mm, flag_mm times L/l_f).

A real run of the lab should take the place of these files: see the doubt issue https://github.com/tamnd/physics3-handbook/issues/404.

Run `python fetch.py` (standard library only) to make the files again; `SHA256SUMS` checks them.
