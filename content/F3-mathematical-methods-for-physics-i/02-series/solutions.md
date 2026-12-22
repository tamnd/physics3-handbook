---
title: Solutions
---

## Check yourself

::: answer chk:ser-ready
1. $3x^2$, $\cos x$, $2e^{2x}$ and $-1/x^2$.
2. The speed is $\mathrm{d}x/\mathrm{d}t = 10t$, which is \qty{20}{m/s} at $t = \qty{2}{s}$.
3. $(1 + x)^2 = 1 + 2x + x^2$ and $(1 + x)^3 = 1 + 3x + 3x^2 + x^3$. At $x = 0.01$ the terms $x^2 = 0.0001$, $3x^2 = 0.0003$ and $x^3 = 0.000001$ are below $0.001$.
4. $\sin 0.1 = 0.09983$, only 0.17 percent below $0.1$. $\sin 1 = 0.8415$, 16 percent below 1.
5. $T = 2\pi\sqrt{L/g} = 2\pi\sqrt{\qty{1.0}{m}/\const{g}} = \qty{2.0}{s}$.
:::

::: answer chk:ser-rates
1. The speed is $(26.0 - 0)/(\qty{4}{s}) = \qty{6.5}{m/s}$. The acceleration is $(26.0 - 2 \times 12.0 + 0)/(\qty{2}{s})^2 = \qty{0.5}{m/s^2}$.
2. The forward difference is $(e^{0.1} - 1)/0.1 = 1.05171$, with the error $0.0517$; @eq:ser-difference-errors gives $(h/2)f'' = 0.05$. The central difference is $(e^{0.1} - e^{-0.1})/0.2 = 1.001668$, with the error $0.00167$, and $(h^2/6)f''' = 0.001667$.
3. By the chain rule, $\mathrm{d}V/\mathrm{d}t = 4\pi r^2\,\mathrm{d}r/\mathrm{d}t = 4\pi(\qty{0.10}{m})^2(\qty{0.002}{m/s}) = \qty{2.5e-4}{m^3/s}$, a quarter of a litre each second.
:::

::: answer chk:ser-taylor
1. $\sin x \approx x - x^3/6$, so $\sin 0.2 \approx 0.2 - 0.001333 = 0.198667$. A calculator gives $0.198669$. The difference, $2.7 \times 10^{-6}$, is the next term $x^5/120$.
2. With $n = -\tfrac12$ and $-x$ in place of $x$ in @eq:ser-binomial: $1/\sqrt{1 - x} = 1 + \tfrac12 x + \tfrac38 x^2 + \dots$
3. $\ln 3 = \ln(1 + 2)$ needs $x = 2$, outside the radius of convergence: the terms $2^n/n$ grow. The series of $\ln 1.5$ alternates, and the series of $\ln 2 = \sum (\tfrac12)^n/n$ has positive terms. Ten terms of each give $0.40543 + 0.69306 = 1.0985$, against $\ln 3 = 1.0986$, so $\ln 3 = 1.10$ to three digits. Eight terms of each already give $1.098$.
:::

::: answer chk:ser-small-parameter
1. $\Delta g/g = -2h/R = -2 \times 320/6371000 = -1.0 \times 10^{-4}$. The period grows by half of that fraction, $5.0 \times 10^{-5}$, so the clock loses $86400 \times 5.0 \times 10^{-5} = \qty{4.3}{s}$ a day.
2. $E = mc^2\sqrt{1 + p^2/(m^2c^2)} \approx mc^2\left(1 + p^2/(2m^2c^2)\right) = mc^2 + p^2/(2m)$. The leading order is the rest energy $mc^2$, and the first correction is the kinetic energy of Newton, $p^2/(2m)$.
3. $V \propto r^3$, so the volume grows by $3 \times 0.3 = 0.9$ percent.
:::

::: answer chk:ser-error
1. The polynomial $1 - \theta^2/2$ is also of order 3, because the term $\theta^3$ is zero. The fourth derivative of $\cos$ is $\cos$, so $M = 1$, and the error is at most $\theta^4/24$. It is below $10^{-4}$ for $\theta^4 < 0.0024$, that is, for $\theta < 0.221$ rad, or $12.7^\circ$.
2. The terms are $1, -1, \tfrac12, -\tfrac16, \tfrac1{24}, -\tfrac1{120}, \tfrac1{720}, -\tfrac1{5040}, \dots$ The term $1/5040 = 0.000198$ is the first below $0.0005$, so seven terms are enough: they give $0.368056$, with an error below $0.000198$. The true value is $0.367879$.
3. $\sqrt{1 + x} = 1 + x/2 - x^2/8 + \dots$, so the first term left out is $-0.01/8 = -0.00125$: $1.05$ is about $0.00125$ too high. A calculator gives $\sqrt{1.1} = 1.048809$, so the error is $0.00119$.
:::

::: answer chk:ser-pendulum
1. $T_0 = 2\pi\sqrt{\qty{2.5}{m}/\const{g}} = \qty{3.172}{s}$. At $45^\circ = 0.7854$ rad, $\theta_0^2/16 = 0.03855$ and $11\theta_0^4/3072 = 0.00136$, so $T = 3.172 \times 1.03992 = \qty{3.298}{s}$. The exact value is \qty{3.299}{s}.
2. $\theta_0^2/16 = 0.005$ gives $\theta_0 = \sqrt{0.08} = 0.283$ rad, or $16.2^\circ$.
3. $b_0 = \cos 30^\circ = 0.866025$, so $a_1 = 0.933013$ and $b_1 = 0.930605$. Then $1/a_1 = 1.071797$, 0.13 percent below the exact ratio, and $1/b_1 = 1.074570$, 0.13 percent above it. The exact value lies between the two.
:::

::: answer chk:ser-equilibrium
1. $U = -U_0(1 - x^2/a^2 + \dots)$, so $U''(0) = 2U_0/a^2$ and $\omega = \sqrt{2U_0/(ma^2)}$.
2. $T = 2\pi\sqrt{R/g} = 2\pi\sqrt{\qty{0.20}{m}/\const{g}} = \qty{0.90}{s}$.
3. $U = \tfrac12 kx^2 - mgx$ has its minimum where $U' = kx - mg = 0$, at $x_0 = mg/k$. There $U''(x_0) = k$, as before, so $\omega = \sqrt{k/m}$. Gravity moves the equilibrium down but does not change the curvature.
:::

## Exercises

::: answer exr:ser-predict-check
(a) 1.001907, 1.017404, 1.072845 and 1.176012. (b) $22.9^\circ$. (c) After 2.8 of its own periods.
:::

::: solution exr:ser-predict-check
(a) In radians the amplitudes are 0.1745, 0.5236, 1.0472 and 1.5708. The series gives 1.001907, 1.017404, 1.072845 and 1.176012, against the exact 1.001907, 1.017409, 1.073182 and 1.180341. The error grows from below $10^{-6}$ at $10^\circ$ to 0.4 percent at $90^\circ$. (b) $\theta_0^2/16 = 0.01$ gives $\theta_0 = 0.4$ rad $= 22.9^\circ$; the exact limit is $22.8^\circ$. (c) The pendulum at $10^\circ$ makes $1/1.001907$ periods in the time $T_0$, and the one at $90^\circ$ makes $1/1.180341$. The difference is $0.1509$ of a period in each $T_0$, so it reaches half a period at $t = 0.5/0.1509\ T_0 = 3.3\,T_0$, which is 2.8 periods of the pendulum at $90^\circ$. After that the two move in opposite directions.
:::

::: answer exr:ser-ball-video
(a) 3.00, 2.05, 1.10, 0.05, $-0.95$, $-1.85$ and \qty{-2.85}{m/s}. (b) At about \qty{0.41}{s}. (c) Between $-9$ and \qty{-11}{m/s^2}, mean \qty{-9.86}{m/s^2}. (d) \qty{-9.75}{m/s^2}.
:::

::: solution exr:ser-ball-video
<!-- phb:allow U008 the slope of a fit to the heights of the exercise, not the constant g -->
(a) At $t = \qty{0.1}{s}$, $(1.80 - 1.20)/(\qty{0.2}{s}) = \qty{3.00}{m/s}$, and so on. (b) The speed changes sign between $0.4$ and \qty{0.5}{s}, from $+0.05$ to \qty{-0.95}{m/s}. A straight line between the two gives zero at $0.4 + 0.1 \times 0.05/1.00 = \qty{0.405}{s}$. (c) At $t = \qty{0.1}{s}$, $(1.80 - 2 \times 1.55 + 1.20)/(\qty{0.1}{s})^2 = \qty{-10}{m/s^2}$. The seven values are $-10$, $-9$, $-10$, $-11$, $-9$, $-9$ and $-11$. Each height is rounded to $\delta = \qty{0.005}{m}$, and the second difference turns that into an error of up to $4\delta/h^2 = \qty{2}{m/s^2}$: a change of one centimetre in one height changes the result by \qty{1}{m/s^2}. (d) $(-2.85 - 3.00)/(\qty{0.6}{s}) = \qty{-9.75}{m/s^2}$, within 1 percent of $-g$. A difference over the long step of \qty{0.6}{s} lets in less noise than the short steps of (c). A fit of a parabola to all nine heights gives \qty{-9.810}{m/s^2}.
:::

::: answer exr:ser-rounding-step
(b) $h \approx 8 \times 10^{-6}$, with an error near $2 \times 10^{-11}$. (c) $h \approx \qty{0.1}{s}$, with an error near \qty{0.03}{m/s}.
:::

::: solution exr:ser-rounding-step
(a) The total error is $E(h) = h^2M/6 + \delta/h$, with $M = \lvert f''' \rvert$. Its derivative $hM/3 - \delta/h^2$ is zero at $h^3 = 3\delta/M$. (b) $f''' = -\cos 1$, so $M = 0.540$ and $h = (3 \times 10^{-16}/0.540)^{1/3} = 8.2 \times 10^{-6}$. The two errors are then $6 \times 10^{-12}$ and $1.2 \times 10^{-11}$, a total of $1.8 \times 10^{-11}$. That is the bottom of the curve of @fig:ser-differences b, near $h = 10^{-5}$. (c) $x''' = A\pi^3\sin(\pi t)$, so $M = 0.20 \times \pi^3 = \qty{6.2}{m/s^3}$. With $\delta = \qty{0.002}{m}$, $h = (3 \times 0.002/6.2)^{1/3} = \qty{0.099}{s}$, about three frames of a video at 30 frames per second. The error is then about \qty{0.03}{m/s}, 5 percent of the largest speed $A\pi = \qty{0.63}{m/s}$.
:::

