---
title: Exercises
---

## The opening

::: exercise exr:stl-predict-check {level=1 kind=computation}
Go back to @fig:stl-predict and to your prediction. The string is the one of @ex:stl-two-densities. (a) Is $f_1 = \qty{19.232}{Hz}$ nearer the first frequency of a string all of light cord or all of heavy cord? (b) On the heavy half the first mode is $C_1\sin\bigl(2\theta_1(L - x)/a\bigr)$. Find where it is largest, and say which of A, B and C is right. (c) Compare the largest swing with the swing at the knot. (d) Why does the hump lean that way?
:::

::: exercise exr:stl-chain-series {level=1 kind=computation}
(a) Sum the first five terms of the series $S(z)$ of @eq:stl-chain-series at $z = 1.4$ and at $z = 1.5$. (b) Draw a straight line between the two values, and find where it crosses zero. Compare with the zero $1.4458$. (c) The full sums are $S(1.4) = 0.02009$ and $S(1.5) = -0.02297$. Repeat (b) with them. (d) Find the lowest frequency of a chain \qty{1.20}{m} long.
:::

## One form for many problems

::: exercise exr:stl-cone {level=2 kind=derivation}
A copper rod is turned to a slim cone cut off at both ends (@fig:stl-exr-cone). Its section grows as $A \propto x^2$ from $x_0 = \qty{0.10}{m}$ to $x_1 = \qty{0.30}{m}$, measured from the tip of the full cone. It is wrapped in foam, and both ends are held in ice water. Copper has $D = \qty{1.16e-4}{m^2/s}$. (a) Write the mode equation of @sec:stl-form, and put $X = Y/x$ to show that $Y'' + (\lambda/D)\,Y = 0$. (b) Show that the modes are $X_n = \sin\bigl(n\pi(x - x_0)/\ell\bigr)/x$, with $\ell = x_1 - x_0$, and find $\tau_1 = 1/\lambda_1$ and $\tau_2$. (c) Where does the first mode have its peak? (d) Show that $X_1$ and $X_2$ are orthogonal with the weight $x^2$, and find their overlap without it.
:::

::: figure fig:stl-exr-cone {fig=f4-08-exr-cone width=0.8}
The cone of copper of @exr:stl-cone, with its section growing as $x^2$ from $x = \qty{0.10}{m}$ to $x = \qty{0.30}{m}$ and both ends in ice water. (a) The rod. (b) Its first mode (accent), with its peak at $x = \qty{0.178}{m}$, nearer the thin end than the middle (dashed line).
:::

::: exercise exr:stl-horn {level=3 kind=derivation}
In a horn of slowly growing section $A(x)$, sound with the pressure $P(x)\cos\omega t$ obeys Webster's horn equation $(AP')' + (\omega/c)^2 A P = 0$. Take an exponential horn, $A = A_0 e^{x/\ell}$, and $c = \qty{343}{m/s}$. (a) Name $p$, $q$, $w$ and $\lambda$ of @eq:stl-form. (b) Show that $P'' + P'/\ell + (\omega/c)^2 P = 0$, and solve it with $P = e^{sx}$. (c) Show that the sound runs along the horn as a wave only above the cutoff $f_\mathrm{c} = c/(4\pi\ell)$. (d) Find $f_\mathrm{c}$ for a horn whose section doubles every \qty{10}{cm}.
:::

## Real and orthogonal modes

::: exercise exr:stl-orth-1-3 {level=2 kind=computation}
Repeat @ex:stl-orthogonal-knot for modes 1 and 3 of the string of two densities. Mode 3 has $\theta_3 = \pi$, so it is $\sin(\pi x/a)$ on the light half and $\tfrac{1}{2}\sin\bigl(2\pi(L - x)/a\bigr)$ on the heavy half. (a) Find the weighted overlap of each half, and show that they cancel. (b) Find the overlap without the weight. (c) Why is $C_3 = \tfrac{1}{2}$?
:::

::: exercise exr:stl-nodes {level=1 kind=computation}
The zeros of $S$ are $1.4458$, $7.6178$, $18.7218$ and $34.7601$. (a) Find the three still points of mode 4 of a chain \qty{80}{cm} long. (b) Check that between two still points of mode 4 lies one of mode 3, at \qty{6.18}{cm} and \qty{32.55}{cm}. (c) Find $f_4$.
:::

::: exercise exr:stl-springs {level=2 kind=derivation}
The cord of \qty{1.0}{g/m} of @ex:stl-two-densities, \qty{1.0}{m} long at \qty{4.0}{N}, is tied along its length to a bed of soft springs. Their stiffness is $s = \qty{40}{N/m^2}$, as in the last row of the table of @sec:stl-form. (a) Show that the modes are still $\sin(n\pi x/L)$, with $\omega_n^2 = \bigl(F_\mathrm{T}(n\pi/L)^2 + s\bigr)/\mu$. (b) Find $f_1$, $f_2$ and $f_3$, and their ratios. (c) Use the quotient of @sec:stl-rayleigh to show that $\omega^2 > 0$ for every mode whenever $s \ge 0$. (d) What would a negative $s$ mean, and what would the string do if $\omega_1^2 < 0$?
:::

