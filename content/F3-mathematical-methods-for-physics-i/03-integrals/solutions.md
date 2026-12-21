---
title: Solutions
---

## Check yourself

::: answer chk:itg-ready
1. $3x^2$, $2\cos 2x$, $-3e^{-3x}$ and $1/x$.
2. $\tfrac12(\qty{0.10}{m})(\qty{20}{N}) = \qty{1.0}{N\,m}$, which is \qty{1.0}{J}. The area of a graph has the unit of its height times the unit of its base.
3. $W = (\qty{12}{N})(\qty{0.50}{m}) = \qty{6.0}{J}$.
4. $F = kx = (\qty{200}{N/m})(\qty{0.050}{m}) = \qty{10}{N}$.
5. $\qty{2.0}{kg}/\qty{0.50}{m} = \qty{4.0}{kg/m}$. The centre of mass is in the middle, \qty{0.25}{m} from each end.
:::

::: answer chk:itg-sums
1. The speeds at the left edges are 0, 2, 4, 6 and \qty{8}{m/s}, so the sum is $(\qty{20}{m/s})(\qty{1.0}{s}) = \qty{20}{m}$. Exactly, $\int_0^5 2t\,\mathrm{d}t = \qty{25}{m}$. The speed grows, so the left edges give too little.
2. $\int_0^\pi \sin x\,\mathrm{d}x = \bigl[-\cos x\bigr]_0^\pi = 2$, and $\int_0^{2\pi} \sin x\,\mathrm{d}x = 0$. From $\pi$ to $2\pi$ the sine is negative, and its area with a sign, $-2$, cancels the first half.
3. $W = \bigl[3.0x + \tfrac43 x^3\bigr]_0^{1.5} = 4.5 + 4.5 = \qty{9.0}{J}$, and the mean force is $\qty{9.0}{J}/\qty{1.5}{m} = \qty{6.0}{N}$.
:::

::: answer chk:itg-elements
1. $I = \int_0^L x^2 (M/L)\,\mathrm{d}x = \tfrac13 ML^2$, four times the value about the middle. The mass is farther from the axis on average.
2. $M = \int_0^1 2.0x\,\mathrm{d}x = \qty{1.0}{kg}$ and $\int_0^1 2.0x^2\,\mathrm{d}x = \qty{0.667}{kg\,m}$, so $x_\text{cm} = \qty{0.667}{m}$ from the light end.
3. The centre of mass is $\tfrac34 h$ from the apex, so $\tfrac14 h = \qty{3.0}{cm}$ above the base.
:::

::: answer chk:itg-techniques
1. With $u = x^2$, the integral is $\tfrac12\int_0^1 e^{-u}\,\mathrm{d}u = \tfrac12(1 - e^{-1}) = 0.3161$.
2. Take $u = x$, which becomes 1 under the derivative, and $\mathrm{d}v = \sin x\,\mathrm{d}x$, with $v = -\cos x$. Then $\int_0^\pi x\sin x\,\mathrm{d}x = \bigl[-x\cos x\bigr]_0^\pi + \int_0^\pi \cos x\,\mathrm{d}x = \pi + 0 = \pi$. The other choice, $u = \sin x$, gives $x^2/2$ in the new integral, which is harder.
3. $\frac{\mathrm{d}}{\mathrm{d}x}(x\ln x - x) = \ln x + x \cdot \frac1x - 1 = \ln x$.
:::

::: answer chk:itg-improper
1. $\int_0^\infty e^{-t/\tau}\,\mathrm{d}t = \tau$. The integrand is the fraction of the nuclei still there at the time $t$. Each nucleus adds its own life to the integral, so the integral is the sum of the lives divided by $N_0$: the mean life, $\tau$, as in @ex:itg-mean-life.
2. $\int_1^\infty x^{-3}\,\mathrm{d}x = 1/(3 - 1) = \tfrac12$. The second integral diverges, because $p = 0.9 \le 1$.
3. $W = GMm\bigl(1/R - 1/(2R)\bigr) = GMm/(2R) = \qty{3.128e7}{J}$, half of the work to escape.
:::