::: answer exr:ser-cos-series
(a) $\cos x = 1 - x^2/2 + x^4/24 - x^6/720 + \dots$ (b) 0.9553375 and 0.9553365; a calculator gives 0.9553365.
:::

::: solution exr:ser-cos-series
(a) The derivatives of $\cos$ at 0 are $1, 0, -1, 0, 1, \dots$ in turn, so @eq:ser-taylor gives the terms $1$, $-x^2/2!$, $x^4/4!$ and so on. The derivative of $x - x^3/3! + x^5/5! - \dots$ term by term is $1 - 3x^2/3! + 5x^4/5! - \dots = 1 - x^2/2! + x^4/4! - \dots$, the same series. (b) $1 - 0.045 + 0.0003375 = 0.9553375$, and the term $-0.3^6/720 = -0.0000010$ gives $0.9553365$.
:::

::: answer exr:ser-tan-series
(a) $\tan x = x + x^3/3 + \dots$ (b) $0.202667$ against $0.202710$. (c) Up to $9.9^\circ$.
:::

::: solution exr:ser-tan-series
(a) $\tan x = (x - x^3/6 + \dots)/(1 - x^2/2 + \dots)$. By the binomial rule $1/(1 - x^2/2) \approx 1 + x^2/2$, so $\tan x \approx (x - x^3/6)(1 + x^2/2) = x + x^3/2 - x^3/6 = x + x^3/3$, to the order $x^3$. (b) $0.2 + 0.008/3 = 0.202667$. The rest, $4.3 \times 10^{-5}$, is the next term $2x^5/15$. (c) The relative error is about $\theta^2/3$, which is 0.01 at $\theta = 0.173$ rad, or $9.9^\circ$. The rule for the tangent fails sooner than the rule for the sine, because its first correction is twice as large and of the other sign.
:::

