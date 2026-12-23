---
title: Labs
---

In the first lab you run the race of the opening on a board at home, and you test @eq:rolling-acceleration with a phone. The second lab is about a body that you cannot touch, the Crab pulsar, a spinning neutron star. From the record of more than forty years of radio timing you find how fast it loses its rotational kinetic energy.

::: lab lab:rolling-race (A rolling race) {kind=home kit=phone}
*Goal.* Measure the times of four round bodies down one board, and compare them with the prediction $t = \sqrt{2L(1 + I_\mathrm{cm}/MR^2)/(g\sin\theta)}$ to 3 percent.

*Kit.* A straight smooth board about $\qty{1}{m}$ long, such as a shelf. Books to raise one end. A full can of soup, an empty drinks can with its top on, a solid ball and a ring. The ball can be a snooker ball, a solid rubber ball or a large marble. The ring can be a roll of tape whose wall is thin. A tape measure. A phone that films at 240 frames per second. A shoe box with a towel in it, to catch the bodies.

*Set-up.* @fig:race-lab-setup shows the set-up.

1. Put the board on a table or on the floor, and raise one end on books. Measure the length $L$ along the board from the start line to the finish line, and the height $h$ of the start line above the finish line. Then $\sin\theta = h/L$. Aim for $h/L$ of about 0.17, which is $\qty{10}{°}$.
2. Put a ruler across the board at the start line, to hold a body before the start.
3. Put the catch box at the end of the board, with the towel in it.
4. Put the phone on a stand at the side of the board, so that it sees the start line and the finish line in one picture.

::: figure fig:race-lab-setup {fig=m1-08-race-lab-setup width=1}
The set-up of the rolling race. A board of length $L$ rests on books at the height $h$. A ruler holds the body at the start line, and a box with a towel catches it at the end. A phone at the side films the whole board.
:::

*Method.*

1. Start the video. Put one body against the ruler, and lift the ruler fast, straight up, so that it does not push the body.
2. Let the body roll into the catch box. Stop the video.
3. Do five runs with each body. Run the bodies in a random order, so that a slow change of the board does not favour one body.
4. Race two bodies side by side once, for the eye.

*Analysis.*

1. In the video, find the frame where the body first moves, and the frame where its front crosses the finish line. The time is the number of frames between them divided by 240. Each time has an error of about two frames, or $\qty{0.008}{s}$.
2. For each body, compute the mean of the five times and their standard deviation $s$. The uncertainty of the mean is $s/\sqrt5$.
3. Compute the prediction of @eq:rolling-acceleration with $I_\mathrm{cm}/MR^2 = 0.4$ for the ball and 1 for the ring. For the cans, use the values of @sec:rolling: 0.10 for the full can and 0.87 for the empty can.
4. Find the uncertainty of the prediction. An error of $\qty{1}{mm}$ in $h$ changes $\sin\theta$ by 0.6 percent and $t$ by 0.3 percent.
5. From the mean time of each body, compute $I_\mathrm{cm}/MR^2 = g\sin\theta\,t^2/(2L) - 1$.

*A sample record.* The table gives a record with $L = \qty{1.000}{m}$ and $h = \qty{0.174}{m}$, so that $\theta = \qty{10.0}{°}$. The record is computed from a model of such runs, with a small rolling resistance and a random scatter of the times. It is not a measurement. Times are in seconds, and each uncertainty is one standard uncertainty.

| Body | Runs (s) | Mean (s) | Predicted (s) | Difference |
| --- | --- | --- | --- | --- |
| full can | 1.15, 1.19, 1.16, 1.16, 1.16 | $1.164 \pm 0.007$ | $1.134 \pm 0.003$ | \qty{2.6}{%} |
| solid ball | 1.30, 1.31, 1.30, 1.29, 1.28 | $1.296 \pm 0.005$ | $1.281 \pm 0.004$ | \qty{1.2}{%} |
| empty can | 1.48, 1.50, 1.51, 1.53, 1.51 | $1.506 \pm 0.008$ | $1.481 \pm 0.005$ | \qty{1.7}{%} |
| ring | 1.56, 1.56, 1.55, 1.52, 1.57 | $1.552 \pm 0.009$ | $1.531 \pm 0.005$ | \qty{1.4}{%} |

