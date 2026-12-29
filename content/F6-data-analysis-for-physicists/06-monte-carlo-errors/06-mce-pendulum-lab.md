---
title: "Lab: a period from a phone"
---

A phone holds a gyroscope that reads its rate of turn a hundred times a second or more. Hang the phone as a pendulum, and the gyroscope records every swing. Three minutes give over a hundred periods, each timed to a few milliseconds. What is the error of their mean? The bootstrap and the blocks of this chapter both answer, and both answers are wrong, for a reason that the autocorrelation exposes.

::: lab lab:mce-pendulum (A period from a phone) {kind=home kit=phone}
*Goal.* Record about a hundred swings of a phone hung as a pendulum. Find the mean period and its error in three ways: by the bootstrap, by blocks, and from the first and the last crossing. Find $g$ from the period and the length.

*Kit.* A phone with the free app phyphox and its experiment "Gyroscope (Rotation Rate)" in the group "Raw Sensors" [@phyphox-gyroscope; @staacks2018]. A strong zip bag that holds the phone. Two pieces of thin cord, each about 1 m long. A broom handle laid across the backs of two chairs. A tape measure. A cushion or a bed under the swing. A computer with Go, or a spreadsheet.

*Steps.*

1. Reinforce the two upper corners of the bag with tape, on both sides. Put the phone in the bag, upright, and close it. Tie a cord through each taped corner, above the phone, or tie each cord round the bag below its seal.
2. Tie the free ends to the broom handle, about 30 cm apart. Seen from the side, the two cords make one line, so the phone swings to and fro below the handle and does not twist. Turn the bag so that the screen faces along the swing. The phone then turns about its $x$ axis, the axis across its screen.
3. Measure the length $L$ from the top of the handle to the middle of the phone, along the vertical. Aim for about 0.80 m, and read it to 2 mm.
4. Start the experiment. A thin bag lets you touch the start button through the plastic. Or, before step 1, set a timed run in phyphox, which starts after a delay long enough for steps 1 to 3. Pull the bag about 12 cm to one side, toward the screen, and let go without a push. That is an angle of about 0.15 rad.
5. Record for 200 s, about 110 swings. Stop the experiment and export the data as a CSV file. Cut off the readings before you let go and the first swing after it, which your hand disturbs.
6. Subtract the mean of the $x$ readings. Find each time at which the readings cross zero upward. Interpolate it on the straight line between the two readings on either side, using their time stamps. The step between readings, 10 ms or less, is far longer than the error of a crossing, about 1 ms. Skip a crossing less than half a period after the one before. The differences of successive crossings are the periods.
7. Find the mean and the standard deviation $s$ of the $N$ periods, and the correlation $\hat\rho(1)$ of neighbouring periods. Find the error of the mean by the bootstrap and from blocks of $b = 1$ to 32 periods.
8. Find the amplitude $A$ of each swing, its largest reading times the period over $2\pi$.

::: safety
Tape the corners of the bag, since a cord through bare plastic can tear it and drop the phone. Tie the knots firmly and test them with a bag of the same weight first. Keep the swing small and low over a cushion or a bed, and keep faces away from its path.
:::
:::

## Why the periods pull against each other

Each period is the difference of two crossing times, $T_i = t_i - t_{i-1}$. The noise of the gyroscope moves each crossing by a small random time. These times have about the same size $\sigma_t$ at each crossing, and they are independent from one to the next. A crossing that comes late makes one period long and the next one short. So each period has the variance $2\sigma_t^2$, and neighbours have the covariance $-\sigma_t^2$ (@exr:mce-lab-ends). Their correlation is $\rho(1) = -1/2$, and it is zero at larger lags. The integrated time of @eq:mce-tauint is then $\tfrac12 - \tfrac12 = 0$.

The sum of the periods shows what that means. Its terms cancel in pairs, and $\sum_i T_i = t_N - t_0$. So the mean period is $(t_N - t_0)/N$, and only the first and the last crossing carry noise. Its error is $\sqrt2\,\sigma_t/N = s/N$, since $s = \sqrt2\,\sigma_t$. It falls as $1/N$, not as $1/\sqrt N$.

*Simulated readings.* The numbers and the figures of this lab come from simulated readings, not a measurement. The simulation `bootstrap` swings a point at $L = 0.800$ m with $g = 9.81$ m/s$^2$. The amplitude starts at 0.15 rad and dies away with the time 400 s. A swing of amplitude $A$ lasts $1 + A^2/16$ times the period of small swings [@nelson1986]. The gyroscope gives 100 readings a second, with the noise 0.002 rad/s and the offset 0.003 rad/s. At a crossing the readings change with the slope $A\omega_0^2$, where $\omega_0 = 2\pi/T$. The noise over this slope gives $\sigma_t = 1.1$ ms at the start and 1.8 ms at the end, and a little less after the interpolation. So $\sigma_t$ grows as the swing dies, and this lab treats it as constant. Your own recording should take their place.