::: answer exr:ser-euler-series
(a) The terms without $i$ make the series of $\cos\varphi$, and the terms with $i$ make $i$ times the series of $\sin\varphi$. (b) The product is $1 + \varphi^4/4$.
:::

::: solution exr:ser-euler-series
(a) $e^{i\varphi} = 1 + i\varphi + (i\varphi)^2/2! + (i\varphi)^3/3! + (i\varphi)^4/4! + \dots$ With $i^2 = -1$, $i^3 = -i$ and $i^4 = 1$, this is $1 + i\varphi - \varphi^2/2! - i\varphi^3/3! + \varphi^4/4! + \dots$ The terms without $i$ are $1 - \varphi^2/2! + \varphi^4/4! - \dots = \cos\varphi$, and the terms with $i$ are $i(\varphi - \varphi^3/3! + \dots) = i\sin\varphi$. (b) $(1 + i\varphi - \varphi^2/2)(1 - i\varphi - \varphi^2/2) = (1 - \varphi^2/2)^2 + \varphi^2 = 1 + \varphi^4/4$. The terms $\varphi^2$ cancel, as they must, since $\lvert e^{i\varphi} \rvert = 1$. The term $\varphi^4/4$ is not real: it comes from the terms that were cut off, and the terms $\varphi^3$ and $\varphi^4$ of the two series cancel it. Its size, of the order of the first term left out, is the error of the product.
:::

