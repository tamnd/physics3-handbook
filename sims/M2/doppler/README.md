# doppler

The Doppler effect, found by counting crests. A source sends one crest in each period 1/f. Each crest is a circle that grows at the speed of sound v round the point where the source was when it sent the crest, in the frame of the air. The program finds the time when each crest meets the observer by bisection, and the frequency that the observer measures is one over the time between two crests. Nothing in the program uses the Doppler formula, so the program can test it:

f' = f (v + v_obs)/(v - v_src),

with each speed relative to the air and positive toward the other body. For a source that passes at a distance, the program compares the crests with f v/(v - u cos(theta)), where theta is the angle between the velocity and the line to the listener when the sound leaves the source. For a source faster than sound, it finds the region that the crests have reached and measures the half angle of the cone, sin(alpha) = v/u. It also does the analysis of the lab of the chapter, a phone that turns on a cord while a second phone listens, and it makes the trace that the listening phone records. It is the simulation `doppler` of M2, Chapter 11.

The default car is the worked example of the chapter: a horn of 400 Hz on a car at 30 m/s, with v = 343 m/s. The lab uses the numbers of the chapter: v = 340 m/s, a tone of 4000.6 Hz, a cord of ell = 1.50 m and the listening phone at D = 4.0 m from the axis.

## Run

```sh
cd sims
go run ./M2/doppler -out M2/doppler/out
```

Flags: `-v` (the speed of sound for the car, m/s, 343), `-horn` (the frequency of the horn, Hz, 400), `-car` (the speed of the car, m/s, 30), `-wind` (the speed of the wind, m/s, 15) and `-out` (the output folder).

## Output

- `ratio.csv`: f'/f for a source and for an observer on a line, by crests and by the formula, for u/v from -0.9 to 0.9 (v = 1, f = 1).
- `car.csv`: the frequency that a listener at the closest distance d = 3, 10 and 30 m hears from the car, by crests and by the formula with the angle, over 4 s on each side of the pass (each fourth crest). The time t is the time of hearing; the car is nearest at t = 0.
- `crests.csv`: the centres and the radii of eight crests at one instant, for a source at Mach 0.5 and at Mach 2 (v = 1, T = 1, the source at x = 0).
- `lab.csv`: the analysis of the three runs of simulated readings of the lab: the period, the droop of the cord, the radius, u_circ, the means of f'_max and f'_min, f, u_D, and their uncertainties.
- `trace.csv`: run 2 of the model of the lab as the listening phone hears it, with the delay of the sound, over about three turns.
- `summary.json`: all the numbers below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the command above:

- The car of the worked example gives 438.3387 Hz as it comes and 367.8284 Hz as it goes: a drop of 70.5102 Hz, and a ratio of 1.1917. A driver at 30 m/s toward a parked car hears 434.9854 Hz. On a line the crests agree with the formula to 6e-14.
- A source at half the speed of sound doubles the frequency (2.000000), and an observer at half the speed of sound raises it by half (1.500000).
- A wind of 15 m/s from the source to the listener, both at rest on the ground, gives 400.000000 Hz: no shift.
- For a car that passes at a distance, the crests agree with the formula with the angle to 2e-6. The pitch falls from its value at 45 degrees to its value at 135 degrees in 0.2000 s at d = 3 m, 0.6667 s at 10 m and 2.0000 s at 30 m, as 2d/u.
- At Mach 0.5 the crests are 0.5 v T apart in front of the source and 1.5 v T behind it. The half angle of the cone is 30.0000 degrees at Mach 2 and 56.4427 degrees at Mach 1.2.
- The analysis of the lab (the numbers in brackets are the uncertainties):

  | Run | T (s) | droop (deg) | r (m) | u_circ (m/s) | f'_max (Hz) | f'_min (Hz) | f (Hz) | u_D (m/s) |
  | --- | --- | --- | --- | --- | --- | --- | --- | --- |
  | 1 | 1.78 | 31.7 | 1.28 | 4.51 (0.23) | 4053.0 (0.7) | 3949.0 (0.8) | 4000.3 | 4.42 (0.05) |
  | 2 | 1.46 | 20.7 | 1.40 | 6.04 (0.25) | 4074.8 (0.8) | 3929.4 (0.4) | 4000.8 | 6.18 (0.04) |
  | 3 | 1.19 | 13.6 | 1.46 | 7.70 (0.31) | 4093.0 (0.3) | 3911.8 (0.7) | 4000.3 | 7.70 (0.04) |

  u_D and u_circ agree within the uncertainty of u_circ in each run.
- In the trace of run 2 (T = 1.45 s, u = 6.0928 m/s), the largest and the smallest frequencies are 4073.5994 Hz and 3930.1708 Hz, the values f v/(v - u) and f v/(v + u) to 1e-5 Hz. The fall from the largest to the smallest takes 0.559 s, and the rise back takes 0.891 s. The fall is shorter because after f'_max the phone passes the near side of the circle, where the line of sight to phone B turns fast.
- With one phone, the phone moves on the circle and the speaker is at rest. Then eq:wsp-lab-speed gives u_D = 6.0928 m/s, the speed of the phone, but 2 f'_max f'_min/(f'_max + f'_min) gives 3999.3153 Hz. The mean of f'_max and f'_min gives the tone, 4000.6000 Hz.

## Tests

- On a line, the crests agree with the formula to 1e-12 for seven pairs of speeds of the source and the observer, at two distances. A source at v/2 gives 2 f and an observer at v/2 gives 1.5 f.
- The car of the worked example gives 438.3, 367.8 and 435.0 Hz, a drop of 70.5 Hz and a ratio of 1.192. A source of 500 Hz at v/10 gives 555.6 Hz, and an observer at v/10 gives 550.0 Hz.
- A wind of 5, 15 and 100 m/s gives no shift to 1e-8 Hz.
- For a car that passes at 3 m and 30 m, the crests agree with the formula with the angle to 1e-5, and the fall from 45 to 135 degrees takes 2d/u to 1e-3.
- The half angle of the cone agrees with asin(v/u) to 1e-6 rad at Mach 1.2, 2 and 5, and it is 30.0 degrees at Mach 2 and 56.4 degrees at Mach 1.2.
- The analysis of the three runs gives each number of the table of the chapter at its printed rounding, with the uncertainties, and the tone within 0.3 Hz of 4000.6 Hz. eq:wsp-lab-speed gives back the speed and the tone from exact frequencies.
- The command writes the files. In the trace the largest and smallest frequencies agree with the exact values, the fall is 0.56 s and the rise 0.89 s. With one phone, u_D is the speed of the phone and the mean of the two frequencies is the tone. The command refuses a speed of sound of 0, a car faster than sound, a negative horn and a wind as fast as sound.