@fig:race-lab-times plots the table. The order is the order of the theory: the full can, the ball, the empty can and the ring. Each mean time is within 3 percent of its prediction. But all four are longer than the prediction, by 1 to 3 percent, which is more than their uncertainties. A random error would make some times longer and some shorter. In the sample record the cause is the rolling resistance of the model. In your own record, a pattern like this points to a systematic error that slows every body, such as the rolling resistance of @sec:rolling, the drag of the air, or a ruler that takes a moment to lift.

::: figure fig:race-lab-times {fig=m1-08-race-lab-times width=1}
The mean times of the simulated sample record (dots, with error bars of one standard uncertainty) and the predictions of @eq:rolling-acceleration (open squares) for the four bodies, against the ratio $I_\mathrm{cm}/MR^2$ of each body. The curve is the prediction for any ratio. The dashed line is the time of a can of frozen soup, which turns as a solid cylinder.
:::

The full can is the most interesting. Its time, $\qty{1.16}{s}$, is close to the prediction for a can whose soup does not turn, $\qty{1.13}{s}$, and far from the time of a can whose soup turns with it as a solid, $\qty{1.33}{s}$. The model of the record lets the soup stay still, so the record only shows what to look for: if your full can gives a time like this, most of the soup does not turn. The full can is also the body with the largest difference, 2.6 percent. The soup near the wall may turn a little: the wall drags a thin layer of soup with it. A thick soup, which drags more, makes the can slower.

*Your record.* Make the table for your own bodies. Is the order the same? Are the differences all of one sign? Try a can of thick soup, a can of clear soup and a can of water. Try a ball of a different mass and the same size.

::: safety
Put the catch box in place before each run, so that a can does not fall off the table onto a foot. A full can is heavy. Keep the board steady on the books, and keep small balls and marbles away from young children.
:::
:::

::: lab lab:crab-pulsar (The spin-down of the Crab pulsar) {kind=data data=crab-pulsar-ephemeris}
*Goal.* Find the rate at which the Crab pulsar loses its rotational kinetic energy, and compare it with the power of the light of the Crab Nebula.

*Background.* In 1054, Chinese astronomers saw a new star in the constellation of Taurus. It was a supernova, and its remains are the Crab Nebula. At the centre of the nebula is a neutron star of about 1.4 times the mass of the Sun, with a radius of about $\qty{10}{km}$. It turns about 30 times each second, and each turn sends a pulse of radio waves to the Earth. A neutron star with this radius and mass has, as a uniform ball, $I = \tfrac25MR^2 = \qty{1.1e38}{kg m^2}$. A real neutron star is denser at the centre, and we take $I = \qty{1e38}{kg m^2}$. The value is uncertain by a factor of about 2.

*Data.* Since 1982, the Jodrell Bank Observatory of the University of Manchester has timed the pulses of the Crab every month and published an ephemeris, a table of the rotation [@lyne1993]. Each entry gives the rotation frequency $f$ at one date, its rate of change $\dot f$, and their uncertainties. The data set `crab-pulsar-ephemeris` (in `data/M1/crab-pulsar-ephemeris/`) holds the 560 entries from 15 February 1982 to 15 October 2026, read from the copy of the table at the HEASARC of NASA. The uncertainty of $f$ is less than $\qty{1e-8}{Hz}$, and the uncertainty of $\dot f$ is less than 0.03 percent of its value. Three entries are:

| Date | $f$ (Hz) | $\dot f$ ($10^{-10}\ \mathrm{Hz/s}$) | $T = 1/f$ (ms) |
| --- | --- | --- | --- |
| 1982-02-15 | 30.0592241 | $-3.8101$ | 33.26766 |
| 2004-01-15 | 29.7984918 | $-3.7336$ | 33.55875 |
| 2026-10-15 | 29.5331323 | $-3.6576$ | 33.86028 |