::: answer exr:ser-ln-terms
(a) 15 terms. (b) 16 terms. (c) About half a million terms.
:::

::: solution exr:ser-ln-terms
(a) The terms are $0.5^n/n$, they alternate, and they shrink, so the error after $n$ terms is less than $0.5^{n+1}/(n+1)$. For $n = 14$ this is $2.0 \times 10^{-6}$; for $n = 15$ it is $9.5 \times 10^{-7}$. So 15 terms are enough; their error is $6.5 \times 10^{-7}$. (b) The rest after $n$ terms is $\sum_{m > n}(\tfrac12)^m/m$. Each term is at most $1/(n + 1)$ times $(\tfrac12)^m$, and the geometric series gives $\sum_{m > n}(\tfrac12)^m = (\tfrac12)^n$. So the rest is less than $(\tfrac12)^n/(n + 1)$: $1.9 \times 10^{-6}$ for $n = 15$ and $9.0 \times 10^{-7}$ for $n = 16$. Sixteen terms are enough; their error is $8.5 \times 10^{-7}$. (c) At $x = 1$ the terms are $1/n$, and the bound for alternating series says $n$ near $10^6$. The true error is close to half the next term, $1/(2n)$, so about $5 \times 10^5$ terms are needed. A series near the edge of its radius of convergence is of no use for numbers.
:::

::: answer exr:ser-mountain-g
(a) $g$ is 0.28 percent smaller. (b) About \qty{120}{s} a day. (c) Yes: the next term is 0.2 percent of the first.
:::

::: solution exr:ser-mountain-g
(a) By @eq:ser-gravity-series, $\Delta g/g = -2h/R = -2 \times 8849/6371000 = -0.00278$. (b) $T_0 \propto g^{-1/2} \propto R + h$, so the period grows by the fraction $h/R = 0.00139$, and the clock loses $86400 \times 0.00139 = \qty{120}{s}$, two minutes a day. (c) The next term of $g$ is $3(h/R)^2 = 5.8 \times 10^{-6}$, 0.2 percent of the first-order change. For the clock the first order is exact, since $T_0$ is proportional to $R + h$. The rocks of the mountain pull too, so a real clock on Everest loses a little less.
:::

::: answer exr:ser-horizon
(b) \qty{4.65}{km}, \qty{35.7}{km} and \qty{2258}{km} to leading order; for the ISS the exact distance is \qty{2293}{km}, 1.5 percent more.
:::

::: solution exr:ser-horizon
(a) The line of sight touches the Earth at a right angle to the radius, so $(R + h)^2 = R^2 + d^2$, and $d^2 = 2Rh + h^2$. Then $d = \sqrt{2Rh}\,\sqrt{1 + h/(2R)}$, and the small parameter is $h/R$. To leading order $d = \sqrt{2Rh}$, and the first correction is the factor $1 + h/(4R)$. (b) With $R = \const{R_E_mean}$: $\sqrt{2 \times 6371000 \times 1.7}\ \mathrm{m} = \qty{4.65}{km}$, and \qty{35.7}{km} from the tower. For the ISS, $h/(4R) = 0.016$, so the leading order \qty{2258}{km} is 1.5 percent short of the exact \qty{2293}{km}. Only the ISS needs the correction. Air bends the light a little, so the horizon that you see is a few percent farther than these values.
:::

::: answer exr:ser-dipole-side
(b) $E = \dfrac{p}{4\pi\varepsilon_0 r^3}\left(1 - \dfrac{3d^2}{8r^2} + \dots\right)$, with $p = qd$. (c) The far field is 1.5 percent too large; with the correction, the error is 2 parts in 10,000.
:::

::: solution exr:ser-dipole-side
(a) Each charge is at the distance $\sqrt{r^2 + d^2/4}$, so each field has the size $q/\left(4\pi\varepsilon_0(r^2 + d^2/4)\right)$. The components at a right angle to the dipole cancel. The components along the dipole add, and each is the fraction $(d/2)/\sqrt{r^2 + d^2/4}$ of the field. The sum is $qd/\left(4\pi\varepsilon_0(r^2 + d^2/4)^{3/2}\right)$. (b) Take out $r^3$: $E = \frac{p}{4\pi\varepsilon_0 r^3}(1 + d^2/(4r^2))^{-3/2}$, and the binomial rule with $n = -\tfrac32$ gives the factor $1 - 3d^2/(8r^2)$. The far field is half the field on the axis at the same distance. (c) At $r = 5d$, $d^2/(4r^2) = 0.01$. The exact factor is $1.01^{-3/2} = 0.98519$, so the far field is 1.5 percent too large, and the first correction gives $0.985$, off by $0.0002$. On the axis the correction was $+2.0$ percent; here it is $-1.5$ percent, smaller and of the other sign.
:::