::: answer chk:itg-gaussian
1. With $a = \tfrac12$ in @eq:itg-gauss-a, $\sqrt{2\pi} = 2.5066$. With $a = 4$, the whole axis gives $\sqrt{\pi}/2$, and half of it is $\sqrt{\pi}/4 = 0.4431$.
2. A reading more than one standard deviation too high lies in one tail beyond $1\sigma$: $(1 - 0.6827)/2 = 0.1587$, or about 16 percent.
3. $v_\text{p}$ grows as $\sqrt{T}$, so by a factor of 2. At one temperature $v_\text{p}$ goes as $1/\sqrt{m}$, so $\mathrm{H_2}$ is faster, by $\sqrt{28.0134/2.01588} = 3.73$.
:::

::: answer chk:itg-numerical
1. $T = 0.5\bigl(\tfrac12 \times 0 + 0.25 + \tfrac12 \times 1\bigr) = 0.375$, too large by 0.042. $S = \tfrac{0.5}{3}(0 + 4 \times 0.25 + 1) = 0.3333$, the exact $\tfrac13$. Simpson's rule fits a parabola through three points of the curve, and the curve $x^2$ is that parabola.
2. The error goes as $h^2$, so a hundred times less error needs a step ten times smaller: 0.01.
3. $T = \qty{10}{s} \times (0 + 12 + 20 + 24 + 12.5)\ \mathrm{m/s} = \qty{685}{m}$. $S = \tfrac{10}{3}\ \mathrm{s} \times (0 + 48 + 40 + 96 + 25)\ \mathrm{m/s} = \qty{696.7}{m}$.
:::

## Totals and elements

::: answer exr:itg-predict-check
(b) (A) \qty{1.333}{J}, (B) \qty{1.000}{J} and (C) \qty{0.667}{J}.
:::

::: solution exr:itg-predict-check
(a) At $x = 0$ all three are zero, and at $x = x_1$ all three are $F_1$. (b) For (A), put $s = 1 - x/x_1$, so $\mathrm{d}x = -x_1\,\mathrm{d}s$ and $s$ runs from 1 to 0: $W_A = F_1 x_1 \int_0^1 (1 - s^2)\,\mathrm{d}s = \tfrac23 F_1 x_1 = \qty{1.333}{J}$. For (B), $W_B = \tfrac12 F_1 x_1 = \qty{1.000}{J}$, and for (C), $W_C = F_1 x_1 \int_0^1 s^2\,\mathrm{d}s = \tfrac13 F_1 x_1 = \qty{0.667}{J}$. The force that grows fast at first takes twice the work of the one that grows slowly. None of them takes the \qty{2.0}{J} of the student. (c) $W_A + W_C = F_1 x_1 = \qty{2.0}{J}$. The curve (A) is the curve (C) turned by $180^\circ$ about the centre of the rectangle of the height $F_1$ and the width $x_1$: $F_A(x) = F_1 - F_C(x_1 - x)$. So the area under (A) equals the area above (C), and the two fill the rectangle.
:::

::: answer exr:itg-strips-curve
Left sum \qty{0.4375}{J}, right sum \qty{0.9375}{J}, exact \qty{0.6667}{J}. The mean of the sums, \qty{0.6875}{J}, is \qty{0.0208}{J} too large.
:::

