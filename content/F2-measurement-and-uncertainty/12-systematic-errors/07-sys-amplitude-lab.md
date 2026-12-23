---
title: "Lab: two corrections measured"
---

Two labs of this book ended with a correction taken from a model. The phone pendulum of Chapter 5 used the factor $(1 + \theta_0^2/16)$ for its amplitude (@sec:bdg-pendulum-lab). The falling ball of Chapter 8 read low by the time the sound of the landing took to reach the phone (@sec:cmb-free-fall-lab). This lab measures both effects by changing one condition at a time, the first test of @sec:sys-finding. The pendulum swings at five amplitudes, and the phone listens to the ball from three heights.

::: lab lab:sys-corrections (Two corrections measured) {kind=home kit=phone}
*Goal.* Measure the change of the period with the amplitude and the delay of the sound with the place of the phone. Find $g$ twice, free of both effects, and test the two results against each other.

*Kit.* The phone pendulum of Chapter 5, with a protractor fixed behind the edge it hangs from. The ball, the ruler and the steel tape of Chapter 8. A stool or a stack of books about half as high as the table.

*Steps.*

1. Hang the phone as in Chapter 5. Make five runs of twenty periods at each of the amplitudes 0.10, 0.20, 0.30, 0.40 and 0.50 rad, about 6 to 29 degrees.
2. For each run, read the amplitude at the start and at the end of the twenty periods, and take the mean. Find $\bar{T}$ and $s(\bar{T})$ for each amplitude.
3. Set up the drop of Chapter 8 with $H = \qty{1.000}{m}$. Make ten drops with the phone on the floor beside the point of impact. Then make ten with the phone on the stool, half way up, and ten with it on the table. Keep the phone about 20 cm from the line of the fall each time.
4. Find $\bar{t}$ and $u(\bar{t})$ for each height of the phone, $h_\mathrm{p}$.
5. Fit a straight line to each set, and find $g$ from each part as below.

::: safety
Swing the phone low over a bed or a cushion. At the large amplitudes, check the knot before each run and keep your face out of the plane of the swing. Clear the floor where the ball lands, and keep the phone on the floor out of the path of the ball. Do not stand on the stool.
:::
:::

## Part A: the amplitude

*Simulated readings.* The readings of this section are simulated readings, not a measurement. The periods were made with the exact law of the pendulum (@sec:sys-finding) for the phone of Chapter 5, with its clock 30 ppm fast. Each mean has $s(\bar{T}) = \qty{0.1109}{ms}$, as in Chapter 5. Each amplitude was read to within $\pm 0.010$ rad, so $u(\theta_0) = 0.010/\sqrt{3} = \qty{0.0058}{rad}$.

| $\theta_0$, rad | 0.10 | 0.20 | 0.30 | 0.40 | 0.50 |
| --- | --- | --- | --- | --- | --- |
| $\bar{T}$, s | 1.799728 | 1.803411 | 1.808963 | 1.816513 | 1.827697 |

