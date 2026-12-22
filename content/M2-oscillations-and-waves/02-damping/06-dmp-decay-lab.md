---
title: "Lab: a pendulum in air and in water"
---

Hang a bottle of wet sand on a thread and set it swinging. In air it swings for many minutes. With the bottle in a bucket of water it stops within half a minute. This lab records both decays and tests the ideas of @sec:dmp-energy-q and @sec:dmp-friction-laws on them. A phone films each run, and the free program [Tracker]{.idx} reads the turning points from the video. From the amplitude of each swing you find $Q$ in air, you test whether the loss is linear, and you find the [drag coefficient]{.idx} of the bottle in water. The period changes too, and that change shows the water that moves with the bottle. @fig:dmp-lab-setup shows the set-up.

::: figure fig:dmp-lab-setup {fig=m2-02-lab-setup width=1}
The set-up, to scale, as the phone sees it. (a) In air: the bottle hangs on a thread with its centre $L = \qty{1.00}{m}$ below the pivot, and a tape flag on the thread $\ell_\mathrm{f} = \qty{0.60}{m}$ below the pivot. A ruler at the height of the flag gives the scale. The bottle is drawn at its release, \qty{15}{cm} to the side. (b) In water: a large bucket on a table holds the bottle under the surface, with the same pivot and thread.
:::

## Why a flag

In water the bottle is hard to see, and the surface bends the light that comes from it. The thread above the water is easy to film, so Tracker follows a flag of coloured tape on the thread. The thread is straight, so the flag moves by the fraction $\ell_\mathrm{f}/L$ of the motion of the centre of the bottle. Every amplitude at the flag is multiplied by $L/\ell_\mathrm{f} = 1.67$ to give the amplitude $A$ of the bottle. For $Q$ in air even this factor does not matter. A factor that multiplies every amplitude adds a constant to $\ln A$ and does not change the slope.

::: lab lab:dmp-pendulum-decay (A pendulum in air and in water) {kind=home kit=phone}
*Goal.* Record the amplitude of 100 swings of a pendulum in air and of a dozen half swings with its bob in water. Find $Q$ in air from a fit of $\ln A$ against $t$. Decide from the shape of each decay whether the loss is linear or quadratic, and find the drag coefficient of the bob in water. Compare the periods in air and in water.

*Kit.* A phone that films at 30 frames per second or more, and a stand or a pile of books to hold it. The free program Tracker on a computer. A plastic bottle of \qty{0.5}{L} filled with wet sand and closed. A strong thread or a fishing line of about \qty{1.2}{m}. A hook in the top of a door frame, or a broom handle tied across two high supports, about \qty{2}{m} above the floor. Coloured tape, a ruler and a tape measure. A bucket or a storage box at least \qty{40}{cm} across and \qty{40}{cm} high inside, on a firm table. A kitchen scale.

*Steps.*

1. Weigh the full bottle, and measure its diameter $d$ and the height $h$ of its round part.
2. Tie the thread to the neck of the bottle and to the pivot, so that the centre of the bottle hangs $L = \qty{1.00}{m}$ below the pivot. Measure $L$ to the middle of the bottle.
3. Stick a small flag of tape on the thread $\ell_\mathrm{f} = \qty{0.60}{m}$ below the pivot. Tape the ruler to a stand behind the thread, in the plane of the swing, at the height of the flag.
4. Set the phone about \qty{1.5}{m} in front of the thread, with its lens at the height of the flag, square to the plane of the swing.
5. The run in air. Pull the bottle \qty{15}{cm} to one side, hold it still, and let it go without a push. Film for at least \qty{210}{s}.
6. The run in water. Put the bucket on the table under the bottle, and fill it until the bottle hangs at least \qty{3}{cm} under the surface and well clear of the bottom. Wait until the water is still. Pull the bottle \qty{8}{cm} to the side and let it go. Film for \qty{30}{s}.
7. In Tracker, set the scale with the ruler and track the flag. Read the position and the time of each turning point of the flag. Take the position of rest from the last seconds of the run in water, or from a still frame with the bottle at rest.
8. Multiply each amplitude of the flag by $L/\ell_\mathrm{f}$. In air, use the turning points on the side of the release; in water, use the turning points on both sides.

::: safety
Keep the phone, the computer and every cable away from the bucket, and wipe up spilt water at once: a wet floor is slippery. Check that the hook and the thread hold more than twice the weight of the bottle before the first run. Stand out of the path of the swing. The full bucket is heavy; fill it where it stands, and empty it with a jug before you move it.
:::
:::

