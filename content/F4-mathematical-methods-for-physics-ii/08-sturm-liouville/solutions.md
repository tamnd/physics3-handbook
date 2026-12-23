---
title: Solutions
---

## Check yourself

::: answer chk:stl-ready
1. The product rule gives $(u'v - uv')' = u''v + u'v' - u'v' - uv'' = u''v - uv''$. Integrate both sides from $0$ to $L$.
2. The eigenvalues are $3$ and $1$, with the eigenvectors $(1, 1)$ and $(1, -1)$. Their dot product is $1 - 1 = 0$.
3. $\omega^2 = mg(L/2)/(mL^2/3) = 3g/(2L)$, so $T = 2\pi\sqrt{2L/(3g)} = \qty{1.4650}{s}$.
4. The shape obeys $X'' = -k^2 X$, and the ends allow only $X = \sin(n\pi x/L)$.
5. $c = \sqrt{\qty{4.0}{N}/\qty{1.0e-3}{kg/m}} = \qty{63.25}{m/s}$, and $f_1 = c/(2L) = \qty{31.62}{Hz}$.
:::

::: answer chk:stl-form
1. $p = F_\mathrm{T}$, $q = 0$, $w = \mu(x)$ and $\lambda = \omega^2$.
2. The frequencies go as $1/\sqrt{L}$, so the chain a quarter as long has twice the frequency: $2\times\qty{0.6701}{Hz} = \qty{1.340}{Hz}$.
3. The knot has no mass, so the sideways pulls on it, $F_\mathrm{T}X'$ from each side, must cancel. The tension is the same on both sides, so the slopes are equal.
:::

::: answer chk:stl-eigen
1. They are \qty{6.18}{cm} and \qty{32.55}{cm} above the lower end, so \qty{73.82}{cm} and \qty{47.45}{cm} below the hook.
2. Four.
3. Zero. A uniform string has sine modes, and two different sines have a zero overlap even without a weight, since the weight is then a constant.
:::

::: answer chk:stl-expansion
1. Each coefficient is the overlap of the shape with its own mode, divided by the norm of that mode. The other modes drop out by @eq:stl-orthogonality.
2. $c_2 = 1$ and every other $c_n = 0$. Then $E_1 = \int w f^2\,\mathrm{d}x - c_1^2 N_1 = N_2$, since mode 1 misses all of it.
3. The energy of mode $n$ carries the factor $\omega_n^2$, which grows as $z_n$. Mode 2 holds \qty{0.68}{\%} of the mean square, and $z_2/z_1 = 5.27$ times as much weight in the energy, so it holds \qty{3.45}{\%} of the energy.
:::

::: answer chk:stl-rayleigh
1. It is below the true $f_1 = \qty{0.6701}{Hz}$, which no trial can give. The sum has a slip, or the trial is not zero at the hook.
2. No, the slope at the lower end is free. Yes, the trial must vanish at the held end.
3. $(1 - u)^2$, with $RL = 1.667$ against $1.875$. It is steepest at the lower end and flattens toward the hook, as the first mode does.
:::

::: answer chk:stl-polynomials
1. $\lambda = 3 \times 4 = 12$, and three zeros, at $0$ and $\pm 0.7746$.
2. $H_1 H_3 = 16x^4 - 24x^2$, and $16 \times 3\sqrt{\pi}/4 - 24 \times \sqrt{\pi}/2 = 12\sqrt{\pi} - 12\sqrt{\pi} = 0$.
3. There $p = 1 - x^2 = 0$, so the bracket of @eq:stl-green vanishes for any two finite solutions. Finiteness is the whole condition.
:::

::: answer chk:stl-shooting
1. Two zeros put it above $\lambda_2 L = 7.6178$ and below $\lambda_3 L = 18.7218$.
2. Twenty, since $2^{-20} = 9.5 \times 10^{-7}$.
3. $Z = pX'$ is the sideways pull on the end. A free end has nothing to pull on it sideways, so $Z = 0$.
:::

::: answer chk:stl-chain-lab
1. $T = 708/600 = \qty{1.1800}{s}$, so $C = 1.1800/\sqrt{0.50} = \qty{1.6688}{s/m^{1/2}}$ and $g = 4\pi^2/(1.4458\,C^2) = \qty{9.805}{m/s^2}$.
2. The tension and the inertia both grow with the mass per metre, so it cancels from @eq:stl-chain.
3. At $0.1898 \times \qty{1.2}{m} = \qty{22.8}{cm}$ above the lower end.
:::

## Exercises

::: answer exr:stl-predict-check
(a) Nearer the heavy cord, \qty{15.81}{Hz}. (b) At $x = \qty{0.589}{m}$, in the heavy half: shape C. (c) It is $C_1/\sin\theta_1 = 1.061$ times the swing at the knot. (d) The heavy half has the shorter waves at the same frequency.
:::

