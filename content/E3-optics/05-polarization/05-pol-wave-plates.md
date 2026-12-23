---
title: Wave plates
---

Stick a few strips of clear tape on a glass slide, some over others, and hold the slide between two crossed polarizers. The tape is clear in daylight, but now it glows yellow, purple and blue. The colours come from the phase difference of @sec:pol-birefringence, which a thin layer of a birefringent material puts between two waves. This section uses that phase on purpose, to change one state of polarization into another.

## A plate cut for one phase

A plate of a crystal with the optic axis in its faces, made for a chosen phase difference $\Gamma$, is a **wave plate**, also called a retarder. Its Jones matrix with the fast axis along $x$ is $\mathsf{W}(\Gamma)$ of @eq:pol-plate-matrix. With the fast axis at the angle $\theta$, it is $\mathsf{R}(\theta)\,\mathsf{W}(\Gamma)\,\mathsf{R}(-\theta)$, as for any turned element (@sec:pol-jones).

Two plates are common. A quarter-wave plate has $\Gamma = 90^\circ$, so its slow wave leaves a quarter of a period behind the fast wave. A half-wave plate has $\Gamma = 180^\circ$, and with the fast axis along $x$ their matrices are
$$ \mathsf{W}(90^\circ) = \begin{pmatrix} 1 & 0 \\ 0 & -i \end{pmatrix} , \qquad \mathsf{W}(180^\circ) = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} . $$ {#eq:pol-qwp-hwp}
A phase of a whole number of waves more acts the same at one wavelength. So a plate of quartz \qty{17.5}{\micro m} thick and a plate \qty{997.5}{\micro m} thick are both quarter-wave plates at \qty{632.8}{nm}. The thin plate is a zero-order plate, and the thick one is a multi-order plate.

## Linear light to circular light

Send linear light at $45^\circ$ into a quarter-wave plate with its fast axis along $x$ (@fig:pol-quarter-wave). The light has equal parts along the fast and the slow axes, in step. The plate holds the slow part back by a quarter of a period:
$$ \mathsf{W}(90^\circ)\,\frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ 1 \end{pmatrix} = \frac{1}{\sqrt{2}}\begin{pmatrix} 1 \\ -i \end{pmatrix} . $$
By @tbl:pol-jones-vectors this is left circular light, and linear light at $-45^\circ$ leaves right circular. The plate does not absorb any of the light, so a circle of the same irradiance leaves it.

::: figure fig:pol-quarter-wave {fig=e3-05-quarter-wave width=1}
A quarter-wave plate with its fast axis along $x$, seen by the receiver. (a) Linear light at $45^\circ$ in front of the plate. Its parts along the fast axis and the slow axis are equal and in step. (b) The plate holds the slow part back by a quarter of a period. (c) Behind the plate the tip of $\mathbf{E}$ goes round a circle anticlockwise, so the light is left circular.
:::

The same plate works in reverse: circular light that enters it leaves linear at $\pm 45^\circ$ to the fast axis. A polarizer behind the plate then tells right from left: one handedness passes and the other is stopped. The eye of the mantis shrimp works this way, as @sec:pol-nature shows.

Between these two cases the light is elliptical. @fig:pol-plate-states shows the state behind a plate for $\Gamma$ from $0$ to $180^\circ$, with linear light at $45^\circ$ in front. The output is $(1,\ e^{-i\Gamma})/\sqrt{2}$, so $\delta = -\Gamma$. The tip draws a line, then an ellipse, a circle, another ellipse, and last a line at $-45^\circ$.

::: figure fig:pol-plate-states {fig=e3-05-plate-states width=1}
The state behind a plate with its fast axis along $x$, for linear light at $45^\circ$ in front of it, as the receiver sees it. From left to right, $\Gamma = 0$, $45^\circ$, $90^\circ$, $135^\circ$ and $180^\circ$. The light is linear at $45^\circ$, then left elliptical, left circular and left elliptical, and last linear at $-45^\circ$. The arrows show the sense of the tip.
:::

::: example ex:pol-qwp-colour (A quarter-wave plate in yellow light)
A zero-order plate of quartz, \qty{17.5}{\micro m} thick, is a quarter-wave plate at \qty{632.8}{nm}. Linear light of \qty{589.3}{nm} at $45^\circ$ to its fast axis falls on it. How circular is the light behind it? Find the largest and the smallest irradiance behind a polarizer that turns behind the plate.

*Estimate.* The wavelength is \qty{7}{\%} shorter and $\lvert\Delta n\rvert$ is a little larger. So the phase is about \qty{8}{\%} larger than $90^\circ$, near $97^\circ$. The light is nearly circular, so a turning polarizer behind it passes a little more or less than half.

*Solution.* @eq:pol-retardance with $\lvert\Delta n\rvert = 0.00910$ from @tbl:pol-indices gives $\Gamma/2\pi = 0.00910 \times 17.5 \times 10^{-6}/589.3 \times 10^{-9} = 0.270$ waves, so $\Gamma = 97.3^\circ$. The output is $(1,\ e^{-i\Gamma})/\sqrt{2}$. A polarizer along $\mathbf{u} = (\cos\varphi,\ \sin\varphi)$ passes $\lvert \mathbf{u}\cdot\mathbf{J} \rvert^2 = \tfrac12(1 + \sin 2\varphi\cos\Gamma)$ of the light. So it passes between $\tfrac12(1 - \lvert\cos\Gamma\rvert) = 0.437$ and $\tfrac12(1 + \lvert\cos\Gamma\rvert) = 0.563$.

*Check.* For $\Gamma = 90^\circ$ the two limits meet at $\tfrac12$, as they must for circular light. The axes of the ellipse are at $\pm 45^\circ$, with the ratio $\sqrt{0.437/0.563} = 0.88$. A zero-order plate stays close to its design over a range of colours. The multi-order plate of \qty{997.5}{\micro m} gives 15.40 waves at \qty{589.3}{nm}, so at this colour it is closer to a half-wave plate than to a quarter-wave plate.
:::

## A half-wave plate turns linear light

The matrix $\mathsf{W}(180^\circ)$ changes the sign of $E_y$ and keeps $E_x$. It is a mirror for the direction of $\mathbf{E}$, with the fast axis as the line of the mirror. With the fast axis at $\theta$, the matrix is
$$ \mathsf{R}(\theta)\,\mathsf{W}(180^\circ)\,\mathsf{R}(-\theta) = \begin{pmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{pmatrix} . $$ {#eq:pol-half-wave}
It sends linear light at the angle $\alpha$ to linear light at $2\theta - \alpha$. So a half-wave plate turns linear light without loss, and the light turns by twice the angle by which the plate turns. With $\theta = 22.5^\circ$ it turns light along $x$ to $45^\circ$. Laser labs use such plates to set the polarization of a beam. The plate also turns right circular light into left circular light, as any mirror changes a handedness.

## Colours between polarizers

Put a plate with its fast axis at $\theta$ between crossed polarizers along $x$ and $y$. The product of the three matrices gives the fraction that passes, as @der:pol-crossed-plate shows:
$$ T = \sin^2 2\theta\,\sin^2\frac{\Gamma}{2} . $$ {#eq:pol-crossed-plate}
The plate is dark when its axes lie along those of the polarizers, at $\theta = 0$ or $90^\circ$. It is brightest at $\theta = 45^\circ$, where $T = \sin^2(\Gamma/2)$.

::: derivation der:pol-crossed-plate (A plate between crossed polarizers)
Behind the first polarizer the light is $(1,\ 0)$. $\mathsf{R}(-\theta)$ sends it to $(\cos\theta,\ -\sin\theta)$, and $\mathsf{W}(\Gamma)$ to $(\cos\theta,\ -\sin\theta\,e^{-i\Gamma})$. The $y$ part after $\mathsf{R}(\theta)$ is
$$ J_y = \sin\theta\cos\theta\left(1 - e^{-i\Gamma}\right) . $$
The second polarizer keeps only $J_y$. With $\lvert 1 - e^{-i\Gamma} \rvert^2 = 2 - 2\cos\Gamma = 4\sin^2(\Gamma/2)$ and $2\sin\theta\cos\theta = \sin 2\theta$, the fraction $\lvert J_y \rvert^2$ is @eq:pol-crossed-plate.
:::

$\Gamma$ depends on the wavelength through $2\pi\lvert\Delta n\rvert d/\lambda$. In white light each colour passes its own fraction, and the light that passes has a colour (@fig:pol-colours). A plate with $\lvert\Delta n\rvert d = \qty{550}{nm}$ is a whole wave for green light. It stops the green and passes red and blue, so it looks magenta. Turn one polarizer by $90^\circ$, and each colour passes $1 - T$ instead: the plate looks green. The two colours are complementary, and together they make white.

::: figure fig:pol-colours {fig=e3-05-colours width=1}
The colours of a plate at $45^\circ$ between polarizers in white light, computed from @eq:pol-crossed-plate for a source with equal power at every wavelength. (a) The fraction $\sin^2(\pi\lvert\Delta n\rvert d/\lambda)$ that crossed polarizers pass, against the wavelength, for $\lvert\Delta n\rvert d = \qty{275}{nm}$ and \qty{550}{nm}. The plate of \qty{550}{nm} stops the green near \qty{550}{nm}. (b) The colour of the light that passes, against $\lvert\Delta n\rvert d$ from 0 to \qty{1600}{nm}, for crossed and for parallel polarizers.
:::

Stretched plastic is birefringent. Its long molecules line up along the stretch, so tape, food bags and clear rulers all have a fast and a slow axis. Plastic under stress behaves the same way, with $\Delta n$ in proportion to the stress, an effect called photoelasticity. Between crossed polarizers each part of a clear plastic object shows the colour of its own $\lvert\Delta n\rvert d$. Coloured bands crowd where the stress is large, as near the holes of a moulded ruler. Engineers once tested the shape of a bridge or a gear with a plastic model in this way. The lab of @sec:pol-malus-lab shows the colours with the screen of a laptop.

::: check chk:pol-wave-plates
1. Find the state of linear light along $x$ behind a quarter-wave plate with its fast axis along $x$, and behind one with its fast axis at $45^\circ$.
2. A half-wave plate has its fast axis at $30^\circ$. Linear light at $10^\circ$ falls on it. Find the direction of the light behind it.
3. A plate with $\Gamma = 60^\circ$ lies at $45^\circ$ between crossed polarizers. What fraction passes? What fraction passes if the plate is turned to $0^\circ$?
4. A plate looks yellow between crossed polarizers. What colour does it show between parallel polarizers?
:::
