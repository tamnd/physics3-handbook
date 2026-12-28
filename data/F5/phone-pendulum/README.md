# Simulated readings of the large-swing pendulum lab

The file of `extract/` holds **simulated readings**, not a measurement. `fetch.py` computes them from a model of the pendulum of `lab:ham-large-swing` in F5, Chapter 7 (Section 7.6), with random errors, and fetches nothing. The book says so in the text and in the caption of the figure that uses them.

The model: a phone in a pouch hangs on a light string, its centre 0.75 m below the pivot, and swings in a plane. The angle obeys θ'' = -(g/L) sin θ - γθ', with g = 9.81 m/s² and the damping γ = 0.004 1/s of the air. The phone is held with the string level, at 90°, until t = 1 s and is then let go. The gyroscope reads the rate θ' 100 times a second for 61 s, with a bias of 0.003 rad/s and a random error of standard deviation 0.010 rad/s (seed 7), rounded to 0.0001 rad/s. The docstring of `fetch.py` gives the details.

- `extract/gyro.csv`: the 6100 readings, with the columns `t_s` (the time in s) and `w_rad_s` (the rate of turn about the axis at right angles to the plane of the swing, in rad/s).

A real run of the lab should take the place of this file. Record it with the "Gyroscope (rotation rate)" experiment of phyphox at 100 readings per second, export it as CSV, and keep the time and the axis at right angles to the swing.

Run `python fetch.py` (standard library only) to make the file again; `SHA256SUMS` checks it.