::: solution exr:stl-predict-check
(a) A string all of light cord would ring at \qty{31.62}{Hz}, and one all of heavy cord at \qty{15.81}{Hz}. The value \qty{19.232}{Hz} is \qty{3.42}{Hz} from the heavy one and \qty{12.39}{Hz} from the light one.

(b) The sine on the heavy half is largest where $2\theta_1(L - x)/a = \pi/2$, at $L - x = \pi a/(4\theta_1) = \qty{0.411}{m}$. So the peak is at $x = \qty{0.589}{m}$, inside the heavy half, and the answer is C.

(c) The largest swing is $C_1 = \sqrt{3}/2 = 0.86603$, and at the knot the swing is $\sin\theta_1 = 0.81650$. The ratio is $1.061$.

(d) On the light half $\theta_1 = 0.955$ is less than $\pi/2$, so the sine there has not yet reached its top at the knot. On the heavy half the same frequency gives a wave twice as short, and its quarter wave of \qty{0.411}{m} fits inside the half. The mass also counts: the heavy half holds four fifths of it, so it sets most of the swing.
:::

::: answer exr:stl-chain-series
(a) $0.02045$ and $-0.02246$. (b) $1.4477$, \qty{0.13}{\%} high. (c) $1.4467$, \qty{0.06}{\%} high. (d) \qty{0.5472}{Hz}.
:::

::: solution exr:stl-chain-series
(a) At $z = 1.4$ the terms are $1$, $-1.4$, $0.49$, $-0.07622$ and $0.00667$, with the sum $0.02045$. At $z = 1.5$ they are $1$, $-1.5$, $0.5625$, $-0.09375$ and $0.00879$, with the sum $-0.02246$.

(b) The line crosses zero at $z = 1.4 + 0.1\times0.02045/(0.02045 + 0.02246) = 1.4477$, which is \qty{0.13}{\%} above $1.4458$.

(c) With the full sums, $z = 1.4 + 0.1\times0.02009/0.04306 = 1.4467$, which is \qty{0.06}{\%} high. The rest of the miss comes from the curve of $S$ between the two points, which the line ignores.

(d) $f_1 = \sqrt{g z_1/L}/(2\pi) = \sqrt{\qty{9.81}{m/s^2}\times1.4458/\qty{1.20}{m}}/(2\pi) = \qty{0.5472}{Hz}$.
:::