::: solution exr:itg-strips-curve
With $\Delta x = \qty{0.025}{m}$, the forces at the left edges are $F_1(0, \tfrac1{16}, \tfrac4{16}, \tfrac9{16})$, which add to $\tfrac{14}{16}F_1 = \qty{17.5}{N}$; times $\Delta x$ this is \qty{0.4375}{J}. The right edges give $\tfrac{30}{16}F_1 = \qty{37.5}{N}$ and \qty{0.9375}{J}. The force grows, so the exact \qty{0.6667}{J} lies between. The mean of the two sums is the trapezoid rule of @sec:itg-numerical. The curve bends up, so each chord lies above it, and the mean is too large. @eq:itg-rule-errors with $f'' = 2F_1/x_1^2 = \qty{4000}{N/m^2}$ gives the error $(\qty{0.10}{m})(\qty{0.025}{m})^2(\qty{4000}{N/m^2})/12 = \qty{0.0208}{J}$, exactly the error found, because $f''$ is constant.
:::

::: answer exr:itg-bat
(a) \qty{0.420}{kg}. (b) \qty{0.504}{m}, that is $0.600L$. (c) \qty{0.1304}{kg\,m^2}.
:::

::: solution exr:itg-bat
(a) $M = \int_0^L \bigl(0.30 + 0.60x^2/L^2\bigr)\mathrm{d}x = 0.30L + 0.20L = 0.50L = \qty{0.420}{kg}$. (b) $\int_0^L x\lambda\,\mathrm{d}x = 0.15L^2 + 0.15L^2 = 0.30L^2 = \qty{0.21168}{kg\,m}$, so $x_\text{cm} = 0.30L^2/(0.50L) = 0.600L = \qty{0.504}{m}$ from the end of the handle. (c) $I = \int_0^L x^2\lambda\,\mathrm{d}x = 0.10L^3 + 0.12L^3 = 0.22L^3 = 0.22 \times (\qty{0.84}{m})^3\ \mathrm{kg/m} = \qty{0.1304}{kg\,m^2}$. A uniform rod of the same mass and length has $\tfrac13 ML^2 = \qty{0.0988}{kg\,m^2}$. The bat has more, because its mass sits toward the far end.
:::

::: answer exr:itg-hemisphere
(a) $r = \sqrt{R^2 - z^2}$ and $\mathrm{d}m = \rho\pi(R^2 - z^2)\,\mathrm{d}z$. (b) $z_\text{cm} = \tfrac38 R$. (c) The cone, at $\tfrac14$ of its height.
:::

::: solution exr:itg-hemisphere
(a) The disc at the height $z$ is a slice of the ball, with the radius $r = \sqrt{R^2 - z^2}$ by Pythagoras, so $\mathrm{d}m = \rho\pi(R^2 - z^2)\,\mathrm{d}z$, for $z$ from 0 to $R$. (b) $M = \rho\pi(R^3 - R^3/3) = \tfrac23\rho\pi R^3$, half the mass of a ball. $\int z\,\mathrm{d}m = \rho\pi(R^4/2 - R^4/4) = \tfrac14\rho\pi R^4$. The quotient is $z_\text{cm} = \tfrac38 R = 0.375R$. (c) The cone on its base has its centre of mass at $\tfrac14 h$, lower as a fraction of the height. The area of a slice of the cone falls as $(1 - z/h)^2$, fast from the start. The slices of the hemisphere stay almost as wide as the base for the first part of the height, since $R^2 - z^2$ changes slowly near $z = 0$.
:::

::: answer exr:itg-discharge
(a) \qty{0.865}{mC}. (b) \qty{1.0}{mC}. (c) 13.5 percent.
:::

::: solution exr:itg-discharge
The element is $\mathrm{d}q = I\,\mathrm{d}t$. (a) $q = \int_0^{1.0} I_0 e^{-t/\tau}\,\mathrm{d}t = I_0\tau\bigl(1 - e^{-2}\bigr) = (\qty{1.0}{mC})(0.8647) = \qty{0.865}{mC}$, with $I_0\tau = (\qty{2.0e-3}{A})(\qty{0.50}{s}) = \qty{1.0e-3}{C}$. (b) As the upper limit grows, $e^{-T/\tau}$ tends to zero, and the total is $I_0\tau = \qty{1.0}{mC}$, the charge that was on the capacitor. (c) $e^{-2} = 0.135$: 13.5 percent is still there.
:::