::: answer exr:ser-thermal
(a) $0.00345$, or 0.345 percent. (b) $0.0034540$; the error is $4.0 \times 10^{-6}$. (c) By 0.345 percent.
:::

::: solution exr:ser-thermal
(a) $V = V_0(1 + \alpha\,\Delta T)^3 \approx V_0(1 + 3\alpha\,\Delta T)$, and $3 \times 2.3 \times 10^{-5} \times 50 = 0.00345$. (b) $1.00115^3 - 1 = 0.0034540$. The error, $4.0 \times 10^{-6}$, is the next term $3(\alpha\,\Delta T)^2$, about a thousandth of the change. (c) The density is $m/V$, so it falls by the factor $(1 + 3\alpha\,\Delta T)^{-1} \approx 1 - 3\alpha\,\Delta T$: by 0.345 percent, to first order.
:::

::: answer exr:ser-gps
(a) \qty{3.87}{km/s}. (b) \qty{-7.2}{µs} and \qty{+45.7}{µs} a day; the clocks run fast by \qty{38.5}{µs} a day. (d) About \qty{11.5}{km}.
:::

::: solution exr:ser-gps
(a) With $r = \qty{2.656e7}{m}$, $v = \sqrt{\const{GM_E}/r} = \qty{3874}{m/s}$. (b) $v^2/(2c^2) = 8.35 \times 10^{-11}$, which is \qty{7.2}{µs} in a day of \qty{86400}{s}. $GM/c^2 = \qty{4.435}{mm}$ and $1/R - 1/r = \qty{1.193e-7}{m^{-1}}$, so the second fraction is $5.29 \times 10^{-10}$, or \qty{45.7}{µs} a day. The satellite clocks run fast by $45.7 - 7.2 = \qty{38.5}{µs}$ a day. (c) The small parameters are $v^2/c^2 = 1.7 \times 10^{-10}$ and $GM/(c^2R) = 7.0 \times 10^{-10}$. The next terms are of the order of their squares, near $10^{-19}$, far below what the clocks can see. (d) \qty{38.5}{µs} at \qty{30}{cm} a nanosecond is \qty{11.5}{km}. The satellites correct their clocks for this [@ashby2003].
:::

::: answer exr:ser-cos-bound
(b) Errors $4.165 \times 10^{-6}$, $0.002583$ and $0.0403$; bounds $4.167 \times 10^{-6}$, $0.002604$ and $0.0417$.
:::

::: solution exr:ser-cos-bound
(a) The term $\theta^3$ of the cosine is zero, so $1 - \theta^2/2$ is the Taylor polynomial of order 3 as well as of order 2, and the remainder is $R_3$. The fourth derivative of $\cos$ is $\cos$, of size at most 1, so @eq:ser-remainder-bound gives $\theta^4/4! = \theta^4/24$. (b) At $\theta = 0.1$: $\cos 0.1 = 0.99500417$, the error is $4.165 \times 10^{-6}$, and the bound is $4.167 \times 10^{-6}$. At $0.5$: $0.002583$ against $0.002604$. At $1$: $0.0403$ against $0.0417$. The bound is close for small angles, where $\cos\xi \approx 1$.
:::

::: answer exr:ser-clock-amplitude
(a) It gains about \qty{6.2}{s} a day. (b) To about $0.08^\circ$.
:::

::: solution exr:ser-clock-amplitude
(a) A smaller swing has a shorter period, so the clock gains. By the first correction the period changes by the fraction $(\theta_a^2 - \theta_b^2)/16$, with $4^\circ = 0.06981$ rad and $3.5^\circ = 0.06109$ rad: $(0.004874 - 0.003732)/16 = 7.1 \times 10^{-5}$, or \qty{6.2}{s} a day. (b) From $T = T_0(1 + \theta_0^2/16)$, a change $\Delta\theta_0$ changes the period by the fraction $\theta_0\,\Delta\theta_0/8$. One second a day is $1.16 \times 10^{-5}$, so $\Delta\theta_0 = 8 \times 1.16 \times 10^{-5}/0.0698 = 0.0013$ rad $= 0.08^\circ$, 2 percent of the amplitude. (c) The fraction $\theta_0\,\Delta\theta_0/8$ is proportional to the amplitude: the smaller the swing, the less a change of the swing matters. At $20^\circ$ the same clock would need the amplitude steady to $0.015^\circ$.
:::