*Analysis.*

1. Plot the period $T = 1/f$ against the date. Find its mean rate of change from the first and the last entries.
2. The rotational kinetic energy is $K = \tfrac12I\omega^2 = 2\pi^2If^2$. Show that it changes at the rate $\mathrm{d}K/\mathrm{d}t = 4\pi^2If\dot f$.
3. Compute $K$ and the power $-\mathrm{d}K/\mathrm{d}t$ for the last entry.
4. Compare the power with the light of the Crab Nebula, about $\qty{1.3e31}{W}$ [@hester2008], and with the light of the Sun, $\qty{3.8e26}{W}$.
5. How long would the pulsar take to lose all its energy at the rate of today? Compare with its age.

*Results.* The period grows from $\qty{33.2677}{ms}$ to $\qty{33.8603}{ms}$ in 44.7 years, by $\qty{1.33e-5}{s}$, or 13.3 microseconds, each year. The mean rate is $\dot T = \qty{4.21e-13}{}$, a pure number: each second, the period grows by $\qty{4.21e-13}{s}$. @fig:crab-spin-down shows the record. The rate $\dot f$ is not exactly constant: its size falls slowly, by 4 percent in 44 years.

::: figure fig:crab-spin-down {fig=m1-08-crab-spin-down width=1}
The Crab pulsar from 1982 to 2026, from the monthly ephemeris of Jodrell Bank. (a) The period $T = 1/f$ grows from \qty{33.27}{ms} to \qty{33.86}{ms}, almost on a straight line. (b) The size of the rate $\dot f$ falls slowly, with small steps at the glitches of 1989, 2004 and 2017. The error bars are smaller than the dots.
:::

For the last entry, $f = \qty{29.533}{Hz}$ and $\dot f = \qty{-3.6576e-10}{Hz/s}$. The energy of the turn is
$$ K = 2\pi^2If^2 = 2\pi^2 \times \qty{1e38}{kg m^2} \times (\qty{29.533}{Hz})^2 = \qty{1.72e42}{J} , $$
and the power is
$$ -\frac{\mathrm{d}K}{\mathrm{d}t} = -4\pi^2If\dot f = 4\pi^2 \times \qty{1e38}{kg m^2} \times \qty{29.533}{Hz} \times \qty{3.6576e-10}{Hz/s} = \qty{4.3e31}{W} . $$
This is about $10^5$ times the light of the Sun. The light of the whole nebula, from radio waves to gamma rays, is about $\qty{1.3e31}{W}$, 30 percent of the loss of the pulsar. @fig:crab-power compares the three. The rest of the energy goes into the motion of the gas of the nebula and into fast particles. The pulsar is the power plant of the nebula: without it, the nebula would have faded long ago. At the rate of today, the pulsar would lose all its energy in $K/(-\mathrm{d}K/\mathrm{d}t) = f/(2|\dot f|) = 1280$ years. The true age is 972 years. The two numbers are close, which tells us that the pulsar turned faster when it was born, but not many times faster.

::: figure fig:crab-power {fig=m1-08-crab-power width=1}
Three powers on a scale of powers of ten: the light of the Sun, the light of the Crab Nebula and the loss of rotational kinetic energy of the Crab pulsar, for $I = \qty{1e38}{kg m^2}$.
:::

*Doubts.* The largest uncertainty comes from the moment of inertia. It depends on the mass and the radius of the neutron star and on the matter inside it. So the power is only known to a factor of about 2. The power of the nebula is uncertain too, because it depends on the distance to the nebula, about 2000 parsecs. Sometimes the frequency jumps up a little. These jumps are glitches, sudden small changes of the rate of turn of the star. The three largest in the record came in 1989, 2004 and 2017, with jumps between $\qty{3e-6}{Hz}$ and $\qty{1.5e-5}{Hz}$, and there are smaller ones. They change $f$ by less than one part in a million, so they do not change the results above. The ratio of the two numbers of step 5 depends on how the braking torque changes with $f$, which this lab does not measure.
:::