## Methods and improper integrals

::: answer exr:itg-mean-power
(a) $\tfrac12$. (b) \qty{20}{W}. (c) $I_0/\sqrt{2} = \qty{1.41}{A}$.
:::

::: solution exr:itg-mean-power
(a) Put $u = \omega t$. Over one period $u$ runs from 0 to $2\pi$, and the table gives $\int_0^{2\pi}\sin^2 u\,\mathrm{d}u = \bigl[u/2 - \sin(2u)/4\bigr]_0^{2\pi} = \pi$. The mean over the width $2\pi$ is $\tfrac12$. (b) The power is $I^2 R = I_0^2 R\sin^2(\omega t)$, with the mean $\tfrac12 I_0^2 R = \tfrac12(\qty{2.0}{A})^2(\qty{10}{\ohm}) = \qty{20}{W}$. (c) A steady current $I$ gives $I^2 R$, so $I = I_0/\sqrt{2} = \qty{1.41}{A}$, the root mean square current.
:::

::: answer exr:itg-second-moment
The mean of $t^2$ is $2\tau^2$, and the standard deviation is $\tau$. A life of $3\tau$ or more comes to 5.0 percent of the nuclei, one in 20.
:::

::: solution exr:itg-second-moment
Take $u = t^2$ and $\mathrm{d}v = e^{-t/\tau}\,\mathrm{d}t/\tau$, with $v = -e^{-t/\tau}$. The term $uv$ is zero at both ends, so the integral is $\int_0^\infty 2t\,e^{-t/\tau}\,\mathrm{d}t = 2\tau\int_0^\infty (t/\tau)\,e^{-t/\tau}\,\mathrm{d}t = 2\tau \cdot \tau = 2\tau^2$, with the mean life of @ex:itg-mean-life for the last integral. The variance is the mean of $t^2$ minus the square of the mean, $2\tau^2 - \tau^2 = \tau^2$, so the standard deviation is $\tau$, as large as the mean. The fraction of the nuclei that live longer than $3\tau$ is $e^{-3} = 0.050$. For a normal distribution, a value two standard deviations above the mean would be rare, at 2.3 percent; the long tail of the exponential makes it common.
:::

::: answer exr:itg-moon-escape
(a) \qty{2376}{m/s}. (b) \qty{1832}{m/s}.
:::

::: solution exr:itg-moon-escape
(a) $v_\text{esc} = \sqrt{2GM/R} = \sqrt{2 \times \qty{4.9028e12}{m^3/s^2}/\qty{1.7374e6}{m}} = \sqrt{\qty{5.6438e6}{m^2/s^2}} = \qty{2376}{m/s}$, about a fifth of the speed for the Earth. (b) The probe loses the kinetic energy $GMm/R = \tfrac12 m v_\text{esc}^2$ on the way out, by @eq:itg-escape-work. So $\tfrac12 v_\infty^2 = \tfrac12 v^2 - \tfrac12 v_\text{esc}^2$, and $v_\infty = \sqrt{(\qty{3000}{m/s})^2 - \qty{5.6438e6}{m^2/s^2}} = \sqrt{\qty{3.3562e6}{m^2/s^2}} = \qty{1832}{m/s}$.
:::

::: answer exr:itg-sheet
(b) $E = \sigma/(2\varepsilon_0)$. (c) \qty{5.65e4}{N/C}.
:::