::: figure fig:mce-lab-trace {fig=f6-06-lab-trace width=1}
(a) The set-up, seen from the side: the phone in its bag hangs on two cords from a broom handle and swings about the handle. Its $x$ axis points along the handle. (b) The first 6 s of the readings of the gyroscope about the $x$ axis, simulated readings, not a measurement. The open circles mark the upward crossings of the mean at 1.062 s, 2.857 s and 4.654 s. The noise of 0.002 rad/s is too small to see at this scale.
:::

## The error of the mean period

The function `Crossings` does step 6, and `Diffs` turns the crossings into periods:

```go file=examples/F6/mcerr/jackknife.go region=crossings
// Crossings returns the times at which the readings w, taken at the times ts, cross their mean upward. It first
// subtracts the mean of w, which removes a constant offset of the sensor. Each crossing time is interpolated on the
// straight line between the two readings on either side. A crossing less than gap after the one before is noise,
// and is skipped.
func Crossings(ts, w []float64, gap float64) []float64 {
    m := Mean(w)
    var c []float64
    for i := 1; i < len(w); i++ {
        a, b := w[i-1]-m, w[i]-m
        if a < 0 && b >= 0 {
            t := ts[i-1] + (ts[i]-ts[i-1])*(-a)/(b-a)
            if len(c) == 0 || t-c[len(c)-1] > gap {
                c = append(c, t)
            }
        }
    }
    return c
}
```

The 111 crossings give $N = 110$ periods, with the mean 1.795879 s and $s = 1.85$ ms. Neighbouring periods have $\hat\rho(1) = -0.48$, close to $-1/2$. @fig:mce-lab-trace shows the first swings and @fig:mce-lab-periods the periods. The table compares the errors of the mean.

| Method | Error of the mean period (ms) |
| --- | --- |
| $s/\sqrt N$, the naive error | 0.176 |
| the bootstrap of the 110 periods, $B = 10\,000$ | 0.177 |
| blocks of 3 periods | 0.112 |
| blocks of 27 periods | 0.256 |
| the first and the last crossing, $s/N$ | 0.0168 |
| the spread of the means of 400 simulated runs | 0.0167 |

The bootstrap gives the naive error, as it must for readings that it treats as independent. The error from blocks first falls, the opposite of the climb of a chain. Blocks of a few periods share their ends, and that removes most of the noise of the crossings inside them. Beyond 8 periods the error climbs again, because the period itself drifts. As the swing dies, its period shrinks: the first 20 periods have the mean 1.79660 s and the last 20 have 1.79541 s. Long blocks see that drift of 1.2 ms as scatter. No block length gives the error. The first and the last crossing give it, 0.0168 ms, about a tenth of the naive error. The simulation can repeat the run 400 times, and the spread of the 400 means is 0.0167 ms.

::: figure fig:mce-lab-periods {fig=f6-06-lab-periods width=1}
(a) The 110 periods against the number of the swing, simulated readings, not a measurement. The line is the period of the model, which shrinks by 1.6 ms as the amplitude falls from 0.150 rad to 0.093 rad. (b) The error of the mean period from blocks of $b$ periods. The dashed line is the naive error 0.176 ms, which the bootstrap gives too. The dotted line is the error from the first and the last crossing, 0.0168 ms.
:::

## From the period to $g$

The simple formula $4\pi^2 L/T^2$ with the mean period gives 9.7925 m/s$^2$, 0.18 percent below the 9.81 of the simulation. The amplitude explains it. The amplitudes fall from 0.150 rad to 0.093 rad, and the mean of $A^2$ over the 110 swings is 0.01442. So the mean period is longer than the period of small swings by the factor $1 + 0.01442/16 = 1.00090$. The period of small swings is then 1.79426 s, against 1.79428 s in the simulation. That gives $g = 9.8102$ m/s$^2$.

The length decides the error of $g$. An error of 2 mm in 0.800 m is 0.25 percent of $L$, and so of $g$: 0.025 m/s$^2$. The error of the period adds 0.0019 percent to that. The result is $g = 9.810 \pm 0.025$ m/s$^2$, and the gyroscope's part in the error is too small to see. A real phone adds one more correction. It is not a point, and a body of height $h$ that hangs rigidly at $L$ swings as if $L^2$ were $L^2 + h^2/12$ [@nelson1986]. For a phone of 16 cm at 0.80 m, that raises $g$ by 0.33 percent, more than the error of $L$. A phone that rocks on its cords is harder to model, and it sets the accuracy of $g$ at a few tenths of a percent.

*Your record.* Report the mean period with the error from the two ends, and say why the bootstrap is not the error here. Plot the error from blocks against $b$, and the periods against the swing. If a period stands out by about half a period, the program found a false crossing or missed one. Raise the gap, or start with a larger swing. If $\hat\rho(1)$ is far from $-1/2$, look for a drift of the periods or a twist of the phone. Find $g$, and list the corrections in the order of their size.