## The analysis in air

*Simulated readings.* The numbers in this section and the next are simulated readings, not a measurement. They were computed from a model of the pendulum, with random errors, by the program of the data set `dmp-pendulum-decay`. A real run should take their place, and the doubts of the chapter ask for one. Make your own run and use your own numbers.

The model took a bottle of $m = \qty{0.950}{kg}$, \qty{6.5}{cm} across and \qty{20}{cm} tall, on a thread with $L = \qty{1.000}{m}$. In air it had a small linear loss, $b = \qty{0.0019}{kg/s}$, for the thread that bends at the pivot, and the quadratic drag @eq:dmp-quadratic-drag of air with $C_\mathrm{D} = 1.2$. Each reading of the flag had a random error of \qty{0.5}{mm}, so each amplitude of the bottle has an error of \qty{0.8}{mm}. Every tenth swing of the simulated run in air is in the table.

| swing $n$ | $t$ (s) | $A$ (mm) | $\ln(A/\unit{mm})$ |
| --- | --- | --- | --- |
| 0 | 0.00 | 150.7 | 5.015 |
| 10 | 20.06 | 141.3 | 4.951 |
| 20 | 40.12 | 133.3 | 4.893 |
| 30 | 60.18 | 126.2 | 4.838 |
| 40 | 80.24 | 119.5 | 4.783 |
| 50 | 100.30 | 114.2 | 4.738 |
| 60 | 120.36 | 109.0 | 4.691 |
| 70 | 140.42 | 105.8 | 4.662 |
| 80 | 160.49 | 98.3 | 4.588 |
| 90 | 180.55 | 94.5 | 4.549 |
| 100 | 200.61 | 91.5 | 4.516 |

One hundred swings take \qty{200.61}{s}, so $T = \qty{2.006}{s}$, the period $2\pi\sqrt{L/g}$ of Chapter 1. In 100 swings the amplitude falls only from 151 to \qty{92}{mm}. @fig:dmp-lab-traces shows the readings of both runs.

::: figure fig:dmp-lab-traces {fig=m2-02-lab-traces width=1}
Simulated readings of the lab, not a measurement. (a) The amplitude of the bottle in air at each of 101 maxima on the side of the release. (b) The amplitude of the bottle in water at each of 13 turning points, on both sides. Note the different scales of time.
:::

All 101 points of the run in air, fitted by a straight line of $\ln A$ against $t$ in @fig:dmp-lab-air (a), give the slope $\qty{-2.544e-3}{1/s}$, with a standard error of $\qty{0.012e-3}{1/s}$. Each point has the weight of its own error, $0.8/A$ in $\ln A$. By @eq:dmp-underdamped the slope is $-\gamma/2$, so $\gamma = \qty{5.09e-3}{1/s}$. With $\omega_0 = 2\pi/T = \qty{3.132}{rad/s}$, @eq:dmp-q gives
$$ Q = \frac{\omega_0}{\gamma} = \frac{\qty{3.132}{rad/s}}{\qty{5.09e-3}{1/s}} \approx 620 . $$
The energy falls to $1/e$ in $\tau = 1/\gamma = \qty{196}{s}$, about 100 swings. The pendulum loses 1 percent of its energy in each swing.

::: figure fig:dmp-lab-air {fig=m2-02-lab-air width=1}
Simulated readings of the run in air, not a measurement. (a) $\ln(A/\unit{mm})$ against time, with the straight line that fits best; its slope gives $Q \approx 620$. (b) The residuals, $\ln A$ minus the line, in thousandths. The small dots are the single swings, and the large dots the means of ten swings. The residuals bow: positive at both ends and negative in the middle.
:::

The fit looks good in @fig:dmp-lab-air (a), but the [residuals]{.idx key="residual"} in (b) are not random. They are positive at the start, negative in the middle and positive again at the end. The sum of the squares of the residuals, each divided by the square of its error, is 180, where a good model would give about 99, the number of points less two. The bow says that the fraction lost in each swing is larger at the start than at the end. A linear loss would keep it the same, so the loss in air is not purely linear.

