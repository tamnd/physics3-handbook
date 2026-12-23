---
title: Spreading and thermal waves
---

A cellar a few metres down stays cool in summer and does not freeze in winter, and the diffusion equation says why. This section builds the answer to any start from the answer to one point release. It then drives the surface of the ground with the seasons. The yearly wave of heat that follows is measured down to a metre in Nebraska.

## The answer to a point release

The simplest start is an amount $N$ of dye put down at one point, $x = 0$, at the time $t = 0$. Its later profile is the Gaussian of @exr:pde-gaussian-solves,
$$ u(x, t) = N\,G(x, t) , \qquad G(x, t) = \frac{1}{\sqrt{4\pi Dt}}\,\exp\!\left(-\frac{x^2}{4Dt}\right) , $$ {#eq:pde-kernel}
with the width $\sigma = \sqrt{2Dt}$ and the area $1$ under the heat kernel $G$. The dye of the opening has $D = \qty{4.0e-10}{m^2/s}$. Its kernel is \qty{1.6971}{mm} wide after an hour, \qty{8.3138}{mm} after a day and \qty{14.400}{mm} after three days (@fig:pde-kernel).

The kernel builds the answer to every other start, because the equation is linear. A sum of solutions is a solution, and so is a solution times a number. Cut a starting profile $u_0(x)$ into thin strips. The strip at $y$ holds the amount $u_0(y)\,\mathrm{d}y$, and it spreads as its own kernel, centred at $y$. Add the strips:
$$ u(x, t) = \int_{-\infty}^{\infty} G(x - y, t)\,u_0(y)\,\mathrm{d}y . $$ {#eq:pde-superposition}
Each point of the later profile is a weighted mean of the start, with the weights of a Gaussian of the width $\sqrt{2Dt}$. That is why the profile only gets smoother.

Take a band of dye \qty{4}{mm} wide, with the concentration $u_0$ inside $|x| < a$, $a = \qty{2}{mm}$, and none outside. @eq:pde-superposition gives the centre as $u(0, t) = u_0\,\mathrm{erf}\bigl(a/(2\sqrt{Dt})\bigr)$, with the error function $\mathrm{erf}\,s = (2/\sqrt{\pi})\int_0^s e^{-v^2}\,\mathrm{d}v$. The centre keeps \qty{76.141}{\%} of its concentration after an hour, \qty{19.011}{\%} after a day and \qty{11.046}{\%} after three days. Once the band is much narrower than $\sqrt{2Dt}$, it spreads as a kernel with $N = 2au_0$, and the start no longer shows.

::: figure fig:pde-kernel {fig=f4-06-kernel width=1}
The heat kernel and the sum of kernels, for a dye in gelatine with $D = \qty{4.0e-10}{m^2/s}$. (a) The kernel $G(x, t)$ of @eq:pde-kernel after an hour, a day (accent) and three days, in units of \unit{1/mm}. Each has the area $1$. (b) A band \qty{4}{mm} wide (dashed) after an hour, a day (accent) and three days, from @eq:pde-superposition. The centre falls to \qty{76.1}{\%}, \qty{19.0}{\%} and \qty{11.0}{\%} of the start.
:::

## No front and no speed

Does the dye then reach every point at once? The kernel is positive at every $x$ for every $t > 0$, so in the model it does. The amount far out, though, is tiny. After a day the dye kernel is \qty{48.511}{\%} of its peak at \qty{1}{cm}, \qty{5.5381}{\%} at \qty{2}{cm} and $9.4068\times10^{-6}$ of it at \qty{4}{cm}. For heat in copper, \qty{10}{cm} from a point release, the kernel after one second is $4.37\times10^{-10}$ of its peak.

A Gaussian has thin tails: beyond $\sigma$ on one side lies \qty{15.866}{\%} of the area, beyond $2\sigma$ lies \qty{2.275}{\%}, and beyond $3\sigma$ only \qty{0.13499}{\%}. So the reach of diffusion is a few times $\sqrt{2Dt}$, and it grows as the square root of the time. There is no front that moves at a speed. Far out in the tails the model fails, since a molecule would have to outrun its own thermal speed. The amounts there are far below anything a sensor could detect.

## The yearly wave in the ground

The surface of the ground warms in summer and cools in winter, nearly as a cosine with the period of a year. Model it as $T(0, t) = \bar{T} + A_0\cos\omega t$, with the angular frequency $\omega = 2\pi/P$ and the period $P = \qty{365.25}{d}$, so $\omega = \qty{1.99102e-7}{s^{-1}}$. Far down the ground stays at the mean $\bar{T}$. The heat equation @eq:pde-heat, with $z$ the depth, then has the solution
$$ T(z, t) = \bar{T} + A_0\,e^{-z/d}\cos\!\left(\omega t - \frac{z}{d}\right) , \qquad d = \sqrt{\frac{2D}{\omega}} . $$ {#eq:pde-thermal-wave}
To check it, write the cosine as the real part of $e^{i\omega t}e^{-qz}$. The heat equation asks for $i\omega = Dq^2$, so $q = (1 + i)\sqrt{\omega/(2D)} = (1 + i)/d$. The real part of $q$ gives the fall and the imaginary part the lag.

The length $d$ is the **thermal skin depth**. With each $d$ of depth the swing shrinks by the factor $e$, and the lag grows by one radian, $P/(2\pi) = \qty{58.131}{d}$ for the yearly wave. The crests run down at $\omega d$, but this is the speed of a pattern that the seasons keep up. No heat flows at that speed, and the wave dies out within a few $d$. A daily swing has $\omega$ larger by $365.25$, so its skin depth is $\sqrt{365.25} = 19.111$ times smaller.

## Five depths at Lincoln

The U.S. Climate Reference Network records the soil temperature each hour at five depths [@diamond2013]. @fig:pde-ground shows a year at the station Lincoln 11 SW in Nebraska, from data set uscrn-soil. Near the top the curves are ragged, with the weather of each week. With depth the swing shrinks, the ripples smooth out, and the peak comes later. At each depth a fit of $\bar{T} + A\cos\bigl(\omega(t - t_\mathrm{p})\bigr)$ to the 8778 hours gives the swing $A$. It also gives the day $t_\mathrm{p}$ of the peak, counted from the start of 2024.

| depth $z$ | mean (°C) | swing $A$ (K) | peak day $t_\mathrm{p}$ |
|---|---|---|---|
| \qty{5}{cm} | 12.836 | 11.594 | 205.63 |
| \qty{10}{cm} | 12.895 | 10.821 | 209.33 |
| \qty{20}{cm} | 13.120 | 10.652 | 211.46 |
| \qty{50}{cm} | 13.045 | 10.032 | 214.56 |
| \qty{100}{cm} | 12.829 | 8.963 | 220.31 |

Does the real ground follow @eq:pde-thermal-wave? It makes two predictions. The logarithm of the swing falls in a straight line, $\ln A = \ln A_0 - z/d$, and the peak day rises in a straight line, by $P/(2\pi d)$ for each metre. Both lines must give the same $d$. A fit of the first gives $d = \qty{4.1778}{m}$, and the slope of the second, \qty{13.629}{d/m}, gives $d = \qty{4.2653}{m}$ (@fig:pde-ground-fit). The two agree to \qty{2}{\%}. With $D = \omega d^2/2$ the soil has $D = \qty{1.74e-6}{m^2/s}$ from the swing and \qty{1.81e-6}{m^2/s} from the lag.

::: figure fig:pde-ground {fig=f4-06-ground width=1}
A year of soil temperature at Lincoln 11 SW, Nebraska, in 2024, from the U.S. Climate Reference Network (data set uscrn-soil). Daily means at \qty{5}{cm}, \qty{10}{cm}, \qty{20}{cm}, \qty{50}{cm} and \qty{100}{cm}, each with its own line, named at the right. The weather ripples fade with depth, the swing shrinks from \qty{11.6}{K} to \qty{9.0}{K}, and the peak comes \qty{15}{d} later at \qty{1}{m}.
:::

::: figure fig:pde-ground-fit {fig=f4-06-ground-fit width=1}
The two tests of @eq:pde-thermal-wave on the five depths. (a) The swing $A$ on a log scale against the depth, with the fitted line $\ln A = \ln A_0 - z/d$, $d = \qty{4.18}{m}$. (b) The day of the peak against the depth, with the fitted line of slope \qty{13.6}{d/m}, which gives $d = \qty{4.27}{m}$. The points miss the lines by at most \qty{3.5}{\%} in the swing and \qty{2.3}{d} in the peak day.
:::

The value of $D$ is high for soil. Handbooks give about \qty{2e-7}{m^2/s} for dry soil and up to \qty{1e-6}{m^2/s} for wet sand. The model takes one $D$ at every depth and heat carried only by conduction. Rain that soaks in carries heat down with it, and frozen soil and snow change the surface in winter. So the fitted $D$ is an effective value for this field in this year. The model still predicts the lag from the swing to \qty{2}{\%}.

A model with round values fits all five depths: $\bar{T} = \qty{12.9}{°C}$, $A_0 = \qty{11.3}{K}$, $d = \qty{4.2}{m}$, and the surface peak on day 207, the 26th of July. @fig:pde-ground-wave follows it down. At \qty{3.0}{m} the swing is $e^{-3.0/4.2} = 0.48954$ of the surface one, \qty{5.5318}{K}, and the peak comes \qty{41.522}{d} later.

::: figure fig:pde-ground-wave {fig=f4-06-ground-wave width=1 interactive=pde-ground}
The yearly wave of @eq:pde-thermal-wave with $\bar{T} = \qty{12.9}{°C}$, $A_0 = \qty{11.3}{K}$ and $d = \qty{4.2}{m}$, fitted to Lincoln. (a) A year at the surface (dashed) and at the depth $z = \qty{3.0}{m}$ (accent). The swing falls to \qty{5.53}{K}, and the peak comes \qty{41.5}{d} later. (b) The envelope $\bar{T} \pm A_0 e^{-z/d}$ against the depth down to \qty{15}{m}, with the depth $z$ marked. In the moving figure, the slider sets the depth from \qty{0}{m} to \qty{15}{m}, and the wave shrinks and lags.
:::

::: example ex:pde-tenth (A tenth of the swing)
At what depth does the yearly swing at Lincoln fall to a tenth of its surface value, and how late is the peak there? Use $d = \qty{4.2}{m}$, $A_0 = \qty{11.3}{K}$ and the surface peak on day 207.

*Estimate.* A factor of $e$ takes \qty{4.2}{m}, and $10$ lies between $e^2$ and $e^3$, so the depth lies between \qty{8.4}{m} and \qty{12.6}{m}.

*Solution.* @eq:pde-thermal-wave asks for $e^{-z/d} = 0.1$, so
$$ z = d\ln 10 = \qty{4.2}{m}\times 2.302585 = \qty{9.6709}{m} . $$
The lag is $z/d = \ln 10$ radians, that is
$$ \frac{\ln 10}{\omega} = \frac{2.302585}{\qty{1.99102e-7}{s^{-1}}} = \qty{1.1565e7}{s} = \qty{133.85}{d} . $$
The swing there is \qty{1.13}{K}, and the peak falls on day 341, early in December.

*Check.* The answer lies in the range of the estimate, at $\ln 10 = 2.30$ skin depths. At $z = \pi d = \qty{13.195}{m}$ the lag reaches \qty{182.63}{d}, half a year, so the ground there is warmest in midwinter. Its swing is only $e^{-\pi} = 0.0432$ of the surface one.
:::

The cellar of the opening now has its numbers. At \qty{3}{m} the swing is half the one at the surface, and the warmest day comes six weeks late. Below about \qty{10}{m} the ground keeps nearly the mean temperature of the year. That is why a cave feels cool in summer.

::: check chk:pde-spreading
1. A point release of dye in gelatine, with $D = \qty{4.0e-10}{m^2/s}$, is \qty{1.6971}{mm} wide after an hour. How wide is it after four hours, and how high is its peak compared with the one at an hour?
2. A soil has $D = \qty{5e-7}{m^2/s}$. Find the skin depth of the yearly wave.
3. The yearly swing at a depth is \qty{4}{K} and the surface swing is \qty{12}{K}, with $d = \qty{3}{m}$. At what depth is the point, and how late is its peak?
:::