::: solution exr:itg-sheet
(a) The strip at $x$ is at the distance $r = \sqrt{x^2 + d^2}$ from the point. By @eq:itg-line-field, its field has the size $\sigma\,\mathrm{d}x/(2\pi\varepsilon_0 r)$, along the line from the strip to the point. The part along the sheet cancels with that of the strip at $-x$, and the part at a right angle to the sheet is the size times $d/r$: $\sigma d\,\mathrm{d}x/\bigl(2\pi\varepsilon_0(x^2 + d^2)\bigr)$. (b) By the table, $\int_{-\infty}^{\infty} \mathrm{d}x/(x^2 + d^2) = \bigl[\arctan(x/d)/d\bigr]_{-\infty}^{\infty} = \pi/d$. So $E = (\sigma d/(2\pi\varepsilon_0))(\pi/d) = \sigma/(2\varepsilon_0)$. The distance cancels: a farther point sees more of the sheet at a given angle, and this makes up for the distance. (c) $E = \qty{1.0e-6}{C/m^2}/(2 \times \const{epsilon_0}) = \qty{5.65e4}{N/C}$.
:::

::: answer exr:itg-wire-potential
\qty{206.9}{V}. The point at \qty{1.0}{cm} has the higher potential.
:::

::: solution exr:itg-wire-potential
$\lambda/(2\pi\varepsilon_0) = \qty{5.0e-9}{C/m}/(2\pi \times \const{epsilon_0}) = \qty{89.876}{V}$, and $\ln(10/1.0) = 2.3026$, so $V(\qty{1.0}{cm}) - V(\qty{10}{cm}) = \qty{206.9}{V}$. It is positive: the field of a positive wire points away from it, and the potential falls along the field. The answer depends on the ratio of the distances and not on how far the wire goes on.
:::

::: answer exr:itg-rod-gravity
(a) $F = GmM/\bigl(d(d + L)\bigr)$. (c) $GmM/(2d^2)$ against $GmM/(2.25d^2)$: the rod pulls 12.5 percent harder.
:::

::: solution exr:itg-rod-gravity
(a) The element has the mass $(M/L)\,\mathrm{d}x$ at the distance $x$, and pulls the body towards it, along the axis, with $Gm(M/L)\,\mathrm{d}x/x^2$. All the elements pull the same way, so the pulls add: $F = (GmM/L)\int_d^{d+L} \mathrm{d}x/x^2 = (GmM/L)\bigl(1/d - 1/(d + L)\bigr) = GmM/\bigl(d(d + L)\bigr)$. (b) When $d$ is much larger than $L$, $d + L$ is close to $d$, and $F$ tends to $GmM/d^2$, the pull of a point mass. (c) For $L = d$, $F = GmM/(2d^2) = 0.500\,GmM/d^2$. A point mass at the centre, $1.5d$ away, pulls with $GmM/(2.25d^2) = 0.444\,GmM/d^2$. The rod pulls harder by the factor $2.25/2 = 1.125$. The pull $1/x^2$ bends upward, so the near half of the rod gains more, against the centre, than the far half loses.
:::

::: answer exr:itg-gas-work
(a) $W = p_1 V_1 \ln 2 = \qty{70.2}{J}$.
:::

::: solution exr:itg-gas-work
(a) With $p = p_1 V_1/V$, $W = p_1 V_1\int_{V_1}^{2V_1} \mathrm{d}V/V = p_1 V_1 \ln 2$. Here $p_1 V_1 = \const{atm} \times \qty{1.00e-3}{m^3} = \qty{101.325}{J}$, so $W = \qty{101.325}{J} \times 0.6931 = \qty{70.2}{J}$. (b) The pressure falls as the gas expands, to $p_1/2$ at the end. The product $p_1(V_2 - V_1) = \qty{101.3}{J}$ uses the starting pressure over the whole expansion, as if the force did not change.
:::

## The Gaussian and the computer

::: answer exr:itg-resistors
18.2 percent fall outside. The standard deviation must be \qty{0.67}{\ohm} or less.
:::

::: solution exr:itg-resistors
The range on the box is $\qty{100}{\ohm} \pm \qty{2.0}{\ohm}$, that is $\pm k\sigma$ with $k = 2.0/1.5 = 1.333$. By @eq:itg-erf, the fraction inside is $\operatorname{erf}(1.333/\sqrt{2}) = \operatorname{erf}(0.9428) = 0.8176$, so $0.1824$, or 18.2 percent, fall outside. For 99.73 percent inside, \qty{2.0}{\ohm} must be three standard deviations: $\sigma = \qty{0.67}{\ohm}$.
:::