::: answer exr:stl-cone
(a) $(x^2X')' + (\lambda/D)\,x^2X = 0$ becomes $x\,Y'' + (\lambda/D)\,x\,Y = 0$. (b) $\lambda_n = D(n\pi/\ell)^2$, so $\tau_1 = \qty{34.938}{s}$ and $\tau_2 = \qty{8.7346}{s}$. (c) At $x = \qty{0.178}{m}$, \qty{7.8}{cm} from the thin end. (d) The weighted overlap is $\int \sin\sin\,\mathrm{d}x = 0$; the plain one is \qty{1.0604}{m^{-1}}.
:::

::: solution exr:stl-cone
(a) With $p = w = A \propto x^2$ the mode equation of @sec:stl-form is $(x^2X')' + (\lambda/D)\,x^2X = 0$. Put $X = Y/x$. Then $X' = Y'/x - Y/x^2$, so $x^2X' = xY' - Y$, and its derivative is $Y' + xY'' - Y' = xY''$. The equation becomes $x\,Y'' + (\lambda/D)\,x\,Y = 0$, and dividing by $x$ gives $Y'' + (\lambda/D)\,Y = 0$.

(b) The ends in ice water need $X = 0$, so $Y(x_0) = Y(x_1) = 0$. As on a uniform rod, $Y = \sin\bigl(n\pi(x - x_0)/\ell\bigr)$ with $\lambda_n = D(n\pi/\ell)^2$. With $\ell = \qty{0.20}{m}$, $\tau_1 = \ell^2/(\pi^2 D) = \qty{34.938}{s}$ and $\tau_2 = \tau_1/4 = \qty{8.7346}{s}$, the same as for a uniform copper rod \qty{20}{cm} long.

(c) $X' = 0$ where $\tan\bigl(k(x - x_0)\bigr) = kx$, with $k = \pi/\ell = \qty{15.708}{m^{-1}}$. The root is $x = \qty{0.178}{m}$, \qty{7.8}{cm} from the thin end and \qty{2.2}{cm} short of the middle. The factor $1/x$ makes the thin part relatively warmer.

(d) $\int x^2 X_1X_2\,\mathrm{d}x = \int_{x_0}^{x_1} \sin\bigl(\pi(x - x_0)/\ell\bigr)\sin\bigl(2\pi(x - x_0)/\ell\bigr)\,\mathrm{d}x = 0$, the overlap of two sines of Chapter 7. Without the weight, $\int X_1X_2\,\mathrm{d}x = \qty{1.0604}{m^{-1}}$, which is not zero.
:::

::: hint exr:stl-horn
Expand $(AP')'$ with the product rule and divide by $A$. The roots of $s^2 + s/\ell + (\omega/c)^2 = 0$ are complex only when $\omega/c > 1/(2\ell)$. A complex root gives a wave; two real roots give a pressure that only dies away.
:::

::: answer exr:stl-horn
(a) $p = A$, $q = 0$, $w = A$ and $\lambda = (\omega/c)^2$, as for the rod of varying section. (b) $s = -1/(2\ell) \pm \sqrt{1/(4\ell^2) - (\omega/c)^2}$. (c) A wave needs $\omega/c > 1/(2\ell)$. (d) $\ell = \qty{0.14427}{m}$ and $f_\mathrm{c} = \qty{189.2}{Hz}$.
:::

::: solution exr:stl-horn
(a) The horn equation has the form @eq:stl-form with $p = A$, $q = 0$, $w = A$ and $\lambda = (\omega/c)^2$. It is the equation of the rod of varying section, with sound in place of heat.

(b) $(AP')' = AP'' + A'P'$, and $A' = A/\ell$. Dividing by $A$ gives $P'' + P'/\ell + (\omega/c)^2 P = 0$. With $P = e^{sx}$, $s^2 + s/\ell + (\omega/c)^2 = 0$, so $s = -1/(2\ell) \pm \sqrt{1/(4\ell^2) - (\omega/c)^2}$.

(c) For $\omega/c > 1/(2\ell)$ the root is $s = -1/(2\ell) \pm \mathrm{i}\beta$, with $\beta = \sqrt{(\omega/c)^2 - 1/(4\ell^2)}$. Then $P = e^{-x/(2\ell)}\cos(\beta x - \omega t)$ is a wave that runs along the horn. Its pressure falls as $e^{-x/(2\ell)}$ while the area grows as $e^{x/\ell}$, so the power, which goes as $AP^2$, stays the same. For $\omega/c < 1/(2\ell)$ both roots are real and negative, and the pressure only dies away along the horn without running. The border is $\omega/c = 1/(2\ell)$, or $f_\mathrm{c} = c/(4\pi\ell)$.

(d) The area doubles in \qty{10}{cm}, so $e^{\qty{0.10}{m}/\ell} = 2$ and $\ell = \qty{0.10}{m}/\ln 2 = \qty{0.14427}{m}$. Then $f_\mathrm{c} = \qty{343}{m/s}/(4\pi\times\qty{0.14427}{m}) = \qty{189.2}{Hz}$. A horn for lower notes must open more slowly, and so it must be longer to reach the same mouth.
:::

::: answer exr:stl-orth-1-3
(a) \qty{0.14319}{g} on the light half and \qty{-0.14319}{g} on the heavy half. (b) \qty{0.10739}{m}. (c) The knot is a node of mode 3, and the slopes must agree there.
:::

::: solution exr:stl-orth-1-3
(a) On the light half, with $\theta_1 + \pi$ and $\pi - \theta_1$ in the product formula,
$$ \mu_1\int_0^a \sin\frac{\theta_1 x}{a}\sin\frac{\pi x}{a}\,\mathrm{d}x = \mu_1\,\frac{a}{2}\,\frac{2\pi\sin\theta_1}{\pi^2 - \theta_1^2} = \qty{1.0}{g/m}\times\qty{0.143190}{m} = \qty{0.14319}{g} . $$
On the heavy half, with $C_1C_3 = 0.43301$,
$$ \mu_2\,C_1C_3\int_0^a \sin\frac{2\theta_1 s}{a}\sin\frac{2\pi s}{a}\,\mathrm{d}s = -\mu_2\,C_1C_3\,\frac{a}{2}\,\frac{\pi\sin 2\theta_1}{\pi^2 - \theta_1^2} = \qty{4.0}{g/m}\times0.43301\times\bigl(\qty{-0.082671}{m}\bigr) = \qty{-0.14319}{g} . $$
They cancel.

(b) Without the weight, $\qty{0.143190}{m} - 0.43301\times\qty{0.082671}{m} = \qty{0.10739}{m}$.

(c) Since $\sin\pi = 0$, both pieces are zero at the knot, and the values agree for any $C_3$. The slopes must also agree: $k_1\cos\pi = -k_1$ on the light side, and $-C_3k_2\cos 2\pi = -2C_3k_1$ on the heavy side. So $C_3 = \tfrac{1}{2}$. The heavy half has twice the wave number, so it needs half the swing for the same slope.
:::

::: answer exr:stl-nodes
(a) \qty{3.33}{cm}, \qty{17.53}{cm} and \qty{43.09}{cm} above the lower end. (b) $3.33 < 6.18 < 17.53 < 32.55 < 43.09$. (c) \qty{3.286}{Hz}.
:::

::: solution exr:stl-nodes
(a) Mode 4 has $\lambda_4 L = 34.7601$, and it is zero where $\lambda_4 x$ is a smaller zero of $S$. So $x = L\times1.4458/34.7601 = \qty{3.33}{cm}$, $L\times7.6178/34.7601 = \qty{17.53}{cm}$ and $L\times18.7218/34.7601 = \qty{43.09}{cm}$.

(b) The still points of mode 3 at \qty{6.18}{cm} and \qty{32.55}{cm} lie in the gaps between those of mode 4, one in each gap, as @fig:stl-zeros shows.

(c) $f_4 = \sqrt{34.7601}\times\qty{3.5018}{s^{-1}}/(2\pi) = \qty{3.286}{Hz}$.
:::

::: answer exr:stl-springs
(a) $-F_\mathrm{T}(n\pi/L)^2 - s + \omega^2\mu = 0$. (b) \qty{44.869}{Hz}, \qty{70.804}{Hz} and \qty{100.066}{Hz}, in the ratios $1 : 1.578 : 2.230$. (c) Both terms of the top of the quotient are positive. (d) Springs that push outward; the swing would grow instead of ringing.
:::

::: solution exr:stl-springs
(a) The mode equation is $F_\mathrm{T}X'' - sX + \omega^2\mu X = 0$. A sine with $X'' = -(n\pi/L)^2X$ fits both ends, and it solves the equation when $\omega^2\mu = F_\mathrm{T}(n\pi/L)^2 + s$.

(b) $F_\mathrm{T}(\pi/L)^2 = \qty{39.478}{N/m^2}$, so $\omega_1^2 = (39.478 + 40)/\qty{1.0e-3}{kg/m} = \qty{79478}{s^{-2}}$ and $f_1 = \qty{44.869}{Hz}$. In the same way $f_2 = \qty{70.804}{Hz}$ and $f_3 = \qty{100.066}{Hz}$. Without the springs they would be \qty{31.623}{Hz}, \qty{63.246}{Hz} and \qty{94.868}{Hz}. The springs add the same amount $s/\mu$ to every $\omega^2$, so they lift the low modes most, and the ratios $1 : 1.578 : 2.230$ are no longer whole numbers.

(c) The quotient is $\bigl(F_\mathrm{T}\int Y'^2\,\mathrm{d}x + s\int Y^2\,\mathrm{d}x\bigr)/\int \mu Y^2\,\mathrm{d}x$. For $s \ge 0$ both terms of the top are positive for any mode, so $\omega^2 > 0$.

(d) A negative $s$ means a bed that pushes each piece further away the more it is aside. If $s < -F_\mathrm{T}(\pi/L)^2 = \qty{-39.5}{N/m^2}$, then $\omega_1^2 < 0$. The time factor becomes $e^{\pm\gamma t}$ in place of $\cos\omega t$, and a small push grows: the straight string is unstable.
:::

::: answer exr:stl-tilt-energy
(a) $\int_0^1 (1 - u)\,u^k\,\mathrm{d}u = 1/\bigl((k + 1)(k + 2)\bigr)$. (b) $0.29863$, so $c_1 = 1.1080$. (c) \qty{99.27}{\%} of the mean square and \qty{95.68}{\%} of the energy.
:::

::: solution exr:stl-tilt-energy
(a) Term $k$ of $S(zu)$ is $(-z)^k u^k/(k!)^2$, and $\int_0^1 (1 - u)\,u^k\,\mathrm{d}u = 1/(k + 1) - 1/(k + 2) = 1/\bigl((k + 1)(k + 2)\bigr)$. Summing gives the series.

(b) At $z = 1.4458$ the terms are $0.5$, $-0.24097$, $0.04355$, $-0.00420$, $0.00025$ and $-0.00001$, with the sum $0.29863$. Then $c_1 = 0.29863/0.26951 = 1.1080$.

(c) $c_1^2 N_1/L = 1.10802^2\times0.26951 = 0.33088$, and $\int_0^1 f^2\,\mathrm{d}u = 1/3$, so the share is \qty{99.27}{\%}. The energy share is $1.4458\times0.33088/0.5 = 0.9568$, or \qty{95.68}{\%}. The energy of the tilt, $\int_0^1 u\,f'^2\,\mathrm{d}u = 1/2$, is the top of the quotient of @sec:stl-rayleigh.
:::

::: answer exr:stl-knot-pluck
(a) Two integrations by parts leave only the jump of $f'$ at the knot. (b) $c_1 = \qty{4.473}{mm}$. (c) The knot is a node of mode 3. (d) \qty{73.0}{\%}.
:::

::: solution exr:stl-knot-pluck
(a) $\int_0^L \mu f X_n\,\mathrm{d}x = -(F_\mathrm{T}/\omega_n^2)\int_0^L f X_n''\,\mathrm{d}x$. On each half $f'' = 0$, so integrating by parts twice leaves the end terms $[fX_n' - f'X_n]$. At $x = 0$ and $x = L$ both $f$ and $X_n$ are zero. At the knot $f$, $X_n$ and $X_n'$ are continuous, and only $f'$ jumps, from $h/a$ to $-h/(L - a)$. The terms give $-\Delta\,X_n(a)$, so $\int_0^L \mu f X_n\,\mathrm{d}x = F_\mathrm{T}\,\Delta\,X_n(a)/\omega_n^2$.

(b) $\Delta = \qty{5}{mm}/\qty{0.5}{m} \times 2 = 0.02$, so $F_\mathrm{T}\Delta = \qty{0.08}{N}$. With $\omega_1 = 2\pi\times\qty{19.232}{Hz} = \qty{120.84}{s^{-1}}$ and $X_1(a) = \sin\theta_1 = 0.81650$, the overlap is $\qty{0.08}{N}\times0.81650/\qty{14602}{s^{-2}} = \qty{4.4734e-6}{kg.m}$. Dividing by $N_1 = \qty{1.0e-3}{kg}$ gives $c_1 = \qty{4.473}{mm}$.

(c) $X_3(a) = \sin\pi = 0$. A pull at a node gives that mode nothing, as on the guitar string of Chapter 7.

(d) The slope of $f$ is $\pm 0.01$ on both halves, so the work is $\tfrac{1}{2}\times\qty{4.0}{N}\times10^{-4}\times\qty{1.0}{m} = \qty{2.0e-4}{J}$. Mode 1 holds $\tfrac{1}{2}\omega_1^2c_1^2N_1 = \tfrac{1}{2}\times\qty{14602}{s^{-2}}\times(\qty{4.4733e-3}{m})^2\times\qty{1.0e-3}{kg} = \qty{1.461e-4}{J}$, which is \qty{73.0}{\%}.
:::

::: answer exr:stl-rayleigh-knot
(a) $R = \qty{15791}{s^{-2}}$, so $f = \qty{20.00}{Hz}$. (b) The mean density is \qty{2.5}{g/m}, and $f_1 = \sqrt{F_\mathrm{T}/\bar\mu}/(2L) = \qty{20.00}{Hz}$. (c) \qty{3.99}{\%}.
:::

::: solution exr:stl-rayleigh-knot
(a) The top is $F_\mathrm{T}(\pi/L)^2\int_0^L\cos^2(\pi x/L)\,\mathrm{d}x = \qty{4.0}{N}\times\pi^2/(2\times\qty{1.0}{m}) = \qty{19.739}{N/m}$. Each half holds half of $\int\sin^2$, which is $L/4$, so the bottom is $(\mu_1 + \mu_2)\,L/4 = \qty{1.25e-3}{kg}$. Then $R = \qty{15791}{s^{-2}}$, $\omega = \qty{125.66}{s^{-1}}$ and $f = \qty{20.00}{Hz}$.

(b) The bottom equals $\bar\mu L/2$ with $\bar\mu = \qty{2.5}{g/m}$, so the quotient is that of a uniform string of the mean density, whose exact $f_1 = \sqrt{\qty{4.0}{N}/\qty{2.5e-3}{kg/m}}/(2\times\qty{1.0}{m}) = \qty{20.00}{Hz}$.

(c) $\qty{20.00}{Hz}/\qty{19.232}{Hz} = 1.0399$, so \qty{3.99}{\%} high. The sine keeps its hump in the middle, while the true mode leans into the heavy half.
:::

::: answer exr:stl-trials
(a) $RL = 5/3$. (b) $15/8$. (c) $3/2$. (d) \qty{0.7195}{Hz}, \qty{0.7632}{Hz} and \qty{0.6826}{Hz}. (e) The integrals are finite, and the trial is zero at the hook.
:::

::: solution exr:stl-trials
(a) $Y' = -2(1 - u)$, so $\int_0^1 u\,Y'^2\,\mathrm{d}u = 4\int_0^1 u(1 - u)^2\,\mathrm{d}u = 4/12 = 1/3$, and $\int_0^1 (1 - u)^4\,\mathrm{d}u = 1/5$. So $RL = 5/3 = 1.667$.

(b) $Y' = -2u$, so the top is $4\int_0^1 u^3\,\mathrm{d}u = 1$, and the bottom is $\int_0^1 (1 - u^2)^2\,\mathrm{d}u = 1 - 2/3 + 1/5 = 8/15$. So $RL = 15/8 = 1.875$.

(c) $Y' = -1/(2\sqrt{u})$, so $u\,Y'^2 = 1/4$ and the top is $1/4$. The bottom is $\int_0^1 (1 - \sqrt{u})^2\,\mathrm{d}u = 1 - 4/3 + 1/2 = 1/6$. So $RL = 3/2$.

(d) $f = \sqrt{gR}/(2\pi)$ with $L = \qty{0.80}{m}$ gives \qty{0.7195}{Hz}, \qty{0.7632}{Hz} and \qty{0.6826}{Hz}, all above \qty{0.6701}{Hz}.

(e) The quotient needs only that its two integrals are finite and that $Y$ vanishes at the hook. Near the lower end $p = x$ goes to zero, and it tames the steep slope: $u\,Y'^2$ stays at $1/4$. The quotient still bounds $\lambda_1$, but the bound is no better than the straight line.
:::

::: hint exr:stl-bead
For (a), the bead has the weight $Mg$ and is pulled sideways by the tension at the lower end, $F_\mathrm{T}(0) = Mg$. For (b), the straight trial has $Y(0) = 1$ and $Y' = -1/L$.
:::

::: answer exr:stl-bead
(a) $F_\mathrm{T} = \mu g x + Mg$, and $-M\omega^2X(0) = MgX'(0)$. (b) $RL = (1/2 + m)/(1/3 + m)$. (c) $1.2$, $1.125$, $1.07143$ and $1.01613$, high in $\lambda$ by \qty{1.62}{\%}, \qty{0.80}{\%}, \qty{0.31}{\%} and \qty{0.02}{\%}. (d) Both tend to $1$, the simple pendulum.
:::

::: solution exr:stl-bead
(a) The tension at the height $x$ holds up the chain below it and the bead, $\mu g x + m\mu L g = \mu g(x + mL)$. The bead moves sideways under the sideways part of the tension at the lower end: $M\ddot u = F_\mathrm{T}(0)\,\partial u/\partial x$. With $u = X\cos\omega t$ and $F_\mathrm{T}(0) = Mg$, this is $-M\omega^2X(0) = MgX'(0)$, so $X'(0) = -(\omega^2/g)\,X(0) = -\lambda X(0)$.

(b) With $Y = 1 - x/L$, the top is $\int_0^L (x + mL)/L^2\,\mathrm{d}x = 1/2 + m$, and the bottom is $L/3 + mL$. So $RL = (1/2 + m)/(1/3 + m)$, which is $1.5$ for $m = 0$, as in @ex:stl-rayleigh-chain.

(c) For $m = 0.5$, $1.2$ against $1.18083$, \qty{1.62}{\%} high. For $m = 1$, $1.125$ against $1.11603$, \qty{0.80}{\%} high; on a chain \qty{80}{cm} long that is \qty{0.5911}{Hz} against \qty{0.5888}{Hz}. For $m = 2$, $1.07143$ against $1.06807$, \qty{0.31}{\%}. For $m = 10$, $1.01613$ against $1.01593$, \qty{0.02}{\%}.

(d) Both tend to $\lambda_1 L = 1$, or $\omega^2 = g/L$, the simple pendulum. A heavy bead carries nearly all of the mass, and its weight keeps the tension nearly the same along the chain. The chain then hangs straight as it swings, so the straight trial becomes the true shape.
:::

::: answer exr:stl-legendre-p3
(a) $\lambda = 12 = 3 \times 4$. (b) $0$ and $\pm\sqrt{3/5} = \pm 0.7746$; in order, $-0.8611 < -0.7746 < -0.3400 < 0 < 0.3400 < 0.7746 < 0.8611$. (c) $\tfrac{1}{2}\bigl(5 \times \tfrac{2}{5} - 3 \times \tfrac{2}{3}\bigr) = 0$.
:::

::: solution exr:stl-legendre-p3
(a) $P_3' = \tfrac{1}{2}(15x^2 - 3)$, so $(1 - x^2)P_3' = \tfrac{1}{2}(-15x^4 + 18x^2 - 3)$, and its slope is $-30x^3 + 18x$. Then $\lambda P_3 = \tfrac{\lambda}{2}(5x^3 - 3x)$ cancels it when $5\lambda/2 = 30$, so $\lambda = 12$. The $x$ terms agree too: $-3\lambda/2 = -18$. This is $n(n + 1)$ with $n = 3$.

(b) $P_3 = \tfrac{1}{2}x(5x^2 - 3)$ is zero at $x = 0$ and at $x^2 = 3/5$. Each zero of $P_3$ lies between two zeros of $P_4$, as the count of zeros of @sec:stl-eigen says for neighbouring modes.

(c) $\int_{-1}^{1} x\,P_3\,\mathrm{d}x = \tfrac{1}{2}\int_{-1}^{1} (5x^4 - 3x^2)\,\mathrm{d}x = \tfrac{1}{2}(2 - 2) = 0$.
:::

::: answer exr:stl-laguerre
(a) The terms add to zero. (b) $\tfrac{1}{2}(-3! + 5 \times 2! - 6 \times 1! + 2) = 0$. (c) $x = 2 \pm \sqrt{2}$, that is $0.5858$ and $3.4142$.
:::

::: solution exr:stl-laguerre
(a) $L_2' = x - 2$ and $L_2'' = 1$. Then $x \times 1 + (1 - x)(x - 2) + (x^2 - 4x + 2) = x + (3x - x^2 - 2) + x^2 - 4x + 2 = 0$.

(b) $(1 - x)(x^2 - 4x + 2) = -x^3 + 5x^2 - 6x + 2$. With the weight, each $x^n$ gives $n!$, so the overlap is $\tfrac{1}{2}(-6 + 10 - 6 + 2) = 0$.

(c) $x^2 - 4x + 2 = 0$ gives $x = 2 \pm \sqrt{2}$. Mode 3 of the list has two zeros, both inside $0 < x < \infty$.
:::

::: answer exr:stl-gram-legendre
(a) $x^3 - \tfrac{3}{5}x$; the overlaps with $1$ and $x^2$ are zero by symmetry. (b) $\tfrac{5}{2}\bigl(x^3 - \tfrac{3}{5}x\bigr) = P_3$. (c) $x^3 - \tfrac{3}{2}x = H_3/8$. (d) Only the overlap with $x$ survives, and it depends on the weight.
:::

::: solution exr:stl-gram-legendre
(a) The overlaps of $x^3$ with $1$ and with $x^2$ have odd integrands, so they vanish on a symmetric interval with an even weight. The part along $x$ is $x\int x^4\,\mathrm{d}x/\int x^2\,\mathrm{d}x = x \times (2/5)/(2/3) = \tfrac{3}{5}x$. So the new polynomial is $x^3 - \tfrac{3}{5}x$.

(b) At $x = 1$ it is $2/5$. Times $5/2$ it becomes $\tfrac{1}{2}(5x^3 - 3x) = P_3$.

(c) With the weight $e^{-x^2}$ the part along $x$ is $x \times (3\sqrt{\pi}/4)/(\sqrt{\pi}/2) = \tfrac{3}{2}x$. So the answer is $x^3 - \tfrac{3}{2}x$, and $H_3 = 8x^3 - 12x$ is $8$ times it.

(d) Both weights are even, so in both cases only the overlap with $x$ is left. Its size is the ratio of $\int x^4 w$ to $\int x^2 w$. The wider weight $e^{-x^2}$ counts large $x$ more, and the ratio grows from $3/5$ to $3/2$.
:::

::: answer exr:stl-secant
(a) $\Lambda = 1.4674$. (b) The errors are $2.2 \times 10^{-2}$, $2.0 \times 10^{-3}$, $1.5 \times 10^{-5}$ and $1.1 \times 10^{-8}$; the factor grows from $11$ to $130$ to $1400$. (c) Five secant steps against $26$ halvings. (d) When the miss bends strongly or a step jumps out of the bracket.
:::

::: solution exr:stl-secant
(a) The line through $(1.2, 0.11543)$ and $(1.7, -0.10041)$ crosses zero at $1.7 - (-0.10041) \times 0.5/(-0.21584) = 1.7 - 0.23260 = 1.4674$.

(b) Against $\lambda_1 L = 1.44580$, the errors of the three new shots are $+0.0216$, $-0.0020$ and $+1.5 \times 10^{-5}$, and the fourth shot is off by $1.1 \times 10^{-8}$. The factor between steps grows each time. Near the root the error of a step is about a constant times the product of the two errors before it. So the number of correct digits grows by a factor of about $1.6$ per step, while bisection adds one binary digit per shot.

(c) Five secant steps bring the error below $10^{-8}$. Bisection from the bracket of width $0.5$ needs $0.5/2^k < 10^{-8}$, so $k = 26$ halvings.

(d) The secant line can cross zero outside the bracket when the miss is far from straight, as it is near a turn of the curve. The next shot may then land near another eigenvalue, or far off. Bisection never leaves the bracket. A safe program keeps the bracket and takes the secant step only when it falls inside.
:::

::: hint exr:stl-shoot-bead
For (a), use the rule of @sec:stl-shooting: a shot with $k$ zeros lies between $\lambda_k$ and $\lambda_{k + 1}$. For (c), compare the inertia $M\omega^2$ of the bead with the sideways pull of the chain on it. For (d), think of the chain above the bead as a string held at both ends.
:::

::: answer exr:stl-shoot-bead
(a) $10 < \lambda_2 L < 20$. (b) $f_2 = \qty{2.275}{Hz}$ and $f_2/f_1 = 3.864$. (c) At $f_2$ the bead needs a large force to move, and the chain can give only a small sideways pull. (d) Mode 1 falls toward the pendulum, while mode 2 is close to that of a string held at both ends, with $\lambda_2 L \approx 1.5\pi^2 = 14.8$.
:::

::: solution exr:stl-shoot-bead
(a) One zero at $\Lambda = 10$ puts $10$ between $\lambda_1 L$ and $\lambda_2 L$. Two zeros at $\Lambda = 20$ put $20$ between $\lambda_2 L$ and $\lambda_3 L$. So $\lambda_2 L$ lies in $[10, 20]$, a bracket for bisection.

(b) $f_2 = \sqrt{\qty{9.81}{m/s^2} \times 16.660/\qty{0.80}{m}}/(2\pi) = \qty{2.275}{Hz}$. With $f_1 = \qty{0.5888}{Hz}$ from @ex:stl-shoot-bead, $f_2/f_1 = \sqrt{16.660/1.11603} = 3.864$.

(c) The condition at the bead is $X'(0) = -\lambda X(0)$. In mode 2, $\lambda_2 L = 16.660$, so the chain leaves the bead with a slope $16.66$ times the swing of the bead per length $L$. A small swing of the bead needs a steep chain above it. Put the other way, the bead has the inertia $M\omega^2$, which at $\omega_2$ is $16.7$ times its weight per unit swing over $L$, and the tension can push it only a little. So the bead stays close to the axis, like a held end, and the node sits only \qty{4.85}{cm} above it.

(d) In mode 1 the heavy bead swings like a bob, and $\lambda_1 L$ falls from $1.4458$ toward $1$. In mode 2 the bead nearly stands still, so the chain swings between two nearly fixed points. Its tension runs from $\mu g L$ at the bead to $2\mu g L$ at the hook, about $1.5\,\mu g L$ on average. A string with that tension held at both ends has $\omega^2 = \pi^2 \times 1.5\,gL/L^2$, or $\lambda L = 1.5\pi^2 = 14.8$, near the true $16.660$. The bead pulls the two modes apart, so the ratio grows from $2.2954$ to $3.864$.
:::

::: answer exr:stl-lab-g
(a) $s = \qty{2.7820}{s^2/m}$, $b = \qty{0.0013}{s^2}$, $g = \qty{9.815}{m/s^2}$. (b) $4\pi^2/s = \qty{14.19}{m/s^2}$. (c) $b$ changes, by $s \times \qty{5}{mm} = \qty{0.0139}{s^2}$; the $g$ from the slope is safe.
:::

::: solution exr:stl-lab-g
(a) The five points $(L, T^2)$ of the table give the slope $s = \qty{2.7820}{s^2/m}$ and the intercept $b = \qty{0.0013}{s^2}$, near zero as @eq:stl-lab-period says. Since $T^2 = 4\pi^2 L/(g\,\lambda_1 L)$, the slope gives $g = 4\pi^2/(1.4458 \times \qty{2.7820}{s^2/m}) = \qty{9.815}{m/s^2}$. The fit through the origin of @sec:stl-chain-lab gave \qty{9.808}{m/s^2}; the free intercept costs some precision.

(b) The pendulum law gives $g = 4\pi^2/s = \qty{14.19}{m/s^2}$, wrong by the factor $1.4458$. That law puts all of the mass at the lower end, where $\lambda_1 L = 1$. The chain carries its mass all along, so it swings faster, and its slope $s$ is smaller by $1.4458$.

(c) A length too short by \qty{5}{mm} shifts every point to the left by the same amount. The slope stays the same, and the intercept grows by $s \times \qty{0.005}{m} = \qty{0.0139}{s^2}$, to \qty{0.0152}{s^2}. So the $g$ from the slope of the free fit is safe. A fit through the origin would now give \qty{9.742}{m/s^2}, too low by \qty{0.7}{\%}.
:::

::: answer exr:stl-lab-node
(a) $S(\lambda_n x) = 0$ where $\lambda_n x$ is a zero $\lambda_k L$ of $S$, with $k < n$. (b) \qty{6.18}{cm} and \qty{32.55}{cm} above the lower end. (c) $f_3 = \qty{2.4115}{Hz}$, a metronome at $145$ beats per minute. (d) It dies out sooner, its lower node lies near the end, and the hand must move faster and with a smaller push.
:::

::: solution exr:stl-lab-node
(a) Mode $n$ is $S(\lambda_n x)$, and the hook puts a zero of $S$ at $\lambda_n L = z_n$. The same function $S$ is zero at all of $z_1 < z_2 < \dots$, so $S(\lambda_n x) = 0$ wherever $\lambda_n x = z_k$. Inside the chain $x < L$, so $z_k < z_n$ and $k = 1, \dots, n - 1$. The nodes sit at $x/L = z_k/z_n$.

(b) Mode 3 has $x/L = 1.4458/18.7218 = 0.0772$ and $7.6178/18.7218 = 0.4069$. On the chain of \qty{80}{cm} these are \qty{6.18}{cm} and \qty{32.55}{cm}.

(c) $f_3 = \sqrt{\qty{9.81}{m/s^2} \times 18.7218/\qty{0.80}{m}}/(2\pi) = \qty{2.4115}{Hz}$, or $144.7$ swings per minute. One push per beat needs a metronome at about $145$ beats per minute.

(d) Mode 3 swings faster, so each push must be quicker and smaller to keep the shape clean, and the swing dies out sooner when the hand stops. Its lower node lies only \qty{6}{cm} above the end, so the swinging end passes close to it and blurs the reading. At 30 frames per second, a swing of mode 3 spans only $12$ frames, against $20$ for mode 2.
:::