::: answer exr:ser-go-period
(a) At $10^\circ$, $30^\circ$, $60^\circ$ and $90^\circ$, as in the table of @sec:ser-pendulum. At $120^\circ$, $150^\circ$ and $170^\circ$ the exact ratios are 1.372881, 1.762204 and 2.439363, and the series to $\theta_0^4$ gives 1.343054, 1.596576 and 1.827724. (b) Six points give ten digits, eight give thirteen. (c) $73.9^\circ$ and $106.0^\circ$.
:::

::: solution exr:ser-go-period
The package `examples/F3/pendperiod` does the three parts, and its tests check the answers. Its function `Ratio(theta0)` takes the amplitude in radians and returns $T/T_0$ by @eq:ser-period-agm. Its body is the listing below; the loop stops when the two means agree to $10^{-15}$, after at most a few steps.

```go file=examples/F3/pendperiod/pendperiod.go region=agm
a, b := 1.0, math.Cos(theta0/2)
for n := 0; n < 100 && math.Abs(a-b) > 1e-15*a; n++ {
    a, b = (a+b)/2, math.Sqrt(a*b)
}
return 1 / a
```

(a) The functions `Series2` and `Series4` give the two series. At $120^\circ$ the series to $\theta_0^2$ gives 1.274156, 7 percent short, and the series to $\theta_0^4$ gives 1.343054, 2.2 percent short. At $170^\circ$ both are far off, 36 and 25 percent. (b) The function `Midpoint(theta0, n)` averages the integrand of @eq:ser-period-integral at $n$ points. At $90^\circ$, its error is $5.6 \times 10^{-4}$ with 2 points, $3.5 \times 10^{-7}$ with 4, $2.5 \times 10^{-10}$ with 6 and $1.9 \times 10^{-13}$ with 8. The integrand is smooth and periodic, so the midpoint rule converges this fast. (c) The function `Limit` halves an interval of amplitudes until the relative error of a series is 1 percent. It finds $73.9^\circ$ for the series to $\theta_0^2$ and $106.0^\circ$ for the series to $\theta_0^4$.
:::

::: answer exr:ser-charges
(a) $U \approx \dfrac{2qQ}{4\pi\varepsilon_0 d}\left(1 + \dfrac{x^2}{d^2}\right)$. (b) $k = \qty{0.029}{N/m}$, $\omega = \qty{5.4}{rad/s}$, $T = \qty{1.17}{s}$. (c) No.
:::

::: solution exr:ser-charges
(a) $U = \frac{qQ}{4\pi\varepsilon_0}\left(\frac{1}{d - x} + \frac{1}{d + x}\right) = \frac{qQ}{4\pi\varepsilon_0}\,\frac{2d}{d^2 - x^2} = \frac{2qQ}{4\pi\varepsilon_0 d}\left(1 - x^2/d^2\right)^{-1}$, and the binomial series gives the factor $1 + x^2/d^2 + \dots$ (b) The spring constant is $U''(0) = 4qQ/(4\pi\varepsilon_0 d^3) = 4 \times 8.99 \times 10^9 \times 10^{-16}/(0.05)^3\ \mathrm{N/m} = \qty{0.0288}{N/m}$. Then $\omega = \sqrt{0.0288/0.001}\ \mathrm{rad/s} = \qty{5.36}{rad/s}$, and $T = 2\pi/\omega = \qty{1.17}{s}$. (c) At the distance $y$ from the middle at a right angle to the wire, each charge is at $\sqrt{d^2 + y^2}$, and $U = \frac{2qQ}{4\pi\varepsilon_0 d}(1 + y^2/d^2)^{-1/2} \approx \frac{2qQ}{4\pi\varepsilon_0 d}(1 - y^2/(2d^2))$. The curvature is negative: the middle is a maximum in this direction, and the bead leaves it sideways. The wire is needed. No arrangement of fixed charges can hold a charge at rest in a stable way; this is Earnshaw's theorem.
:::

::: answer exr:ser-swing-estimate
About \qty{3.2}{s} for a small push and \qty{3.3}{s} at $45^\circ$; about 190 and 180 swings in ten minutes.
:::

::: solution exr:ser-swing-estimate
A swing hangs from about \qty{2.5}{m}, and the seat with the child is near the end, so $L \approx \qty{2.5}{m}$ and $T_0 = 2\pi\sqrt{2.5/9.8}\ \mathrm{s} \approx \qty{3.2}{s}$. At $45^\circ$, $\theta_0^2/16 = 0.04$, so the period is 4 percent longer, near \qty{3.3}{s}. In \qty{600}{s} that is 189 swings against 182. A parent at a fixed beat would be half a swing off after about 12 swings, but a parent pushes when the seat comes back, so the swing sets the beat. A real swing is also not a point mass on a string, and the child moves, so these values are good to about 10 percent.
:::

