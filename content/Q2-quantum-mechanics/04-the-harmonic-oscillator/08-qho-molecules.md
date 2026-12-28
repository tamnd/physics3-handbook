---
title: A real molecule
---

At the start we promised to repair a small error. The parabola of carbon monoxide has the step $\qty{2170}{cm^{-1}}$, and the measured first step is $\qty{2143}{cm^{-1}}$. The following ones are 2117 and 2090. In this section one more number puts this right. The same number then says how firmly the two atoms hold together, and where the ladder ends.

## The steps shrink

Look once more at the real well in @fig:qho-well. High up it is wider than the parabola. A new half wave finds more room there, so it costs less, and the levels move together. This departure from the parabola is called **anharmonicity**.

How does the correction grow with $n$? Take the next terms of the Taylor series, with $x^3$ and $x^4$. The mean of $x^4$ is known from @ex:qho-x4. It has the factor $2n^2 + 2n + 1$, and this is $2\,(n + \frac12)^2 + \frac12$. The term with $x^3$ gives the same power when it is done with care, as Chapter 11 shows. So the first correction goes with the square of $n + \frac12$:
$$ E_n = \hbar\omega\,\Bigl[\bigl(n + \tfrac12\bigr) - \chi\,\bigl(n + \tfrac12\bigr)^2\Bigr] . $$ {#eq:qho-anharmonic}
The small number $\chi$ (chi) belongs to the molecule. Subtract two neighbours, and you have the steps:
$$ E_{n+1} - E_n = \hbar\omega\,\bigl[1 - 2\chi\,(n + 1)\bigr] . $$ {#eq:qho-shrink}
Each step is smaller than the last one by the same amount, $2\chi\,\hbar\omega$. For carbon monoxide the spectrum gives $\chi = 0.00612$ [@huber1979]. The first step is then $2169.8 \times (1 - 0.0122) = \qty{2143.2}{cm^{-1}}$. Measured is 2143.3.

## Where the ladder ends

If the steps shrink all the time, they must reach zero at some height. @fig:qho-morse shows this. The straight line of @eq:qho-shrink meets zero at $n + 1 = 1/(2\chi) \approx 82$. So the bond has about 80 rungs. After the last one the atoms are free.

::: figure fig:qho-morse {fig=q2-04-morse width=1}
(a) The model well of @eq:qho-morse for carbon monoxide with every fifth level. Towards the top the levels crowd together. (b) The steps from $n$ to $n + 1$. The dots are measured up to $n = 19$ [@huber1979]. The solid line is @eq:qho-shrink, and the dashed line is the parabola.
:::

There is a model in which all this is exact. In 1929 Philip Morse solved the Schrödinger equation for the well
$$ U = D\,\bigl(1 - e^{-bx}\bigr)^2 $$ {#eq:qho-morse}
and found exactly the levels of @eq:qho-anharmonic, with $\chi = \hbar\omega/(4D)$ [@morse1929]. You met this well in @exr:qho-morse. $D$ is its depth. So two numbers from the lowest steps, $\hbar\omega$ and $\chi$, tell you how much energy breaks the bond:
$$ D = \frac{\hbar\omega}{4\chi} . $$ {#eq:qho-depth}

::: example ex:qho-depth (The strength of a bond from its first steps)
For carbon monoxide $\hbar\omega = \qty{0.2690}{eV}$ and $\chi = 0.00612$. So
$$ D = \frac{\qty{0.2690}{eV}}{4 \times 0.00612} = \qty{11.0}{eV} . $$
The measured depth is $\qty{11.2}{eV}$. We know the rungs at the bottom, and we have foretold the top within 2 %.

Hydrogen is a harder test, because it is light and its steps are large. With $\hbar\omega = \qty{0.546}{eV}$ and $\chi = 0.0276$ the model gives $D = \qty{4.95}{eV}$. Measured is $\qty{4.75}{eV}$, so the error is 4 %. The model is good, but it is a model. A real well does not know the formula of @eq:qho-morse.
:::

## Two steps at once

The weak band of the last sections has its place now too. From 0 to 2 the energy is $\hbar\omega\,(2 - 6\chi)$. This is less than two times the first step, by $2\chi\,\hbar\omega$. For carbon monoxide twice the first step is $\qty{4286.54}{cm^{-1}}$, and the band is at 4260.06. From the difference, $\qty{26.48}{cm^{-1}}$, you can compute $\chi$. Bands of this kind are called overtones, as in music. But a violin string gives overtones that are 2, 3 and 4 times the lowest tone. A molecule sings a little flat.

## A new atom, the same well

Now we can do the heavier molecule properly. In $\mathrm{^{13}CO}$ the well is the same, with the same $k$ and the same $D$. The frequency falls by the factor $\rho = \sqrt{6.8562/7.1724} = 0.97771$. And $\chi = \hbar\omega/(4D)$ falls by the same factor. So the correction $\chi\,\hbar\omega$ falls by $\rho^2$, @fig:qho-isotope.

::: example ex:qho-isotope (Carbon 13 to one part in 50 000)
In wave numbers $\hbar\omega$ becomes $2169.81 \times 0.97771 = \qty{2121.4}{cm^{-1}}$. The correction $\chi\,\hbar\omega = \qty{13.288}{cm^{-1}}$ becomes $13.288 \times 0.95591 = \qty{12.702}{cm^{-1}}$. So the first step is
$$ 2121.44 - 2 \times 12.702 = \qty{2096.04}{cm^{-1}} . $$
The lines in the HITRAN tables give $\qty{2096.07}{cm^{-1}}$ [@gordon2022]. The simple rule of @sec:qho-everywhere gave 2095.5.
:::

::: figure fig:qho-isotope {fig=q2-04-isotope width=1}
The band of carbon monoxide in the infrared, for (a) $\mathrm{^{12}CO}$ and (b) $\mathrm{^{13}CO}$. Both are computed for $\qty{300}{K}$. The arrows mark the steps of the swing. The heavy molecule also turns more slowly, so its lines stand a little closer.
:::

Cool stars have carbon monoxide in their outer layers, and both isotopes leave their lines in the light. Astronomers compare the strength of the lines, and so they learn how much carbon 13 the star has made.

## A bond grows longer when it is warm

One more effect of the real well meets you every day. In a parabola the mean of $x$ is zero in every state. The real well is steep on the left and flat on the right. So a swinging pair of atoms spends more time on the right.

::: derivation der:qho-longer (The mean length of a bond)
A stationary state has a constant $\langle p\rangle$. By @eq:wfn-ehrenfest the mean force on it is zero. Take the well of @eq:qho-morse near its bottom, $U \approx \frac12k\,(x^2 - bx^3)$. The force is $-kx + \frac32kbx^2$. Its mean is zero for
$$ \langle x\rangle = \tfrac32\,b\,\langle x^2\rangle . $$
With $\langle x^2\rangle$ from the parabola this is $\frac32\,b\,x_0^2\,(n + \frac12)$.
:::

In carbon monoxide $b = \qty{0.0230}{pm^{-1}}$ and $x_0 = \qty{4.76}{pm}$. So the bond is longer than $r_\mathrm{e}$ by $\qty{0.39}{pm}$ in the lowest state, and each step adds $\qty{0.78}{pm}$, or 0.7 %.

In a solid each atom sits in such a well between its neighbours. Warm it, and higher rungs fill. All the bonds get a little longer, and the whole body grows. This is why a bridge needs gaps for the summer. If all wells were parabolas, nothing would expand when it is heated.

::: check chk:qho-molecules
1. A molecule has the steps 1000, 980 and $\qty{960}{cm^{-1}}$. Find $\hbar\omega$ and $\chi$. About how many rungs has its ladder?
2. Why does the depth $D$ not change when you put a heavier isotope into the molecule? And why does the energy that breaks the molecule change all the same?
3. For a parabola $\langle x\rangle = 0$ in each state. What does @der:qho-longer say for a well that is flatter on the left than on the right?
:::