To see the size of the effect, fit the two halves of the run separately. Swings 0 to 50, with a mean amplitude of \qty{131}{mm}, give the logarithmic decrement $\Lambda = 0.00548$, with a standard error of 0.00006, and so $Q = \pi/\Lambda = 573$. Swings 50 to 100, with a mean amplitude of \qty{102}{mm}, give $\Lambda = 0.00474 \pm 0.00008$ and $Q = 663$. The two values of $\Lambda$ differ by 7 times the standard error of their difference. The $Q$ of the pendulum in air grows as its swing shrinks, as @sec:dmp-friction-laws found for quadratic drag.

The sum of @sec:dmp-friction-laws splits the loss into its two parts. Leave out dry friction; then the decrement of each half is $\Lambda = (\gamma/2 + \kappa\bar{A})\,T$, with $\bar{A}$ the mean amplitude of that half. The two halves give two equations for the two unknowns: $\gamma/2 = \qty{0.0011}{1/s}$ and $\kappa = \qty{0.013}{1/(m s)}$, each with a standard error of about 15 percent. By @eq:dmp-kappa, $B = 3\pi m\kappa/4\omega_0 = \qty{0.0090}{kg/m}$. Seen along its motion, the bottle has the area $S = dh = \qty{0.013}{m^2}$, so @eq:dmp-quadratic-drag gives $C_\mathrm{D} = B/(\tfrac12\rho S) = 1.2$ with the density of air $\rho = \qty{1.2}{kg/m^3}$. The linear part gives $b = m\gamma = \qty{0.0020}{kg/s}$. The model put in $C_\mathrm{D} = 1.2$ and $b = \qty{0.0019}{kg/s}$, so the method finds both to within its errors. At \qty{13}{cm} the quadratic part takes about 60 percent of the loss.

## The analysis in water

In the model, the bottle in water feels the [buoyancy]{.idx} $\rho Vg$, with $V = \qty{0.50}{L}$, and the drag @eq:dmp-quadratic-drag of water with the same $C_\mathrm{D} = 1.2$ and $\rho = \qty{1000}{kg/m^3}$, and a linear loss $b = \qty{0.030}{kg/s}$. The water that the bottle pushes aside must move too, so it adds to the moving mass. The model takes this **added mass** as $m_\mathrm{a} = \rho V = \qty{0.50}{kg}$. It leaves out the walls of the bucket, and the thread below the surface. The table gives the simulated readings, all of them.

| half swing $n$ | $t$ (s) | $A$ (mm) | $1/A$ (1/m) |
| --- | --- | --- | --- |
| 0 | 0.00 | 80.7 | 12.4 |
| 1 | 1.84 | 49.8 | 20.1 |
| 2 | 3.66 | 35.0 | 28.6 |
| 3 | 5.47 | 26.0 | 38.5 |
| 4 | 7.27 | 23.5 | 42.6 |
| 5 | 9.08 | 21.0 | 47.6 |
| 6 | 10.88 | 16.3 | 61.3 |
| 7 | 12.69 | 14.3 | 69.9 |
| 8 | 14.49 | 13.0 | 76.9 |
| 9 | 16.29 | 11.7 | 85.5 |
| 10 | 18.09 | 11.5 | 87.0 |
| 11 | 19.89 | 10.8 | 92.6 |
| 12 | 21.70 | 9.7 | 103.1 |

The first half swing takes away 38 percent of the amplitude, and the next ones less and less. @fig:dmp-lab-water (a) shows that $\ln A$ is far from a straight line: the best line misses the points by many times their errors. In (b), $1/A$ against $t$ lies on a line, as @eq:dmp-quadratic-envelope predicts for quadratic drag. With each point weighted by its error, the slope is $\kappa = \qty{4.29}{1/(m s)}$, with a standard error of $\qty{0.08}{1/(m s)}$. The residuals scatter on both sides of the line with no pattern, and their weighted sum of squares is 12 for 11 [degrees of freedom]{.idx key="degrees of freedom!of a fit"}.

::: figure fig:dmp-lab-water {fig=m2-02-lab-water width=1}
Simulated readings of the run in water, not a measurement. (a) $\ln(A/\unit{mm})$ against time bends, and the best straight line misses most points. (b) $1/A$ against time lies on a straight line, the sign of quadratic drag. Its slope is $\kappa = \qty{4.29}{1/(m s)}$.
:::