::: answer exr:ser-lab-g
(a) \qty{9.759}{m/s^2}. (b) \qty{9.796(25)}{m/s^2}. (c) \qty{9.805(25)}{m/s^2}. (d) \qty{9.84(14)}{m/s^2}, limited by the release angle.
:::

::: solution exr:ser-lab-g
(a) $g = 4\pi^2L/T^2 = 4\pi^2 \times 0.900/1.9081^2\ \mathrm{m/s^2} = \qty{9.759}{m/s^2}$, 0.5 percent below the value of the simulation. (b) At $10^\circ$, $\theta_0^2/16 = 0.0019$, so $T_0 = 1.9081/1.0019 = \qty{1.9045}{s}$, and $g = \qty{9.796}{m/s^2}$. The relative uncertainty is $\sqrt{(2 \times 0.0012/1.908)^2 + (0.002/0.900)^2} = 0.0026$, or \qty{0.025}{m/s^2}, mostly from $L$. (c) The fit of @sec:ser-pendulum-lab gives $T_0 = \qty{1.9036(11)}{s}$ and $g = \qty{9.805(25)}{m/s^2}$. It uses three amplitudes and checks the slope $1/16$ at the same time. (d) $T_0 = 2.1619/1.1375 = \qty{1.9006}{s}$, and $g = \qty{9.836}{m/s^2}$. An error of $2^\circ$ in the release angle changes the period at $80^\circ$ by \qty{0.015}{s}, or 0.7 percent, which is 1.4 percent of $g$: $g = \qty{9.84(14)}{m/s^2}$. A large amplitude gives a poor $g$, even with the exact formula, because the period depends strongly on an angle that is hard to read.
:::

::: answer exr:ser-wgs84
(a) \qty{9.7803253}{m/s^2}, \qty{9.7869780}{m/s^2}, \qty{9.8061978}{m/s^2} and \qty{9.8321849}{m/s^2}. (c) $-3.8$, $-57.1$ and \qty{-228.8}{µm/s^2} at $21.03^\circ$, $45^\circ$ and $90^\circ$. (d) The term is $(3e^4/8 + ke^2/2)\,s^2$, with the coefficient $2.327 \times 10^{-5}$; near the poles a gravimeter needs the third order.
:::

::: solution exr:ser-wgs84
(a) At the pole $s = 1$, and $\gamma = \gamma_e(1 + k)/\sqrt{1 - e^2} = \qty{9.8321849}{m/s^2}$, the value $\gamma_p$ of the standard [@nima2000]. (b) The binomial series gives $(1 - e^2 s)^{-1/2} = 1 + \tfrac12 e^2 s + \tfrac38 e^4 s^2 + \dots$. Multiply by $1 + ks$ and keep the first order: $1 + (k + e^2/2)s$, with $k + e^2/2 = 0.0052790426$. (c) The series to first order is too low by \qty{3.8}{µm/s^2} at Hanoi, \qty{14.2}{µm/s^2} at $30^\circ$, \qty{57.1}{µm/s^2} at $45^\circ$, \qty{128.6}{µm/s^2} at $60^\circ$ and \qty{228.8}{µm/s^2} at the pole. Even at the pole this is only 23 parts in $10^6$ of $g$, but a gravimeter sees it. (d) The term in $s^2$ collects $\tfrac38 e^4$ and $k \cdot \tfrac12 e^2$: the coefficient is $2.327 \times 10^{-5}$. With it the error is \qty{0.003}{µm/s^2} at Hanoi, \qty{0.16}{µm/s^2} at $45^\circ$ and \qty{1.2}{µm/s^2} at the pole. At low latitudes the second order is good enough for a gravimeter of \qty{0.1}{µm/s^2}; near the poles it needs the third order, which is good to \qty{0.007}{µm/s^2}. The closed formula avoids the question, which is why the standard uses it.
:::

::: answer exr:ser-large-amplitude
(c) 1.7357, 2.4351 and 3.90100, against 1.7622, 2.4394 and 3.90107. (d) \qty{7.83}{s}.
:::

