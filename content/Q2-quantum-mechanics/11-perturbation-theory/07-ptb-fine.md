---
title: The fine structure of hydrogen
---

What did Chapter 8 leave out? Two things that you know already. The electron moves at about a hundredth of the speed of light, so Newton's kinetic energy is a little wrong. And the electron is a small magnet, but we never asked which magnetic field it feels. Both effects are tiny. Now you have the tool to calculate them.

## The speed

For a fast particle the kinetic energy is not $p^2/2m$. Relativity has $E^2 = p^2c^2 + m^2c^4$ for the energy with the rest energy $mc^2$ (@exr:dbw-fast-limit). So the kinetic energy is
$$ T = \sqrt{p^2c^2 + m^2c^4} - mc^2 = \frac{p^2}{2m} - \frac{p^4}{8m^3c^2} + \dots $$ {#eq:ptb-kinetic}
Here $m$ is the mass of the electron. The second term is our small term. It is always negative, so it pulls every level down.

::: derivation der:ptb-speed (The mean of the fourth power of the momentum)
*A trick.* In a state with the energy $E_n$ you have $\hat{p}^2/2m = E_n - U$. So $\hat{p}^4/4m^2$ has the mean value of $(E_n - U)^2$, and
$$ E_\mathrm{speed} = -\frac{1}{2mc^2}\,\langle(E_n - U)^2\rangle = -\frac{1}{2mc^2}\bigl(E_n^2 - 2E_n\langle U\rangle + \langle U^2\rangle\bigr) . $$

*Two mean values.* From @eq:hyd-parts, $\langle U\rangle = 2E_n$. With $U = -2E_\mathrm{R}/\rho$ and @eq:hyd-one-over-square,
$$ \langle U^2\rangle = 4E_\mathrm{R}^2\,\langle1/\rho^2\rangle = \frac{8E_\mathrm{R}^2}{n^3(2l + 1)} . $$

*Put together.* With $E_n = -E_\mathrm{R}/n^2$ and $E_\mathrm{R} = \frac12\alpha^2mc^2$ the result is
$$ E_\mathrm{speed} = -\frac{\alpha^2E_\mathrm{R}}{n^3}\left(\frac{2}{2l + 1} - \frac{3}{4n}\right) . $$ {#eq:ptb-speed}
:::

The scale is $\alpha^2E_\mathrm{R} = \qty{0.724}{meV}$, where $\alpha = 1/137$ is the [[fine-structure-constant]]. The states with a small $l$ go down most. They come closest to the proton, and there the electron is fastest. So 2s lies lower than 2p after this step.

May you use the simple mean value here? The level $n$ is shared by many states, so you need the right ones. The new term commutes with $\hat{L}^2$ and $\hat{L}_z$, since it has no preferred direction. By the rule of Section 5 the states with sharp $l$ and $m_l$ are the right ones.

## The magnet

Now sit on the electron. From there the proton runs around you. A charge on a circle is a current, and a current makes a magnetic field, @fig:ptb-inner-field. The faster it runs and the closer it is, the stronger the field. Written with the angular momentum of the electron,
$$ \mathbf{B} = \frac{\mu_0}{4\pi}\,\frac{e\,\mathbf{L}}{m\,r^3} . $$ {#eq:ptb-inner-field}

::: figure fig:ptb-inner-field {fig=q2-11-inner-field width=1}
(a) Seen from the proton, the electron runs around it. (b) Seen from the electron, the proton runs around, and its current makes a magnetic field $\mathbf{B}$ along $\mathbf{L}$. (c) The spin can stand with $\mathbf{L}$ or against it. The two cases have different energies.
:::

The spin of the electron is a magnet in this field. Its energy is $\frac{e}{m}\,\mathbf{S}\cdot\mathbf{B}$. But this comes out twice too large. An electron on a curved path is not at rest in any frame that keeps its axes. Relativity adds a slow turn of the axes, and this takes away exactly half. Llewellyn Thomas showed it in 1926, and we take the factor from him [@thomas1926]. The small term is
$$ \hat{H}' = \frac{e^2}{8\pi\varepsilon_0m^2c^2}\,\frac{1}{r^3}\;\hat{\mathbf{L}}\cdot\hat{\mathbf{S}} . $$ {#eq:ptb-spin-orbit}
This is the **spin-orbit coupling**.

How strong is the field? In a 2p state $\langle1/r^3\rangle = 1/24a_0^3$, and $L$ has the size $\hbar$. This gives $\qty{0.52}{T}$, as much as a strong permanent magnet at its surface. It is inside every hydrogen atom that is in a 2p state.

## The total angular momentum

The term $\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$ does not commute with $\hat{L}_z$ or with $\hat{S}_z$. The two arrows turn each other. But their sum stays,
$$ \hat{\mathbf{J}} = \hat{\mathbf{L}} + \hat{\mathbf{S}} . $$ {#eq:ptb-j}
This is the [total angular momentum]{.idx}. It is an angular momentum too, so it obeys the ladder of Chapter 7 with a number $j$ and the settings $m_j = -j, \dots, j$. Which values can $j$ have? The largest component along $z$ is $l + \frac12$, so there is a ladder with $j = l + \frac12$. Take its $2l + 2$ states away from the $2(2l + 1)$ states. What is left over are $2l$ states, one ladder with $j = l - \frac12$:
$$ j = l + \tfrac12 \quad\text{or}\quad j = l - \tfrac12 , \qquad \text{for } l = 0 \text{ only } j = \tfrac12 . $$ {#eq:ptb-j-values}
A level is written with $j$ as a small number: $2\mathrm{p}_{3/2}$ has $n = 2$, $l = 1$ and $j = \frac32$.

The square of the sum gives the coupling, by the same step as for two spins (@eq:spn-scalar):
$$ \hat{\mathbf{L}}\cdot\hat{\mathbf{S}} = \tfrac12\bigl(\hat{\mathbf{J}}^2 - \hat{\mathbf{L}}^2 - \hat{\mathbf{S}}^2\bigr) , \qquad \text{with the values}\quad \tfrac12\hbar^2l \quad\text{and}\quad -\tfrac12\hbar^2(l + 1) $$ {#eq:ptb-ls}
for $j = l + \frac12$ and $j = l - \frac12$. States with sharp $l$, $j$ and $m_j$ are the right ones for the coupling, and for the speed as well.

One mean value is missing, that of $1/r^3$. You get it from a balance of forces.

::: derivation der:ptb-cube (The mean of one over r cubed)
In a state with a sharp energy no mean value changes with time. This holds also for the momentum along $r$. So the mean force in and out must be zero (@eq:cmt-rate). The slope of the hill $\hbar^2l(l + 1)/2mr^2$ pushes out with $\hbar^2l(l + 1)/mr^3$. The attraction pulls in with $e^2/4\pi\varepsilon_0r^2$. In units of $a_0$ the balance is $l(l + 1)\langle1/\rho^3\rangle = \langle1/\rho^2\rangle$. With @eq:hyd-one-over-square
$$ \langle1/\rho^3\rangle = \frac{2}{n^3\,l(l + 1)(2l + 1)} \qquad (l \ge 1) . $$ {#eq:ptb-one-over-cube}
:::

With @eq:ptb-ls and @eq:ptb-one-over-cube the shift by the coupling is
$$ E_\mathrm{spin} = \frac{\alpha^2E_\mathrm{R}}{n^3}\times\begin{cases} \dfrac{1}{(l + 1)(2l + 1)} & j = l + \frac12 \\[2ex] -\dfrac{1}{l\,(2l + 1)} & j = l - \frac12 \end{cases} $$ {#eq:ptb-spin}

## The sum

Now add the two shifts. Try $l = 1$ and $j = \frac32$: the numbers are $-\frac23 + \frac16 = -\frac12$. For $l = 1$ and $j = \frac12$ they are $-\frac23 - \frac13 = -1$. In both cases the result is $-1/(j + \frac12)$, and this is so for every $l$. The two shifts depend on $l$, and their sum does not:
$$ E_\mathrm{fs} = -\frac{\alpha^2E_\mathrm{R}}{n^3}\left(\frac{1}{j + \frac12} - \frac{3}{4n}\right) . $$ {#eq:ptb-fine}
This is the **fine structure** of hydrogen.

For $l = 0$ there is no coupling, since $L = 0$. But the s states have a term of their own. An electron cannot be pinned down better than to about $\hbar/mc$, and so it feels the proton a little blurred. This lifts the s states by $\alpha^2E_\mathrm{R}/n^3$. Paul Dirac's equation of 1928 contains this term, the speed and the spin in one piece [@dirac1928]. We take the size from there. With it @eq:ptb-fine holds for $l = 0$ too, with $j = \frac12$.

::: example ex:ptb-fine (The level n = 2, piece by piece)
Find the shifts of 2s and 2p. Here $\alpha^2E_\mathrm{R}/n^3 = \qty{90.5}{\micro eV}$.

*Speed.* For 2s the bracket is $2 - \frac38$, and the shift is $-\qty{147.1}{\micro eV}$. For 2p it is $\frac23 - \frac38$, and the shift is $-\qty{26.4}{\micro eV}$.

*Magnet and blur.* 2s goes up by 90.5. The state $2\mathrm{p}_{3/2}$ goes up by $90.5/6 = 15.1$, and $2\mathrm{p}_{1/2}$ goes down by $90.5/3 = \qty{30.2}{\micro eV}$.

*Sum.* The states $2\mathrm{s}_{1/2}$ and $2\mathrm{p}_{1/2}$ come to $-\qty{56.6}{\micro eV}$, both of them. The state $2\mathrm{p}_{3/2}$ comes to $-\qty{11.3}{\micro eV}$.

*The splitting.* The distance is $\alpha^2E_\mathrm{R}/16 = \qty{45.3}{\micro eV}$. As a frequency this is $\qty{10.95}{GHz}$, in the range of microwaves. The measured value is $\qty{10.97}{GHz}$ [@kramida2026].
:::

::: figure fig:ptb-fine-tree {fig=q2-11-fine-tree width=1 interactive=ptb-fine}
The levels $n = 1$, 2 and 3 of hydrogen after each step of the theory. From left to right: Chapter 8, with the speed, with the coupling and the blur. Each level has its own scale. The number of states is written at each level. On the web page you switch the steps on and off, and the levels move onto the measured ones.
:::

So the energy depends on $n$ and $j$ only. The states 2s and 2p that shared a level in Chapter 8 still do, if they have the same $j$. This is why the red line looks double. Its two strong parts end on $2\mathrm{p}_{3/2}$ and on $2\mathrm{p}_{1/2}$.

::: figure fig:ptb-red-line {fig=q2-11-red-line width=1}
The seven parts of the red line of hydrogen. (a) The steps between the levels, drawn as arrows. A step changes $l$ by 1 and $j$ by 0 or 1. (b) The parts at their wavelengths. The height shows the strength. The curve is the sum when each part is as broad as in a lamp at room temperature.
:::

Look back at the size. The fine structure is only about $\alpha^2 = 5 \times 10^{-5}$ times the energy of the levels. This is where $\alpha$ got its name. Sommerfeld found the same formula in 1916 from ellipses and relativity, without any spin [@sommerfeld1916]. He knew neither the waves nor the spin, and it was a lucky hit. And it is not the end. In 1947 Willis Lamb and Robert Retherford found that $2\mathrm{s}_{1/2}$ lies about $\qty{1}{GHz}$ above $2\mathrm{p}_{1/2}$ [@lamb1947]. Today's value is $\qty{1.058}{GHz}$. You will see this in the lab. It needs a theory in which the electric field itself obeys quantum mechanics, and that is Volume Q4.

::: check chk:ptb-fine
1. Which values of $j$ does an electron with $l = 3$ have? How many states belong to each value? Test the sum.
2. Into how many levels does $n = 3$ split? Which one lies highest?
3. In the ion He⁺ the charge is twice as large. The levels grow with $Z^2$, and $(v/c)^2$ too. By which factor does the splitting of $n = 2$ grow?
:::