To second order the period is
$$ T = T_0 \left(1 + k\,\theta_0^2\right) , $$ {#eq:sys-amplitude-line}
with $k = 1/16$ for the exact law. So $\bar{T}$ against $\theta_0^2$ should be a straight line with the intercept $T_0$ and the slope $T_0 k$. The amplitude has an uncertainty as well as the period. An error $\delta\theta_0$ moves $\theta_0^2$ by $2\theta_0\,\delta\theta_0$, so it acts like an error $2 T_0 k\,\theta_0\,\delta\theta_0$ in $\bar{T}$. The weighted fit uses the effective variances of @sec:lsq-residuals,
$$ u_\mathrm{eff}^2 = u^2(\bar{T}) + \left(2 T_0 k\,\theta_0\,u(\theta_0)\right)^2 , $$
which grow from 0.17 ms at the smallest amplitude to 0.67 ms at the largest. The fit gives $T_0 = \qty{1.798621}{s}$ with $u = \qty{0.165}{ms}$, and the slope $T_0 k = \qty{0.11492}{s}$ with $u = \qty{0.00229}{s}$. Their correlation is $-0.595$, and $\chi^2 = 1.61$ for 3 degrees of freedom. @fig:sys-lab-amplitude shows the line and its residuals.

::: figure fig:sys-lab-amplitude {fig=f2-12-lab-amplitude width=1}
Part A of the lab, simulated readings. (a) The mean period of the phone pendulum at five amplitudes against $\theta_0^2$, with the weighted straight line of @eq:sys-amplitude-line. (b) The residuals from the line in ms, each with its effective standard uncertainty, which grows with the amplitude.
:::

The ratio of the slope to the intercept is $k = 0.06390$. Its uncertainty needs the covariance of the two (@sec:cov-ratio), and it is $u(k) = 0.00128$. Then $(k - 1/16)/u(k) = 1.09$. The exact law has a term in $\theta_0^4$ as well, which tilts a straight line through these amplitudes. A line through the exact periods with no noise has $k = 0.06345$, and our $k$ lies 0.35 of $u(k)$ from it. The correction of Chapter 5 passes the test.

Chapter 5 timed the phone at 0.120 rad and divided by $1 + 0.120^2/16$. That gave $T_0 = \qty{1.798607}{s}$, with $u = \qty{0.111}{ms}$ from the scatter. The line gives $\qty{0.014}{ms}$ more, and $\zeta = 0.07$. The clock is left out of both uncertainties here, since it moves both values alike and cancels in the difference. It cancels in $k$ too, because it scales the intercept and the slope by the same factor. For $g$ the clock counts. With it, $u(T_0) = \qty{0.173}{ms}$. The model of Chapter 5 with $T_0$ and $\theta_0 = 0$ gives
$$ g_\text{pend} = \qty{9.808345}{m/s^2}, \qquad u = \qty{0.019268}{m/s^2} , $$
with the covariance of $\ell$ and $d$ (@sec:cov-law).

## Part B: the place of the phone

The tap of the finger starts the clock at the height $H$ of the table, and the landing stops it at the floor. A phone at the height $h_\mathrm{p}$ hears the tap after $(H - h_\mathrm{p})/c_\text{s}$ and the landing after $h_\mathrm{p}/c_\text{s}$, where $c_\text{s}$ is the speed of sound. So it reads
$$ \bar{t} = t_\mathrm{f} + \frac{2 h_\mathrm{p} - H}{c_\text{s}} , $$ {#eq:sys-phone-height}
where $t_\mathrm{f}$ is the true time of fall. The reading is a straight line in $h_\mathrm{p}$ with the slope $2/c_\text{s}$. At $h_\mathrm{p} = H/2$ the two sounds travel equally far, and $\bar{t} = t_\mathrm{f}$.

*Simulated readings.* These readings are simulated too, not a measurement. They were made as in Chapter 8, for $g = \qty{9.8100}{m/s^2}$, $H = \qty{1.0000}{m}$, $c_\text{s} = \qty{343}{m/s}$ and a scatter of 2 ms. The ten drops with the phone on the table are those of Chapter 8. The times, in s, are in the table below and in @fig:sys-lab-sound:

| $h_\mathrm{p}$ | Drops 1 to 10 | $\bar{t}$, ms | $u(\bar{t})$, ms |
| --- | --- | --- | --- |
| 0 | 0.446, 0.444, 0.450, 0.447, 0.447, 0.446, 0.451, 0.446, 0.449, 0.445 | 447.1 | 0.70632 |
| 0.5 m | 0.452, 0.451, 0.449, 0.453, 0.450, 0.451, 0.449, 0.452, 0.455, 0.450 | 451.2 | 0.59255 |
| 1.0 m | 0.450, 0.453, 0.454, 0.457, 0.456, 0.455, 0.454, 0.456, 0.454, 0.454 | 454.3 | 0.61554 |

::: figure fig:sys-lab-sound {fig=f2-12-lab-sound width=1}
Part B of the lab, simulated readings. The time of fall read by the phone against the height of the phone. Small grey dots are the ten drops at each height, spread sideways; the coloured dots are their means with $\pm u(\bar{t})$. The line is the weighted fit of @eq:sys-phone-height. The dashed line marks $h_\mathrm{p} = H/2$, and the hollow circle the line there, 450.9 ms.
:::

The weighted line (@sec:lsq-weighted) has the intercept $\qty{447.319}{ms}$ with $u = \qty{0.624}{ms}$ and the slope $\qty{7.147}{ms/m}$ with $u = \qty{0.934}{ms/m}$. Their covariance is $\qty{-0.473}{ms^2/m}$, and $\chi^2 = 0.44$ for one degree of freedom. The slope gives $c_\text{s} = 2/(\qty{7.147}{ms/m}) = \qty{279.8}{m/s}$ with $u = \qty{36.5}{m/s}$. That lies 1.73 of its uncertainties below 343 m/s. The delays are small next to the scatter of the drops, so the slope is poorly known. The line at $H/2$ is well known all the same:
$$ t_\mathrm{f} = \qty{450.892}{ms}, \qquad u = \sqrt{0.624^2 + 0.5^2 \times 0.934^2 + 2 \times 0.5 \times (-0.473)}\ \mathrm{ms} = \qty{0.367}{ms} . $$
The covariance of the intercept and the slope makes $u(t_\mathrm{f})$ smaller than either of the first two terms (@sec:lsq-parameter-uncertainty). The line uses all 30 drops, so $t_\mathrm{f}$ is better known than the ten drops at half height on their own, with $u = \qty{0.593}{ms}$.

Then $g_\text{ball} = 2H/t_\mathrm{f}^2 = \qty{9.837491}{m/s^2}$. The height contributes 0.012379 m/s² to $u$ and the time 0.016035 m/s², so $u = \qty{0.020257}{m/s^2}$. The drops at half height by themselves would give $\qty{9.824078}{m/s^2}$ with $u = \qty{0.028612}{m/s^2}$.

## Part C: the test

The two values share the class of the tape, which reads $\ell$, $d$ and $H$. As in Chapter 8, their covariance is $\qty{1.994e-5}{m^2/s^4}$, a correlation of 0.051. The difference is $g_\text{ball} - g_\text{pend} = \qty{0.029145}{m/s^2}$ with
$$ u = \sqrt{0.020257^2 + 0.019268^2 - 2 \times 1.994 \times 10^{-5}}\ \mathrm{m/s^2} = \qty{0.027235}{m/s^2} , $$
so $\zeta = 1.07$. In Chapter 8 the same two methods gave $\zeta = -3.45$. The two corrections, each measured, remove the conflict. Now the two results may be combined. With the covariance (@sec:cmb-correlated), the pendulum gets the weight 0.526 and the ball 0.474, and
$$ g = \qty{9.822150}{m/s^2}, \qquad u = \qty{0.014313}{m/s^2} . $$
The simulation used $g = \qty{9.8100}{m/s^2}$, which lies 0.85 standard uncertainties below this value. Chapter 13 reports it with an expanded uncertainty.

::: check chk:sys-lab
1. Why does the error of the clock cancel in $k$ but not in $T_0$?
2. Where must the phone be for the two sounds to cancel? Why is $t_\mathrm{f}$ from the line better than the mean of the drops there?
3. The slope gave $c_\text{s} = \qty{279.8}{m/s}$. Is that a reason to doubt $g_\text{ball}$?
:::
