---
title: The chain and the can
---

Chapter 8 found the modes of a hanging chain by summing a series term by term. That series is $J_0$, so the chain is now solved by a table of zeros. Why should a chain sound like a drum? And how long must a can of food stay in a steam oven before its centre is hot? This section answers both with $J_0$ and its zeros.

## The hanging chain again

The chain of @eq:stl-chain-modes has the solution $X = S(\lambda x)$, and @sec:bsl-functions showed that $S(z) = J_0(2\sqrt{z})$. With $\lambda = \omega^2/g$, the top condition $X(L) = 0$ reads $2\omega\sqrt{L/g} = j_{0,k}$. So
$$ \omega_k = \frac{j_{0,k}}{2}\sqrt{\frac{g}{L}} , \qquad X_k(x) = J_0\!\left(j_{0,k}\sqrt{\frac{x}{L}}\right) . $$ {#eq:bsl-chain}
For a chain \qty{80}{cm} long the lowest frequency is $f_1 = (2.4048/4\pi)\sqrt{9.81/0.80} = \qty{0.670}{Hz}$, as in @ex:stl-chain. The still point of mode 2 sits where $j_{0,1} = j_{0,2}\sqrt{x/L}$, at $x = (2.4048/5.5201)^2L = 0.190\,L$, or \qty{15.2}{cm} above the lower end.

The ratio $f_2/f_1 = 5.5201/2.4048 = 2.295$ is the ratio of the drum modes $(0, 2)$ and $(0, 1)$. That is no accident. Put $x = Lr^2/a^2$ in @eq:stl-chain. Then $x\,\partial_x = \tfrac{1}{2}r\,\partial_r$, and the chain equation becomes
$$ \frac{\partial^2 u}{\partial t^2} = \frac{ga^2}{4L}\,\frac{1}{r}\frac{\partial}{\partial r}\Bigl(r\,\frac{\partial u}{\partial r}\Bigr) , $$
the wave equation of a round head whose motion does not depend on the angle. The chain is a drum head seen along one radius, with the height up the chain going as the square of the distance from the centre (@fig:bsl-chain). The foot of the chain is the centre of the head, and the hook is the rim. Near the foot the chain is slack, and its shape bends most there. The square root in @eq:bsl-chain stretches that part out, so against $r$ the foot is as flat as the centre of a drum head.

::: figure fig:bsl-chain {fig=f4-10-chain width=1}
The hanging chain as a drum head. (a) Modes 1 (accent) and 2 (dashed) of a chain \qty{80}{cm} long, with the height above the lower end drawn up the page and the swing to the side. Mode 2 is still at \qty{15.2}{cm} (dot). (b) The same two shapes against $r/a = \sqrt{x/L}$: they are the radial parts $J_0(2.4048\,r/a)$ and $J_0(5.5201\,r/a)$ of the drum modes $(0, 1)$ and $(0, 2)$, with the still point at $r/a = 0.436$.
:::

## Heat in a long cylinder

The heat equation separates in a cylinder in the same way. Take a cylinder much longer than it is wide, so that the heat flows only outward along $r$. Let $\theta$ be how far it is below the temperature of its surface. Then $\theta_t = D\nabla^2\theta$ with $\theta = 0$ at $r = a$. The modes are $J_0(j_{0,k}r/a)$, and mode $k$ fades as $e^{-Dj_{0,k}^2t/a^2}$, by @eq:bsl-helmholtz with $k^2 = \lambda/D$.

Suppose the whole cylinder starts at one temperature, $\theta_0$ below that of its surface. The coefficients follow from @eq:bsl-orthogonality. The top integral is $\int_0^a\theta_0J_0(j r/a)\,r\,\mathrm{d}r = \theta_0(a^2/j)J_1(j)$ by the rule $(xJ_1)' = xJ_0$ of @eq:bsl-derivatives. The bottom is $\tfrac{1}{2}a^2J_1(j)^2$. Their ratio gives
$$ \frac{\theta(r, t)}{\theta_0} = \sum_{k=1}^{\infty}\frac{2}{j_{0,k}J_1(j_{0,k})}\,J_0\!\left(\frac{j_{0,k}\,r}{a}\right)e^{-Dj_{0,k}^2t/a^2} . $$ {#eq:bsl-cylinder-heat}
The first three coefficients are $1.602$, $-1.065$ and $0.851$. The exponents $j_{0,k}^2$ are $5.78$, $30.5$ and $74.9$, so the second mode fades five times faster than the first. Soon after the start the first mode is all that is left, as in the rod of Chapter 7.

::: example ex:bsl-can (Heating a can in a steam oven)
A can \qty{7.4}{cm} across is filled at \qty{70}{°C} with a thick purée, which carries heat by conduction only, with $D = \qty{1.5e-7}{m^2/s}$. It goes into a retort, a steam oven at \qty{121}{°C}. The steam condenses on the metal and holds the surface at \qty{121}{°C}. Treat the can as a long cylinder. How long until the centre reaches \qty{115}{°C}?

*Estimate.* The time scale is $a^2/D = (0.037)^2/(1.5\times10^{-7}) = \qty{9130}{s}$, about two and a half hours. The lowest mode fades with $a^2/(Dj_{0,1}^2) = \qty{1580}{s}$, about \qty{26}{min}. The centre must close most of a gap of \qty{51}{°C} to within \qty{6}{°C}, which takes a few time constants. Expect about an hour.

*Solution.* At the centre $J_0(0) = 1$. Keep the first mode:
$$ \frac{6}{51} = 1.602\,e^{-5.783\,Dt/a^2} , \qquad \frac{Dt}{a^2} = \frac{\ln(1.602 \times 51/6)}{5.783} = 0.452 . $$
So $t = 0.452 \times \qty{9130}{s} = \qty{4120}{s}$, or \qty{69}{min}.

*Check.* At $Dt/a^2 = 0.452$ the second mode is $1.065\,e^{-30.5 \times 0.452} = 1.1\times10^{-6}$, too small to change the answer. The sum of thirty modes gives \qty{68.7}{min} as well. The answer is a few time constants, as the estimate said.
:::

The centre is the last point to heat, so it sets the time in the retort (@fig:bsl-can). Canners measure it with a thermocouple at the centre of a test can, and they keep the can in the retort until the centre has been hot for long enough. A real can is not long: one \qty{7.4}{cm} across is about \qty{11}{cm} tall, and its ends heat it too. @exr:bsl-finite-can adds the ends and finds a time a few minutes shorter.

::: figure fig:bsl-can {fig=f4-10-can width=1 interactive=bsl-can}
The can of @ex:bsl-can heating in a retort at \qty{121}{°C}. (a) The temperature across the can at \qty{5}{min}, \qty{20}{min}, \qty{40}{min} and \qty{69}{min} (accent), by @eq:bsl-cylinder-heat with thirty modes. The edge is always at \qty{121}{°C}; the centre lags. (b) The temperature at the centre against time (accent), with only the first mode (dashed). The two agree to within \qty{0.2}{°C} after \qty{30}{min}, and the centre reaches \qty{115}{°C} at \qty{69}{min} (dot). In the moving figure, move the time from \qty{1}{min} to \qty{100}{min} and read the temperature at the centre and halfway out.
:::

::: check chk:bsl-chain-cylinder
1. A chain is \qty{1.20}{m} long. Find its two lowest frequencies.
2. The can of @ex:bsl-can is replaced by one twice as wide, filled with the same purée. How long does its centre take to reach \qty{115}{°C}?
3. Why does the first mode of @eq:bsl-cylinder-heat start with a coefficient above $1$, when the starting gap is $\theta_0$ everywhere?
:::
