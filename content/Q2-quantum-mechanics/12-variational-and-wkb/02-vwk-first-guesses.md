---
title: First guesses
---

A new method should first be tried where you can check it. So let us guess the ground state of a box and of hydrogen, as if we had never seen the true ones. The method needs three steps. Choose a function with the right general shape. Calculate its mean energy. If the function has a free number, turn it until the energy is lowest.

## A trick for the kinetic energy

The mean energy has two parts. The potential part is an integral of $U(x)$ over the density. The kinetic part contains the second derivative of the guess, and guesses often have corners. A better form comes from an integration by parts:
$$ -\frac{\hbar^2}{2m}\int\phi\,\phi''\,\mathrm{d}x = \frac{\hbar^2}{2m}\int(\phi')^2\,\mathrm{d}x . $$ {#eq:vwk-kinetic}
The term at the ends is zero, because $\phi$ is zero there. This holds for a real function, and we need no others for a ground state.

The new form has a meaning that you can see. The kinetic energy sits in the slopes. A steep wave function costs kinetic energy, and a flat one costs none. The ground state is the best deal between two wishes. The particle wants to be where the potential is low, and it wants to have gentle slopes.

## A parabola in a box

A guess for the box must be zero at both walls, and it should have one hump in the middle. The simplest function of this kind is a parabola.

::: example ex:vwk-parabola (A parabola in a box)
Take $\phi = x(L - x)$ for a box of the length $L$. Find its mean energy, and compare it with the exact level.

*Norm.* $\int_0^Lx^2(L - x)^2\,\mathrm{d}x = L^5\left(\frac13 - \frac12 + \frac15\right) = \frac{L^5}{30}$.

*Slopes.* $\phi' = L - 2x$, and $\int_0^L(L - 2x)^2\,\mathrm{d}x = \frac{L^3}{3}$.

*Energy.* The fraction of the two is $10/L^2$, so
$$ \langle E\rangle = \frac{\hbar^2}{2m}\,\frac{10}{L^2} . $$
The exact level has $\pi^2 = 9.870$ in place of 10 (@eq:sst-box).

*Compare.* $10/\pi^2 = 1.0132$. The guess is 1.3 percent too high.

*Read it.* You found the ground state of a box without a sine and without a differential equation. As a by-product you know now that $\pi^2$ is smaller than 10.
:::

::: figure fig:vwk-guesses {fig=q2-12-guesses width=1}
Three guesses for a box, in red, and the exact ground state, in black. All are normalized. Below each one stands its mean energy in units of $E_1$. (a) The parabola. (b) A tent. (c) A bell with flat ends, $x^2(L - x)^2$. The tent and the bell have the same energy, and both are poor, for different reasons.
:::

@fig:vwk-guesses compares three guesses. The tent has a sharp top. The bell starts with a flat piece at each wall, and it must be steep further in. By chance both have the energy $12/\pi^2 = 1.216$ in units of $E_1$. The parabola has none of these faults.

How good is the parabola as a *state*? The overlap with the exact one gives a share of 0.9986 (@eq:sst-overlap). The largest wrong part is $\psi_3$ with a share of 0.0014. The state 2 is absent, because the parabola is symmetric about the middle. So a share of about one thousandth is wrong, and it costs one hundredth of the energy, because $E_3 = 9E_1$.

## Hydrogen with the wrong curve

Now a guess with a free number. For hydrogen the true ground state is $e^{-r/a_0}$ (@eq:hyd-ground). Pretend that you do not know it, and try a bell curve, a Gaussian. Many people would do so, because a Gaussian is easy to integrate.

::: example ex:vwk-gauss (A Gaussian for hydrogen)
Take $\phi = e^{-\alpha r^2/a_0^2}$ with a free number $\alpha$. Find the lowest mean energy.

*Kinetic energy.* The slope is $-2\alpha r\phi/a_0^2$. With the shells $4\pi r^2\,\mathrm{d}r$ the integrals give $\langle T\rangle = 3\alpha E_\mathrm{R}$. A narrow cloud has a large $\alpha$ and a large kinetic energy.

*Potential energy.* The mean of $1/r$ is $\sqrt{8\alpha/\pi}/a_0$, so $\langle U\rangle = -2\sqrt{8\alpha/\pi}\,E_\mathrm{R}$. A narrow cloud is closer to the proton.

*Best value.* The sum is $E_\mathrm{R}\left(3\alpha - 2\sqrt{8\alpha/\pi}\right)$. Set the derivative to zero: $3 = \sqrt{8/(\pi\alpha)}$, so $\alpha = 8/(9\pi) = 0.283$.

*Energy.* Put it in:
$$ \langle E\rangle = -\frac{8}{3\pi}\,E_\mathrm{R} = -0.849\,E_\mathrm{R} = -\qty{11.5}{eV} . $$

*Read it.* The true value is $-\qty{13.6}{eV}$. The guess lies 15 percent higher, on the correct side.
:::

::: figure fig:vwk-gauss {fig=q2-12-gauss width=1 interactive=vwk-guess}
A Gaussian as a guess for hydrogen. (a) The mean energy against the free number $\alpha$. The lowest point lies above the true level (red line). (b) The best Gaussian (red) and the true ground state (black). The Gaussian is too low at the proton and too low far outside. On the web page you change the width and the shape of the guess yourself.
:::

A free number is a good thing, but it can only choose the best of a *family*. No Gaussian has the right shape, so no $\alpha$ can lead to $-\qty{13.6}{eV}$. If the true state belongs to the family, the method finds it. Try the family $e^{-r/s}$ with the free length $s$, and out comes $s = a_0$ with the exact level.

## Where is a guess wrong?

What is wrong with the best Gaussian? @fig:vwk-gauss (b) shows two faults. The true state has a sharp tip at the proton, called a **cusp**. The Gaussian is round there, and its density at the proton is only 0.24 of the true one. And far outside the Gaussian falls off much too fast. The true electron is found beyond $5a_0$ in 28 of 10 000 cases, and the Gaussian gives 3 in a million.

Here you knew the truth. Can you also find the faults of a guess when nobody knows the true state? You can. A true state satisfies $\hat{H}\psi = E\psi$. So the fraction
$$ E_\mathrm{loc}(\mathbf{r}) = \frac{\hat{H}\phi}{\phi} $$ {#eq:vwk-local}
has the same value $E$ at every place, if $\phi$ is a true state. For a guess it changes from place to place. It is called the local energy, and its mean over the density $|\phi|^2$ is the mean energy $\langle E\rangle$.

::: figure fig:vwk-local {fig=q2-12-local width=1}
The local energy of the best Gaussian for hydrogen. For the true state it would be the red line. It shows where the guess is bad: close to the proton, and far outside. The grey curve shows where the electron is found.
:::

For the Gaussian the local energy is
$$ E_\mathrm{loc} = E_\mathrm{R}\left(6\alpha - \frac{4\alpha^2r^2}{a_0^2} - \frac{2a_0}{r}\right) . $$
@fig:vwk-local shows it. Close to the proton it plunges to $-\infty$. The potential does so, and a round top has no kinetic energy to set against it. The cusp of the true state has exactly this job. In between, from about $0.7a_0$ to $2.5a_0$, it stays within $\qty{9}{eV}$ of the true level. So the figure tells you what to improve, and you need no knowledge of the truth for it.

::: check chk:vwk-first-guesses
1. Why can you not take $\phi = 1$, a constant, as a guess for the box? What does @eq:vwk-kinetic say about its energy, and why does the theorem not fail?
2. The best value of a free number makes the mean energy lowest. Does it also make the overlap with the true state largest?
3. The local energy of $\phi = x(L - x)$ in a box is $\dfrac{\hbar^2}{m\,x(L - x)}$. Where is the guess too low in energy, and where too high?
:::
