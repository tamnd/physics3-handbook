---
title: A wave with a slowly changing length
---

A guess with a free number works well for one ground state. It is hard work for the level number 30. For such states there is another way, and it gets *better* as the number grows. In Chapter 2 you drew the waves of a wide well by eye: short where the well is deep, high where the particle is slow (@sec:sst-shape). Now you turn this drawing into a formula.

## The phase adds up

Where the potential is constant, a particle with the momentum $p$ has the wave $e^{ikx}$ with $k = p/\hbar$. On the way $\Delta x$ its phase grows by $k\,\Delta x$. Now let the potential change slowly. At each place the particle has its own momentum
$$ p(x) = \sqrt{2m\,\bigl(E - U(x)\bigr)} . $$ {#eq:vwk-momentum}
Cut the way into thin slices, as you did for the tail in a barrier (@eq:tnl-gamow). In each slice the phase grows by $p\,\Delta x/\hbar$. So the whole phase is an integral, the area under the curve of $p(x)$, divided by $\hbar$.

The height of the wave follows from the current. The density times the speed must be the same at every place, or particles would pile up. So the density goes with $1/p$, and the amplitude with $1/\sqrt{p}$ (@eq:sst-slow). Both together give
$$ \psi(x) \approx \frac{C}{\sqrt{p(x)}}\,\exp\left(\pm\frac{i}{\hbar}\int_{x_0}^{x}p(x')\,\mathrm{d}x'\right) . $$ {#eq:vwk-wkb}
This is the **WKB approximation**. The letters stand for Wentzel, Kramers and Brillouin, who found it in 1926. The plus sign is a wave to the right, and the minus sign is a wave to the left. The start $x_0$ of the integral is your choice.

::: figure fig:vwk-ramp {fig=q2-12-ramp width=1}
An electron of $\qty{10}{eV}$ runs up a ramp. (a) The potential. (b) The real part of its wave. The wave gets longer and higher. The dashed curves show the height $C/\sqrt{p}$. The exact wave and @eq:vwk-wkb differ by less than the thickness of the line.
:::

::: example ex:vwk-ramp (Up a gentle ramp)
An electron with $E = \qty{10}{eV}$ comes from the left. Over a distance of $\qty{5}{nm}$ the potential rises evenly from 0 to $\qty{6}{eV}$. How many wavelengths fit on the ramp, and how does the wave change?

*Phase.* For an electron $p/\hbar = \qty{5.123}{nm^{-1}} \times \sqrt{E - U}$, with $E - U$ in electronvolts. On the ramp $E - U$ falls from 10 to 4, by $\qty{1.2}{eV}$ in each nanometre. The integral of a square root gives
$$ \frac1\hbar\int p\,\mathrm{d}x = 5.123 \times \frac23 \times \frac{10^{3/2} - 4^{3/2}}{1.2} = 67.2 . $$
This is $67.2/2\pi = 10.7$ wavelengths.

*Length.* The wavelength grows from $\qty{0.388}{nm}$ to $\qty{0.613}{nm}$.

*Height.* The density grows by the factor $\sqrt{10/4} = 1.58$, and the amplitude by its root, 1.26.

*Read it.* You found all this with one integral. Nothing had to be solved.
:::

## Where does it come from?

::: derivation der:vwk-wkb (What is left out)
*Take it apart.* Write the wave as $\psi = A(x)\,e^{i\varphi(x)}$, with a real amplitude and a real phase. Take two derivatives:
$$ \psi'' = \bigl[A'' - A\,\varphi'^2 + i\,(2A'\varphi' + A\varphi'')\bigr]\,e^{i\varphi} . $$

*Compare.* The Schrödinger equation demands $\psi'' = -\dfrac{p^2}{\hbar^2}\psi$. So the imaginary part must vanish, and the real part must give $-Ap^2/\hbar^2$.

*Imaginary part.* Multiply $2A'\varphi' + A\varphi'' = 0$ by $A$. The left side becomes the derivative of $A^2\varphi'$. So $A^2\varphi'$ is constant. This is the current.

*Real part.* $A'' - A\varphi'^2 = -Ap^2/\hbar^2$. If the amplitude changes slowly, $A''$ is small. Leave it out, and $\varphi' = p/\hbar$. The phase is the integral of $p/\hbar$, and $A \propto 1/\sqrt{p}$.
:::

So only one term was left out, the curvature of the amplitude. When is this allowed? The amplitude changes together with the wavelength. So the rule must be that the wavelength changes little on the way of one wave. In numbers:
$$ \frac{1}{2\pi}\left|\frac{\mathrm{d}\lambda}{\mathrm{d}x}\right| \ll 1 . $$ {#eq:vwk-slow}
On the ramp of the example the left side is 0.004 at the foot and 0.015 at the top. Both are small, and the formula is good.

It is not the height of the ramp that counts, but its steepness. A step of $\qty{6}{eV}$ that rises at once sends 5 percent of the electrons back, although they have enough energy (@eq:tnl-step-rt). A solution by computer shows what a ramp of the same height does. If it is $\qty{1}{nm}$ long, about 4 electrons in 10 000 come back. At $\qty{5}{nm}$ it is 2 in 100 000. In the WKB wave there is no reflection at all. A slow change turns nothing around.

You know this from other waves. The horn of a trumpet widens slowly, so the sound gets out. A tube that ends at once sends most of it back.

## Where it breaks

Close to a turning point the particle gets slow. There $p$ goes to zero, the wavelength grows beyond all limits, and the amplitude $1/\sqrt{p}$ does the same. The condition @eq:vwk-slow fails, however gentle the slope is.

Beyond the turning point the kinetic energy is negative, and $p$ is imaginary. Write $p = i\hbar\kappa$ with the $\kappa(x)$ of Chapter 3. The same steps now give a tail in place of a wave:
$$ \psi(x) \approx \frac{D}{\sqrt{\kappa(x)}}\,\exp\left(-\int_{x_2}^{x}\kappa(x')\,\mathrm{d}x'\right) . $$ {#eq:vwk-tail}
The exponential function is the one from Chapter 3. New is the factor $1/\sqrt{\kappa}$ in front. It will matter in @sec:vwk-tunnel.

::: figure fig:vwk-turning {fig=q2-12-turning width=1}
A wave that runs up an even slope and turns back at $x_2$. Black: the exact wave. Red and dashed: the WKB wave on the left and the WKB tail on the right. Both are good at a distance, and both grow without limit at the turning point. The bar shows the length $\ell$ of @eq:vwk-soft-length.
:::

@fig:vwk-turning shows both pieces together with the exact wave. The failure is loud, but it is local. Half a wave away from $x_2$ the curves are hard to tell apart. So the pieces are fine, and only the bridge between them is missing. The next section builds it.

::: check chk:vwk-wkb
1. An electron runs over a shallow valley. In the valley its kinetic energy is four times as large as outside. How do the wavelength and the density change there?
2. A marble rolls in a wide bowl. Its wavelength is about $10^{-32}\ \unit{m}$. What does @eq:vwk-slow say about the bowl?
3. Why is there no reflected wave in @eq:vwk-wkb, although the potential changes?
:::
