# integrate-accel

A record of an accelerometer is a list of samples a_k at the times k dt. The program integrates such a record twice by the trapezoid rule, v_{k+1} = v_k + (a_k + a_{k+1}) dt / 2 and the same step from v to x, and shows what an offset, noise and the sample rate do to the velocity and the position. It is the simulation `integrate-accel` of M1, Chapter 1, section `06-sensor-data` (docs/plan/volumes/M1.md).

The trapezoid rule is exact when the record is a straight line in t, so a constant offset delta_a gives the velocity error delta_a t and the position error delta_a t^2 / 2 with no error of the rule. Random noise of the standard deviation sigma, independent from sample to sample, makes the velocity a random walk: its root-mean-square error is sigma sqrt(dt t), and that of the position is sigma sqrt(dt t^3 / 3).

## Run

```sh
cd sims
go run ./M1/integrate-accel -out M1/integrate-accel/out          # the lift at 100 Hz, offset 0.02 m/s^2, noise 0.05 m/s^2
go run ./M1/integrate-accel -rate 400 -offset 0.05 -noise 0.1 -out /tmp/accel
```

Flags: `-rate` (the sample rate of the lift record, 100 Hz), `-offset` (the offset of the lift record, 0.02 m/s^2), `-noise` (the standard deviation of the noise of each sample, 0.05 m/s^2), `-trials` (the records for the noise statistics, 2000), `-seed` (1), `-g` (9.81 m/s^2) and `-out` (the output folder).

## Output

- `drift.csv`: the position error of a phone at rest whose sensor reads only the offset, 0.01, 0.05 and 0.10 m/s^2, at 400 Hz for 10 s (fig:offset-drift).
- `step.csv`: the record a = 2 cos(2 pi t) of exr:trapezoid-program for 10 s at 10 to 1000 Hz: the largest errors of the position and the velocity, and the error of the position at 10 s.
- `lift.csv`: the ride of fig:lift-height-two-ways (at rest for 2 s, up at 1.0 m/s^2 to 2.0 m/s, down at 1.0 m/s^2 from 17 s to 19 s, 30 m in all), 20 points each second: the true acceleration, the record with the offset, the record with the offset and the noise, the true height, the height from the record with the offset, from the noisy record, from the noisy record less the mean of its first 2 s, and from the noisy record with the correction of the lab (v_end / T taken off).
- `noise.csv`: white noise of the given sigma at 400 Hz, integrated twice: the root-mean-square position and velocity over the trials against time, with the formulas.
- `summary.json`: the parameters and the values below.

The first line of each CSV file is a comment with the command that wrote it. `out/` has the output of the first command above.

## Values

- The offsets 0.01, 0.05 and 0.10 m/s^2 give 0.5, 2.5 and 5.0 m after 10 s, to 3e-13 m.
- ex:drift-ten-seconds: a table tilted by 0.3 degrees gives the offset 0.051 m/s^2, a velocity error of 0.51 m/s and a position error of 2.6 m after 10 s, and 92 m after a minute. An error below 1 cm after 10 s needs an offset below 2e-4 m/s^2, a tilt of about 0.001 degrees.
- The trapezoid example of the text gives 0.875 m/s; chk:sensor-data gives 0.60 m/s and 9.0 m (question 3) and 1.0 m/s (question 4).
- exr:trapezoid-program: at 50 Hz the position at 10 s is right to 3e-15 m, because the errors cancel over whole periods; inside the record the largest error is 2.7e-4 m. The offset of 0.01 m/s^2 adds 0.10 m/s and 0.50 m. The largest error falls as dt^2: the order from 100 Hz to 1000 Hz is 2.000.
- exr:lift-record: the top speed is 2.0 m/s and the climb 25 m.
- The lift at 100 Hz: the clean record gives 30 m at the end. The jumps of the acceleration fall on samples, so the rule moves each jump by half a sample, and the height inside the ride is off by up to 1 cm. The offset of 0.02 m/s^2 gives 36.25 m, 6.25 m too high. With noise of 0.05 m/s^2 (seed 1): the mean of the first 2 s gives the offset 0.0245 m/s^2 and the height 28.57 m, because 200 samples set the offset only to about sigma / sqrt(200) = 0.0035 m/s^2; the correction of the lab gives the offset 0.01999 m/s^2 and the height 29.98 m.
- Noise of 0.05 m/s^2 at 400 Hz gives a position error of 0.045 m after 10 s (the formula gives 0.046 m), against 2.5 m for an offset of the same size.

## Tests

- A constant acceleration gives the exact velocity and position; a = 6t gives the exact v = 3t^2, and x larger than t^3 by t dt^2 / 2, the error of the rule for a quadratic v. The sums of the text: 0.875 m/s and 1.0 m/s.
- An offset gives offset t^2 / 2 exactly. The lift climbs 30 m at 50, 100 and 400 Hz, with v and y within dt and 2 dt of the true ride; the offset adds 6.25 m; the mean of the rest and the correction of the lab both give the clean height back, to 1e-9 m.
- The error of the shake falls by 4 when the step is halved, to 1 percent; exr:trapezoid-program to 1e-6 m and 0.50 m.
- Noise: over 2000 records the root-mean-square position and velocity after 10 s agree with the formulas to 5 percent.
- The run writes all the files, the values above, the end correction is better than none, and bad flags give an error.