::: answer exr:itg-helium
\qty{1116.4}{m/s}, 2.646 times the speed of nitrogen.
:::

::: solution exr:itg-helium
$m = 4.002602 \times \const{m_u} = \qty{6.64648e-27}{kg}$, and $v_\text{p} = \sqrt{2 \times \const{k_B} \times \qty{300}{K}/\qty{6.64648e-27}{kg}} = \qty{1116.4}{m/s}$. The speed goes as $1/\sqrt{m}$, so the ratio is $\sqrt{28.0134/4.002602} = 2.6455$, and $2.6455 \times \qty{422.0}{m/s} = \qty{1116.4}{m/s}$.
:::

::: answer exr:itg-mean-deviation
(b) $\sigma\sqrt{2/\pi} = 0.798\sigma$. (c) $\sigma = \qty{0.050}{s}$.
:::

::: solution exr:itg-mean-deviation
(a) $p(x)$ is the same at $\mu + y$ and at $\mu - y$, and so is $\lvert x - \mu \rvert$, so the mean is $2\int_\mu^\infty (x - \mu)\,p(x)\,\mathrm{d}x$. (b) With $u = (x - \mu)^2$, $\mathrm{d}u = 2(x - \mu)\,\mathrm{d}x$, and $u$ runs from 0 to infinity. The mean becomes $\frac{1}{\sigma\sqrt{2\pi}}\int_0^\infty e^{-u/(2\sigma^2)}\,\mathrm{d}u = \frac{2\sigma^2}{\sigma\sqrt{2\pi}} = \sigma\sqrt{2/\pi}$. (c) $\sigma = \qty{0.040}{s}/0.798 = \qty{0.050}{s}$. The mean distance is smaller than $\sigma$, because the standard deviation squares the distances, and the squares give the far readings more weight.
:::

::: answer exr:itg-rope
0.135 percent, about 1 in 740.
:::

::: solution exr:itg-rope
A rope breaks if its breaking load is below \qty{9.6}{kN}, which is $(12.0 - 9.6)/0.80 = 3.0$ standard deviations below the mean. The area outside $\pm 3\sigma$ is $1 - \operatorname{erf}(3/\sqrt{2}) = 1 - 0.99730 = 0.00270$, split equally between the two tails. Only the low tail breaks, so the fraction is $0.00135$, about 1 in 740. The ropes of the high tail are stronger than the mean, and the fall does not break them.
:::

::: answer exr:itg-air-half
\qty{5.50}{km}.
:::

::: solution exr:itg-air-half
Half the pressure at sea level is $\const{atm}/2 = \qty{50662.5}{Pa}$. Between the two rows, $z = \qty{5}{km} + \qty{1}{km} \times (54048.3 - 50662.5)/(54048.3 - 47217.6) = \qty{5}{km} + \qty{1}{km} \times 0.4957 = \qty{5.50}{km}$. @fig:itg-air-column b gives half of the mass below \qty{5.5}{km} from the integral of the density, so the two ways agree. The pressure falls by about 13 percent per kilometre here, so the straight line between the rows is a good guide.
:::

::: answer exr:itg-pendulum
(b) $K = 1.84124$ with 2 strips and $1.85378$ with 4 strips. (c) The period is 18.0 percent longer.
:::

::: hint exr:itg-pendulum
For (a), let $k$ tend to zero. For (b), the integrand at $\varphi = 0$, $\pi/8$, $\pi/4$, $3\pi/8$ and $\pi/2$ is 1, 1.03875, 1.15470, 1.32080 and 1.41421; Simpson's error falls by a factor of 16 when the step halves. For (c), compare $K$ with its value for a small swing.
:::

