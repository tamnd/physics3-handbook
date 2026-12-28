---
title: Mean values from the ladder
---

How far does a particle in the state $n = 7$ stray from the middle? The direct way is an integral over $x^2$ times the square of a polynomial of degree 7. The ladder gives the answer for all $n$ at once, without an integral. It also tells you which light the molecule can take.

## Place and momentum on the ladder

Add the two operators of @eq:qho-ladder, and the derivative drops out. Subtract them, and $\xi$ drops out. So place and momentum are sums of a step up and a step down:
$$ x = \frac{x_0}{\sqrt2}\,\bigl(\hat{a} + \hat{a}^\dagger\bigr) , \qquad \hat{p} = \frac{i\hbar}{\sqrt2\,x_0}\,\bigl(\hat{a}^\dagger - \hat{a}\bigr) . $$ {#eq:qho-xp}
Let $x$ act on a state. By @eq:qho-roots two neighbours appear:
$$ x\,\psi_n = \frac{x_0}{\sqrt2}\,\bigl(\sqrt n\;\psi_{n-1} + \sqrt{n + 1}\;\psi_{n+1}\bigr) . $$ {#eq:qho-neighbours}
Now every mean value is a matter of counting. Two different states have no overlap, and each state has the norm 1 (@eq:sst-orthonormal). So an integral over $\psi_m\psi_k$ is 1 or 0.

Take the mean position first. In $\int\psi_n\,x\,\psi_n\,\mathrm{d}x$ the state $\psi_n$ meets only its neighbours, never itself. So $\langle x\rangle = 0$. For the same reason $\langle p\rangle = 0$.

::: derivation der:qho-spreads (The two spreads)
The mean of $x^2$ is the integral of $(x\psi_n)^2$. Square @eq:qho-neighbours. The mixed term has the integral 0, and the two squares give 1 each, times their factors:
$$ \langle x^2\rangle = \tfrac12x_0^2\,\bigl(n + (n + 1)\bigr) = \bigl(n + \tfrac12\bigr)\,x_0^2 . $$
For the momentum one integration by parts moves one $\hat{p}$ to the other side, and $\langle p^2\rangle$ is the integral of $|\hat{p}\psi_n|^2$. The minus sign in @eq:qho-xp stands before a mixed term, which gives 0 again. So
$$ \langle p^2\rangle = \frac{\hbar^2}{2x_0^2}\,\bigl(n + (n + 1)\bigr) = \bigl(n + \tfrac12\bigr)\,\frac{\hbar^2}{x_0^2} . $$
:::

Both means are zero, so these are the squares of the spreads. Multiply them and take the root. The length $x_0$ drops out:
$$ \Delta x\,\Delta p = \bigl(n + \tfrac12\bigr)\,\hbar . $$ {#eq:qho-product}
In the lowest state this is $\hbar/2$, the smallest value that nature allows. Each step adds one $\hbar$.

For carbon monoxide the length of the bond has a spread of $\qty{3.37}{pm}$ in the lowest state and of $\qty{5.83}{pm}$ in the state $n = 1$. That is 3 % and 5 % of the bond. The motion is not slow either. In the lowest state the two atoms move towards or away from each other with a speed whose spread is $\qty{1.4}{km/s}$.

## Half and half

What share of the energy is in the motion, and what share in the spring? With $x_0^2 = \hbar/(m\omega)$ the two means give
$$ \frac{\langle p^2\rangle}{2m} = \tfrac12m\omega^2\langle x^2\rangle = \tfrac12\bigl(n + \tfrac12\bigr)\,\hbar\omega . $$ {#eq:qho-half}
In every state each of them has half of the energy. The ball on a spring has the same rule, if you take the mean over one swing. Even its $\langle x^2\rangle$ is the same, $\frac12A_n^2$ with the turning point of @eq:qho-turning. A state does not swing, but its means are those of a ball that does.

@fig:qho-phase draws this. One axis is the place, the other the momentum. A ball on a spring runs around an ellipse in this plane. In units of $x_0$ and $\hbar/x_0$ the ellipse is a circle with the radius $\sqrt{2n + 1}$. Its area is $2\pi\hbar\,(n + \frac12) = h\,(n + \frac12)$. So from one state to the next the area grows by exactly one $h$. Before there was a wave equation, physicists found levels in this way. They allowed only orbits whose area was a whole number of $h$. For the oscillator they missed only the half.

::: figure fig:qho-phase {fig=q2-04-phase width=1}
(a) Place and momentum of a ball with the energies $E_0$ to $E_4$. The ring between two neighbours always has the area $h$. (b) The two spreads of the states, $\Delta x/x_0$ and $\Delta p\,x_0/\hbar$. They are equal and grow as $\sqrt{n + \frac12}$. The dashed line shows $\sqrt n$.
:::

::: example ex:qho-x4 (The mean of the fourth power)
Later you will need the mean of $x^4$, for a spring that is not exactly a parabola. It is the integral of $(x^2\psi_n)^2$. So let $x$ act twice, and write only the factors:
$$ x^2\,\psi_n = \tfrac12x_0^2\,\Bigl(\sqrt{n(n - 1)}\;\psi_{n-2} + (2n + 1)\,\psi_n + \sqrt{(n + 1)(n + 2)}\;\psi_{n+2}\Bigr) . $$
The term with $\psi_n$ has two sources: up and then down, with the factor $n + 1$, and down and then up, with the factor $n$. Now square the three factors and add them:
$$ \langle x^4\rangle = \tfrac14x_0^4\,\bigl(n(n - 1) + (2n + 1)^2 + (n + 1)(n + 2)\bigr) = \tfrac34x_0^4\,\bigl(2n^2 + 2n + 1\bigr) . $$ {#eq:qho-x4}
For $n = 0$ it is $\frac34x_0^4$. With $s = x_0/\sqrt2$ this is $3s^4$, as it must be for a Gaussian.
:::

## Which steps light can take

In the opening of the chapter the molecule took one step of $\qty{0.27}{eV}$. Why did it not take two at a time, with a photon of $\qty{0.53}{eV}$? The levels by themselves do not forbid it.

The electric field of the light pulls at the two charged ends. Its push on the wave function is proportional to $x$. A wave $\psi_n$ that is pushed in this way becomes a little of $x\,\psi_n$. Then @eq:qho-neighbours says what comes in: $\psi_{n-1}$ and $\psi_{n+1}$, and nothing else. So light moves a particle on a spring by one step up or one step down:
$$ n \to n \pm 1 . $$ {#eq:qho-rule}
In Chapter 2 the number $n$ did not change when light lifted an electron in a thin layer (@eq:sst-photon). There the light lifted the electron out of a bond and did not push it along $x$. Here it does push along $x$, and the number must change.

@fig:qho-table shows the same as a table. The entry in the row $m$ and the column $n$ is the integral of $\psi_m\,x\,\psi_n$. Only the places next to the diagonal are filled. The strength of a step goes with the square of its entry, so with the larger of the two numbers. The step from 1 to 2 is twice as strong as the step from 0 to 1.

::: figure fig:qho-table {fig=q2-04-table width=1}
Two tables for the states from 0 to 5. The entry in the row $m$ and the column $n$ is (a) the integral of $\psi_m\,x\,\psi_n$ in units of $x_0$, (b) the integral of $\psi_m\,x^2\,\psi_n$ in units of $x_0^2$. Empty places are exactly zero.
:::

Is this true for the real molecule? Nearly. Carbon monoxide has a weak band near $\qty{4260}{cm^{-1}}$, where molecules go from 0 to 2 in one step. It is 130 times weaker than the first band [@maki1992]. A perfect spring that is pushed exactly in proportion to $x$ would not have it at all. So the weak band tells us two things. The well is not exactly a parabola, and the charges at the two ends do not grow evenly with $x$. How light pushes a wave, and how fast, is the subject of Chapter 13. The rule stays.

::: check chk:qho-means
1. A particle on a spring has $\Delta x = 1.58\,x_0$ in one of the states. Which state is it, and what is $\Delta p$?
2. Find the integral of $\psi_4\,x\,\psi_3$, and the integral of $\psi_5\,x\,\psi_3$.
3. A friend says: "In the lowest state the atoms have only potential energy, because they are at rest." Correct him with numbers for carbon monoxide.
:::