Twelve half swings take \qty{21.70}{s}, so the period in water is $T_\mathrm{w} = \qty{3.617}{s}$ and $\omega_\mathrm{w} = \qty{1.737}{rad/s}$. In @eq:dmp-kappa the mass $m$ is the moving mass, $m + m_\mathrm{a} = \qty{1.45}{kg}$ in water. Then
$$ B = \frac{3\pi(m + m_\mathrm{a})\kappa}{4\omega_\mathrm{w}} = \qty{8.4}{kg/m} , \qquad C_\mathrm{D} = \frac{B}{\tfrac12\rho S} = 1.3 . $$
The model put in 1.2. The fit is 8 percent high, for two reasons. First, the model has a linear part as well, and @eq:dmp-quadratic-envelope leaves it out. With it, the slope of $1/A$ is $\kappa + \gamma/2A$, and the linear part adds about $\qty{0.3}{1/(m s)}$ at $A = \qty{3}{cm}$. Second, the first half swings lose far more than the small part of the energy that @der:dmp-quadratic-envelope assumes. Leaving out the first two points changes $C_\mathrm{D}$ only to 1.26, so the linear part is the larger cause.

In water the loss in a cycle is not a fixed fraction, so no single $Q$ describes the decay. The decay rate of the amplitude is $\kappa A$, so the energy decays at the rate $2\kappa A$, and the $Q$ of a cycle at the amplitude $A$ is $\omega_\mathrm{w}/2\kappa A$. It is 2.5 at the release, 4 at \qty{5}{cm} and 20 at \qty{1}{cm}. In air the same bottle has $Q \approx 620$.

## The period in water

The period in water is 1.80 times the period in air. Two effects of the water change it. The buoyancy takes $\rho Vg$ from the weight, so the restoring force is smaller. The added mass makes the moving mass larger. A pendulum in a fluid needs both corrections [@nelson1986]. The restoring force is $(m - \rho V)g\,x/L$, and the moving mass is $m + m_\mathrm{a}$. So
$$ \frac{T_\mathrm{w}}{T} = \sqrt{\frac{m + m_\mathrm{a}}{m - \rho V}} . $$ {#eq:dmp-lab-period}
With the buoyancy and no added mass, $m_\mathrm{a} = 0$, the ratio would be $\sqrt{0.950/0.450} = 1.45$, and the period would be \qty{2.91}{s}. The readings give 1.80. Solving @eq:dmp-lab-period for the added mass gives $m_\mathrm{a} = (T_\mathrm{w}/T)^2(m - \rho V) - m = \qty{0.51}{kg}$. The damping in water makes the period about half a percent longer (@eq:dmp-shift), and that is why the result is a little above $\rho V$.

This number comes out of the simulation because it was put in, so it tests only the method. A real bottle has its own added mass. Theory gives $\tfrac12\rho V$ for a sphere and $\rho V$ for a long cylinder that moves across its axis. A bottle three times as tall as it is wide should fall between the two, close to the cylinder. The walls of a narrow bucket make the added mass larger. Your own run measures it.

## Compare with the spring and the band

The phone on the spring of @lab:sho-phone-spring dies away too. Pull it down by \qty{1}{cm}, let it go, and record the acceleration with phyphox until the swing has almost gone. The acceleration has the same amplitude ratio from swing to swing as the position. Count the swings in which the amplitude falls to $e^{-\pi} = 4.3$ percent of the start; by @sec:dmp-energy-q that number is $Q$. Repeat with the rubber band of @lab:sho-band. Rubber turns part of the work of each stretch into heat, so the band should have the lower $Q$. Plot $\ln A$ for both, check whether each gives a straight line, and put your values of $Q$ beside the pendulum in air and in water.

## The uncertainty

For $Q$ in air, the times are good to \qty{0.01}{s} in \qty{200}{s}, and the scale of the video does not enter, as we saw. The [statistical error]{.idx key="error!statistical"} of the full fit is 0.5 percent. The [model error]{.idx key="error!of a model"} is larger: $Q$ changes by 15 percent from the first half of the run to the second. So the result should be given with its range of amplitudes, $Q \approx 620$ for amplitudes from 15 to \qty{9}{cm}. A narrow range of amplitudes cannot tell the laws of friction apart. With 100 swings in air the amplitude falls only by a factor of 1.6, and a single straight line seems to fit. The residuals and the two halves reveal the quadratic part. For $C_\mathrm{D}$ in water, the size of $A$ does enter, because $\kappa$ has the unit \unit{1/(m s)}. An error of \qty{1}{cm} in $\ell_\mathrm{f}$ changes every $A$, and so $C_\mathrm{D}$, by 1.7 percent. The area $S$ and the volume $V$ of a real bottle, which is not a perfect cylinder, are known only to a few percent.