::: solution exr:itg-pendulum
(a) For a small amplitude, $k = \sin(\theta_0/2) \to 0$, the integrand tends to 1, $K \to \pi/2$ and $T \to 4\sqrt{L/g}\,\pi/2 = 2\pi\sqrt{L/g}$, the period of school physics. (b) With $k^2 = \sin^2 45^\circ = \tfrac12$, the integrand is $1/\sqrt{1 - \tfrac12\sin^2\varphi}$. With 2 strips, $h = \pi/4$ and the values 1, 1.1547005 and 1.4142136, so $K \approx (\pi/12)(1 + 4.6188022 + 1.4142136) = 1.8412392$. With 4 strips, $h = \pi/8$, and $K \approx (\pi/24)(1 + 4.1550135 + 2.3094011 + 5.2832124 + 1.4142136) = 1.8537806$. The error of Simpson's rule falls by 16 when the step halves, so the error of the second result is about $(1.8537806 - 1.8412392)/15 = 0.0008$; $K$ lies near 1.854, and a program gives 1.8540747, so the true error is $-0.0003$. The estimate is a little pessimistic, because 2 strips are too few for the powers of $h$ to hold. (c) $T/T_0 = K/(\pi/2) = 1.8540747/1.5707963 = 1.1803$: the period is 18.0 percent longer than for a small swing. The pendulum moves slowly near the top of a large swing, where the integrand is largest.
:::

## Problems with data and more steps

::: answer exr:itg-braking
(a) \qty{17.55}{m}. (b) \qty{17.57}{m}. (c) \qty{16.0}{m}.
:::

::: solution exr:itg-braking
The distance is $\int v\,\mathrm{d}t$, with the step $h = \qty{0.5}{s}$ and 8 strips. (a) By @eq:itg-trapezoid, $(\qty{0.5}{s})(4.0 + 7.3 + 6.5 + 5.6 + 4.6 + 3.5 + 2.4 + 1.2 + 0)\ \mathrm{m/s} = (\qty{0.5}{s})(\qty{35.1}{m/s}) = \qty{17.55}{m}$. (b) By @eq:itg-simpson, $(\qty{0.5}{s}/3)\bigl(8.0 + 4 \times 17.6 + 2 \times 13.5 + 0\bigr)\ \mathrm{m/s} = \qty{17.57}{m}$, where 17.6 is the sum of the odd readings and 13.5 of the inner even ones. The two rules agree to \qty{0.02}{m}, so the step is short enough. (c) A steady deceleration has the mean speed \qty{4.0}{m/s} over \qty{4.0}{s}, so \qty{16.0}{m}. Every reading between the first and the last lies above the straight line of @fig:itg-exr-braking, at \qty{7.3}{m/s} against \qty{7.0}{m/s} after \qty{0.5}{s}, for example. The cyclist braked gently at first and harder at the end, and the extra area is the extra \qty{1.6}{m}.
:::

::: answer exr:itg-lab-heat
(a) 78.9 percent. (b) \qty{0.038}{K}. (c) \qty{0.76}{K}, enough to feel.
:::

::: solution exr:itg-lab-heat
(a) $W_\text{out}/W_\text{in} = \qty{1.3597}{J}/\qty{1.7226}{J} = 0.789$. (b) $\Delta T = \qty{0.3630}{J}/\bigl((\qty{0.0050}{kg})(\qty{1900}{J/(kg K)})\bigr) = \qty{0.3630}{J}/(\qty{9.5}{J/K}) = \qty{0.038}{K}$. (c) Twenty cycles give $20 \times \qty{0.0382}{K} = \qty{0.76}{K}$, above the \qty{0.5}{K} you can feel, if the cycles are quick enough that little heat leaves.
:::

::: answer exr:itg-lab-uncertainty
(a) The top reading. (b) \qty{0.0091}{J}. (c) \qty{0.016}{J}: no gain.
:::