## Expanding in modes

::: exercise exr:stl-tilt-energy {level=2 kind=computation}
Check the first coefficient of the tilt in @sec:stl-expansion. (a) Integrate the series of $S$ term by term to show that $\int_0^1 (1 - u)\,S(zu)\,\mathrm{d}u = \sum_k (-z)^k/\bigl((k!)^2(k + 1)(k + 2)\bigr)$. (b) Sum the series at $z = 1.4458$, and use $N_1/L = 0.26951$ to find $c_1$. (c) Find the share of the mean square $\int f^2\,\mathrm{d}u$ in mode 1, and the share of the energy, $z_1 c_1^2 N_1/(L/2)$.
:::

::: exercise exr:stl-knot-pluck {level=2 kind=derivation}
The string of @ex:stl-two-densities is pulled aside \qty{5}{mm} at the knot and let go (@fig:stl-exr-knot-pluck). (a) Use $F_\mathrm{T}X_n'' = -\omega_n^2\mu X_n$ and integrate by parts twice to show that $\int_0^L \mu f X_n\,\mathrm{d}x = F_\mathrm{T}\,\Delta\,X_n(a)/\omega_n^2$, where $\Delta = h/a + h/(L - a)$ is the change of slope of $f$ at the knot. (b) Find $c_1$, with $N_1 = \qty{1.0}{g}$. (c) Why is $c_3$ zero? (d) The work of the pull is $\tfrac{1}{2}F_\mathrm{T}\int f'^2\,\mathrm{d}x$. What share of it goes into mode 1?
:::

::: figure fig:stl-exr-knot-pluck {fig=f4-08-exr-knot-pluck width=0.8}
The string of two densities pulled aside at the knot, as in @exr:stl-knot-pluck. (a) The start (accent) and the sum of the first two modes (dashed). (b) The share of the energy in modes 1 to 5, \qty{73.0}{\%}, \qty{13.9}{\%}, $0$, \qty{4.0}{\%} and \qty{2.3}{\%}.
:::

## The Rayleigh quotient

::: exercise exr:stl-rayleigh-knot {level=1 kind=computation}
Use the trial $Y = \sin(\pi x/L)$ in @eq:stl-rayleigh for the string of @ex:stl-two-densities. (a) Find the quotient, and the frequency it gives. (b) Show that it is the frequency of a uniform string of the mean density. (c) By how many per cent is it above $f_1 = \qty{19.232}{Hz}$?
:::

::: exercise exr:stl-trials {level=2 kind=computation}
Find the Rayleigh quotient $RL$ of the hanging chain by hand for the trials (a) $(1 - u)^2$, (b) $1 - u^2$ and (c) $1 - \sqrt{u}$, with $u = x/L$ (@fig:stl-exr-trials). (d) Give the frequency of a chain \qty{80}{cm} long for each. (e) The trial $1 - \sqrt{u}$ has an infinite slope at the lower end, yet its quotient equals that of the straight line. Why is it still allowed?
:::

::: figure fig:stl-exr-trials {fig=f4-08-exr-trials width=0.8}
Trial shapes for the hanging chain of @exr:stl-trials, with the height up the page: the first mode (accent), $(1 - u)^2$ (dashed), $1 - u^2$ (dotted) and $1 - \sqrt{u}$ (thin). Each is zero at the hook.
:::

::: exercise exr:stl-bead {level=3 kind=derivation}
A bead of the mass $M = m\,\mu L$ hangs at the lower end of the chain (@fig:stl-exr-bead). (a) Show that the tension is $\mu g(x + mL)$, and that the bead gives the lower end the condition $X'(0) = -\lambda X(0)$. (b) The quotient now counts the bead in the bottom: $R = \int_0^L (x + mL)\,Y'^2\,\mathrm{d}x/\bigl(\int_0^L Y^2\,\mathrm{d}x + mL\,Y(0)^2\bigr)$. Show that the straight trial gives $RL = (1/2 + m)/(1/3 + m)$. (c) The exact values of $\lambda_1 L$ are $1.18083$, $1.11603$, $1.06807$ and $1.01593$ for $m = 0.5$, $1$, $2$ and $10$. Compare. (d) What do both tend to for a heavy bead, and why?
:::

::: figure fig:stl-exr-bead {fig=f4-08-exr-bead width=0.8}
A hanging chain with a bead at its lower end, as in @exr:stl-bead. (a) The first mode for $m = 1$ (accent) and the straight trial (dashed). (b) The exact $\lambda_1 L$ (accent) and the straight bound $(1/2 + m)/(1/3 + m)$ (dashed) against the mass ratio $m$ from $0$ to $10$; both fall toward $1$, the simple pendulum.
:::

