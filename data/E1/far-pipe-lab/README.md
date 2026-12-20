# Simulated readings of the magnet and pipe lab

The file of `extract/` holds **simulated readings**, not a measurement. `fetch.py` computes them from the model of the eddy-current drag of `ex:far-pipe-speed` in E1, Chapter 10, for `lab:far-magnet-pipe` (Section 10.7), with random errors, and fetches nothing. The book says so in the text and in the caption and the ALT of the figure that uses them, `fig:far-lab-times`.

The model: a magnet of mass M = 5.9 g and moment mu = 0.80 A m^2 falls along the axis of a pipe of length L = 1.00 m, mean radius a = 8.0 mm and wall w = 1.0 mm. The drag per unit speed is k = 45 mu0^2 mu^2 sigma w/(1024 a^4), so the terminal speed is v_t = M g/k, and the time of the fall from rest is L/v_t + v_t/g. The pipes are copper, sigma = 4.9e7 S/m, and aluminium 6063, sigma = 3.2e7 S/m, with g = 9.81 m/s^2. The model times are 9.19 s and 6.01 s. Each time has a random error of 0.10 s, the error of the start with the tap of a pen, and is rounded to 0.01 s. The docstring of `fetch.py` gives the details.

- `extract/times.csv`: ten runs for each pipe. The columns are `pipe` (`Cu` or `Al6063`), `run` (1 to 10) and `t_s` (the time of the fall, in s).

A real run of the lab should take the place of this file: see the doubt issue https://github.com/tamnd/physics3-handbook/issues/485.

Run `python fetch.py` (needs numpy) to make the file again; `SHA256SUMS` checks it.