::: solution exr:itg-lab-uncertainty
(a) The top reading enters with the weight $F_8 - h/2 = \qty{14.715}{N}$, the others with \qty{1.962}{N} or less, because it fixes the rectangle $F_8 x_8$ from which the area to the force axis is taken away. (b) $\sigma_W = (\qty{0.001}{m})\sqrt{(14.715 \times 0.5)^2 + 7 \times 1.962^2 + 0.981^2}\ \mathrm{N} = (\qty{0.001}{m})\sqrt{54.13 + 26.95 + 0.96}\ \mathrm{N} = \qty{0.0091}{J}$. (c) With $h = \qty{0.981}{N}$ the top weight is $15.696 - 0.4905 = \qty{15.2055}{N}$, the 15 inner weights are \qty{0.981}{N}, and $\sigma_W = (\qty{0.001}{m})\sqrt{231.21 + 15 \times 0.962 + 0.24}\ \mathrm{N} = \qty{0.016}{J}$, the same as before. The better top reading helps. The finer steps reduce the error of the rule instead, which @sec:itg-rubber-band-lab found already smaller than the error of the readings.
:::

::: answer exr:itg-richardson
(a) $T_2 = 1.57080$ and $T_4 = 1.89612$, with the errors $-0.42920$ and $-0.10388$, a ratio of 4.13. (b) $(4T_4 - T_2)/3 = 2.00456$.
:::

::: solution exr:itg-richardson
(a) With $h = \pi/2$, $T_2 = (\pi/2)(0 + 1 + 0) = 1.57080$. With $h = \pi/4$, $T_4 = (\pi/4)(0.70711 + 1 + 0.70711) = 1.89612$. The errors are $-0.42920$ and $-0.10388$, and their ratio is 4.13, close to 4: halving the step divides the error by about 4. (b) If $T_2 \approx I + 4Ch^2$ and $T_4 \approx I + Ch^2$, then $4T_4 - T_2 \approx 3I$, so $I \approx (4T_4 - T_2)/3 = (7.58448 - 1.57080)/3 = 2.00456$. The error, 0.0046, is 23 times smaller than that of $T_4$, from the same five values of the function. (c) With the step $h$ of $T_4$, $T_4 = h(\tfrac12 f_0 + f_1 + f_2 + f_3 + \tfrac12 f_4)$ and $T_2 = 2h(\tfrac12 f_0 + f_2 + \tfrac12 f_4)$. Then $4T_4 - T_2 = h(f_0 + 4f_1 + 2f_2 + 4f_3 + f_4)$, and dividing by 3 gives @eq:itg-simpson with 4 strips.
:::

::: answer exr:itg-monte-carlo
(a) $4\sqrt{p(1 - p)/N} = 1.642/\sqrt{N}$, with $p = \pi/4$. (b) $2.7 \times 10^6$ points. (c) 13 strips.
:::

::: hint exr:itg-monte-carlo
Each point falls inside with the chance $p = \pi/4$, on its own. The number of points inside then has the mean $Np$ and the variance $Np(1 - p)$. For (c), solve $1/(6n^2) = 0.001$ for $n$, and round up.
:::

::: solution exr:itg-monte-carlo
(a) The estimate is $4K/N$, where $K$ is the number of points inside. Its standard deviation is $(4/N)\sqrt{Np(1 - p)} = 4\sqrt{p(1 - p)/N}$. With $p = 0.785398$, $p(1 - p) = 0.168548$, and the standard deviation is $1.642/\sqrt{N}$. For $N = 1000$ it is 0.052. (b) $N = (1.642/0.001)^2 = 2.7 \times 10^6$. (c) $n^2 \ge 1/0.006 = 166.7$, so $n \ge 12.9$, and 13 strips, with 14 values of the function, give an error of $1/(6 \times 169) = 0.00099$. Sampling needs about 200000 times more values of the function for the same accuracy. In one variable a grid wins by far. Sampling wins only with many variables, where its error still falls as $1/\sqrt{N}$ and a grid needs $n$ points along each variable.
:::