## Polynomial modes

::: exercise exr:stl-legendre-p3 {level=1 kind=computation}
(a) Put $P_3 = \tfrac{1}{2}(5x^3 - 3x)$ into @eq:stl-legendre, and find its eigenvalue. (b) Find the three zeros of $P_3$, and check that they lie between the zeros $\pm 0.3400$ and $\pm 0.8611$ of $P_4$. (c) Show that $P_3$ and $P_1$ are orthogonal with the weight $1$.
:::

::: exercise exr:stl-laguerre {level=1 kind=computation}
(a) Check that $L_2 = \tfrac{1}{2}(x^2 - 4x + 2)$ solves $xX'' + (1 - x)X' + \lambda X = 0$ with $\lambda = 2$. (b) Show that $L_1$ and $L_2$ are orthogonal with the weight $e^{-x}$ on $0 < x < \infty$. Use $\int_0^\infty x^n e^{-x}\,\mathrm{d}x = n!$. (c) Find the two zeros of $L_2$.
:::

::: exercise exr:stl-gram-legendre {level=2 kind=derivation}
(a) Make $x^3$ orthogonal to $1$, $x$ and $x^2$ with the weight $1$ on $-1 < x < 1$, as in @ex:stl-gram. Which overlaps are zero by symmetry? (b) Scale the result so that it is $1$ at $x = 1$, and compare with $P_3$. (c) Repeat (a) with the weight $e^{-x^2}$ on the whole line, and compare with $H_3$. (d) Why do the two answers differ only in the coefficient of $x$?
:::

## Shooting

::: exercise exr:stl-secant {level=2 kind=computation}
The secant rule replaces bisection by the zero of the straight line through the last two shots (@fig:stl-exr-secant). (a) The plain chain misses by $+0.11543$ at $\Lambda = 1.2$ and by $-0.10041$ at $\Lambda = 1.7$. Find the next $\Lambda$. (b) The next shots give $1.443777$ and $1.445812$, with misses of $8.7 \times 10^{-4}$ and $-6.5 \times 10^{-6}$. By what factor does the error fall from step to step? (c) How many secant steps and how many halvings reach an error below $10^{-8}$? (d) When can the secant rule fail where bisection cannot?
:::

::: figure fig:stl-exr-secant {fig=f4-08-exr-secant width=0.8}
The secant rule of @exr:stl-secant for the plain chain. The miss $X(1)$ against $\Lambda$ from $1.1$ to $1.8$ (accent), the shots at $1.2$ and $1.7$ (dots), and the straight line through them (dashed), which crosses zero at $1.4674$. The true eigenvalue $1.4458$ lies a little to the left.
:::

::: exercise exr:stl-shoot-bead {level=3 kind=computation}
Take the chain of @ex:stl-shoot-bead, with a bead of the mass of the chain. (a) Shots at $\Lambda = 10$ and $\Lambda = 20$ cross zero once and twice on the chain. What does that tell you about $\lambda_2 L$? (b) Bisection gives $\lambda_2 L = 16.660$. Find $f_2$ for $L = \qty{80}{cm}$ and the ratio $f_2/f_1$. (c) In mode 2 the chain swings up to $3.75$ times as wide as the bead, with its node \qty{4.85}{cm} above the bead. Explain why the bead nearly stands still. (d) Why is the ratio $f_2/f_1$ so much larger than for the plain chain?
:::

## The lab

::: exercise exr:stl-lab-g {level=2 kind=computation}
Use the sample frame counts of @sec:stl-chain-lab. (a) Fit a straight line $T^2 = sL + b$ to the five points, with a free intercept $b$. Find $g$ from $s$ with $\lambda_1 L = 1.4458$. (b) A student uses the pendulum law $T = 2\pi\sqrt{L/g}$ with the same slope. What $g$ does that give, and why is it wrong by the factor $1.4458$? (c) Each length was measured \qty{5}{mm} too short. Which of $s$ and $b$ changes, and which value of $g$ is safe?
:::

::: exercise exr:stl-lab-node {level=2 kind=computation}
The zeros of mode $n$ of the chain lie where $\lambda_n x$ equals one of the smaller eigenvalues $\lambda_k L$ (@fig:stl-exr-node). (a) Show this from the shape $S(\lambda_n x)$ and the condition at the hook. (b) Find the two nodes of mode 3 on the chain of \qty{80}{cm}. (c) Find $f_3$, and the setting of a metronome that brings mode 3 up with one push of the hand on each beat. (d) Why is mode 3 harder to film than mode 2?
:::

::: figure fig:stl-exr-node {fig=f4-08-exr-node width=0.8}
The nodes of the chain of @exr:stl-lab-node, with the height up the page. Mode 2 (dashed) crosses zero at $0.1898\,L$, and mode 3 (accent) at $0.0772\,L$ and $0.4069\,L$. Each node of a mode lies where $\lambda_n x$ equals a smaller eigenvalue.
:::