::: hint exr:ser-large-amplitude
In (b), write $\varphi = \pi/2 - \psi$, so that the integrand is $1/\sqrt{\sin^2\psi + \kappa'^2\cos^2\psi}$. Split the integral at a small angle $\psi = a$ with $\kappa' \ll a \ll 1$. Below $a$, use $\sin\psi \approx \psi$ and $\cos\psi \approx 1$; above $a$, drop $\kappa'$.
:::

::: solution exr:ser-large-amplitude
(a) With $\cos\theta = 1 - 2\sin^2(\theta/2)$, $\cos\theta - \cos\theta_0 = 2(\kappa^2 - \sin^2(\theta/2)) = 2\kappa^2\cos^2\varphi$. The derivative of $\sin(\theta/2) = \kappa\sin\varphi$ gives $\tfrac12\cos(\theta/2)\,\mathrm{d}\theta = \kappa\cos\varphi\,\mathrm{d}\varphi$, and $\cos(\theta/2) = \sqrt{1 - \kappa^2\sin^2\varphi}$. So $\mathrm{d}\theta/\sqrt{\cos\theta - \cos\theta_0} = 2\kappa\cos\varphi\,\mathrm{d}\varphi/\left(\sqrt{2}\,\kappa\cos\varphi\sqrt{1 - \kappa^2\sin^2\varphi}\right) = \sqrt{2}\,\mathrm{d}\varphi/\sqrt{1 - \kappa^2\sin^2\varphi}$. With $4\sqrt{L/(2g)} \times \sqrt{2} = 4\sqrt{L/g} = 2T_0/\pi$, this is @eq:ser-period-integral. (b) With $\kappa^2 = 1 - \kappa'^2$, $1 - \kappa^2\sin^2\varphi = \cos^2\varphi + \kappa'^2\sin^2\varphi = \sin^2\psi + \kappa'^2\cos^2\psi$. Below $a$ the integral is $\int_0^a \mathrm{d}\psi/\sqrt{\psi^2 + \kappa'^2} = \operatorname{arsinh}(a/\kappa') \approx \ln(2a/\kappa')$. Above $a$ it is $\int_a^{\pi/2} \mathrm{d}\psi/\sin\psi = -\ln\tan(a/2) \approx \ln(2/a)$. The sum is $\ln(4/\kappa')$, and $a$ drops out. Near $180^\circ$, $\kappa' = \cos(\theta_0/2) = \sin((\pi - \theta_0)/2) \approx (\pi - \theta_0)/2$, which gives the second form. (c) The logarithm gives 1.7357 at $150^\circ$, 1.5 percent low, 2.4351 at $170^\circ$, 0.17 percent low, and 3.90100 at $179^\circ$, right to 2 parts in $10^5$. It is a series in the small parameter $\pi - \theta_0$, and it improves toward $180^\circ$, where the series in $\theta_0$ fails. (d) $T_0 = \qty{2.006}{s}$ and $T/T_0 = 3.901$, so $T = \qty{7.83}{s}$. The pendulum spends most of that time near the top, where it moves slowly.
:::

::: answer exr:ser-quartic-well
(b) The integral is 1.311, so $T = 3.708\sqrt{m/c}/A$. (c) $T \propto 1/A$: a larger swing takes less time.
:::

::: hint exr:ser-quartic-well
In (b), put $x = Au$, and then $u = \sin\psi$. The integrand becomes $1/\sqrt{1 + \sin^2\psi}$, which is smooth.
:::

::: solution exr:ser-quartic-well
(a) $U''(0) = 12cx^2 = 0$ at $x = 0$: the bottom of the well is flat, there is no parabola, and @eq:ser-omega gives $\omega = 0$. The motion is not simple harmonic at any amplitude. (b) Energy gives $\tfrac12 mv^2 + cx^4 = cA^4$, so $v = \sqrt{2c(A^4 - x^4)/m}$. A quarter period is $\int_0^A \mathrm{d}x/v$. With $x = Au$ this is $\frac{1}{A}\sqrt{\frac{m}{2c}}\int_0^1 \mathrm{d}u/\sqrt{1 - u^4}$, and four quarters give the formula. With $u = \sin\psi$, $1 - u^4 = \cos^2\psi\,(1 + \sin^2\psi)$, and the integral is $\int_0^{\pi/2} \mathrm{d}\psi/\sqrt{1 + \sin^2\psi}$. Four points of the midpoint rule give 1.31103. So $T = 4 \times 1.3110/\sqrt{2}\ \sqrt{m/c}/A = 3.708\sqrt{m/c}/A$. (c) $c$ is an energy over a length to the fourth power, in $\mathrm{kg\,m^{-2}\,s^{-2}}$. The only time made of $m$, $c$ and $A$ is $\sqrt{m/c}/A$, so $T \propto 1/A$ without the integral. A larger swing takes less time, because the force $4cx^3$ grows faster than the distance: far out, the spring is much stiffer. A slack string, a pendulum and a spring show three different laws, all from the shape of the well.
:::
