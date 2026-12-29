---
title: Helium
---

In helium the truth is not known in closed form, so now the method has to work for its living. The atom is a good place to learn how physicists make a guess. Each new guess will contain one idea about what the two electrons do.

## Three kinds of energy

The nucleus has the charge $2e$ and stays at rest in the middle. The two electrons have the distances $r_1$ and $r_2$ from it, and the distance $r_{12}$ from each other, @fig:vwk-helium-atom. The energy operator has five terms of three kinds:
$$ \hat{H} = \hat{T}_1 + \hat{T}_2 - \frac{Ze^2}{4\pi\varepsilon_0r_1} - \frac{Ze^2}{4\pi\varepsilon_0r_2} + \frac{e^2}{4\pi\varepsilon_0r_{12}} , \qquad Z = 2 . $$ {#eq:vwk-helium}
Two terms are motion, two are attraction, and one is repulsion. Without the last term the problem would be two separate atoms with one electron each. The last term ties the electrons together, and this makes an exact solution impossible.

::: figure fig:vwk-helium-atom {fig=q2-12-helium-atom width=1}
(a) The three distances in a helium atom. (b) One electron sees the nucleus through the cloud of the other one. Close to the nucleus it feels almost the full charge 2, and far outside it feels the charge 1.
:::

In Chapter 11 each electron sat in the 1s state of a nucleus with the charge 2 (@ex:ptb-helium). The mean energy of this state is $-\qty{74.8}{eV}$. You can now say what this number was. It is the mean energy of a guess, so it had to lie above the true value.

## One free number

Each electron covers the nucleus a little from the other. So each of them feels a charge that is smaller than 2. How much smaller? Do not decide it, leave it open. Let both electrons sit in the 1s state of a nucleus with a free charge $\zeta$:
$$ \phi = e^{-\zeta r_1/a_0}\,e^{-\zeta r_2/a_0} . $$ {#eq:vwk-one-charge}
The function is symmetric in the two places. So the two spins have to be opposite, as Chapter 10 demands (@eq:idp-full). The number $\zeta$ belongs to the *guess*. The nucleus in the energy operator keeps its true charge $Z = 2$.

::: derivation der:vwk-helium (The three parts of the energy)
*Motion.* In a hydrogen atom $\langle T\rangle = E_\mathrm{R}$. The cloud with $\zeta$ is a hydrogen cloud whose lengths are all divided by $\zeta$. Slopes grow by $\zeta$, and the kinetic energy by $\zeta^2$. For two electrons this is $2\zeta^2E_\mathrm{R}$.

*Attraction.* In hydrogen it is $-2E_\mathrm{R}$ (@eq:hyd-balance). Here $1/r$ is $\zeta$ times larger in the mean, and the nucleus has $Z$ charges. Two electrons give $-4Z\zeta E_\mathrm{R}$.

*Repulsion.* Equation @eq:ptb-helium holds for two clouds of the charge $\zeta$ as well. It gives $\frac54\zeta E_\mathrm{R}$.
:::

The sum is a parabola in $\zeta$, @fig:vwk-helium-energy:
$$ \langle E\rangle = E_\mathrm{R}\left(2\zeta^2 - 4Z\zeta + \tfrac54\zeta\right) . $$ {#eq:vwk-helium-energy}
Its lowest point is where the derivative is zero, $4\zeta - 4Z + \frac54 = 0$:
$$ \zeta = Z - \tfrac{5}{16} , \qquad \langle E\rangle = -2\zeta^2E_\mathrm{R} . $$ {#eq:vwk-best-charge}

::: figure fig:vwk-helium-energy {fig=q2-12-helium-energy width=1}
(a) The three parts of the mean energy of helium against the charge $\zeta$ of the guess. (b) Their sum near the lowest point. The dashed line marks $\zeta = 2$, the guess of Chapter 11. The red line is the measured value.
:::

::: example ex:vwk-helium (The best charge of helium)
Find the best $\zeta$ for helium, the energy, and the energy that removes one electron.

*Charge.* $\zeta = 2 - \frac{5}{16} = 1.6875$.

*Energy.* $-2 \times 1.6875^2 \times \qty{13.606}{eV} = -\qty{77.5}{eV}$. The measured value is $-\qty{79.0}{eV}$. The error is 1.9 percent, and it was 5 percent in Chapter 11.

*The parts.* Motion gives $\qty{77.5}{eV}$, attraction $-\qty{183.7}{eV}$ and repulsion $\qty{28.7}{eV}$. The total potential energy is $-\qty{155.0}{eV}$, twice the kinetic energy with a minus sign. The rule of Chapter 8 holds here too.

*One electron out.* What remains is an ion with one electron, and its energy is known exactly: $-4 \times \qty{13.606}{eV} = -\qty{54.4}{eV}$. The difference is $77.5 - 54.4 = \qty{23.1}{eV}$. Measured are $\qty{24.6}{eV}$ [@kramida2026].

*Read it.* The error is $\qty{1.5}{eV}$ in both cases. For the whole atom this is 2 percent, and for the difference it is 6 percent. Chemistry lives on such small differences of large numbers, so it needs good guesses.
:::

What does 1.69 tell you? Each electron covers $\frac{5}{16}$ of a charge from the other one, about a third. If the other electron sat exactly at the nucleus, it would cover a whole charge. If it were far outside, it would cover nothing. A third is in between. But 1.69 is no property of the nucleus, and nobody can measure it as a charge. It is the best number for *this* shape of the guess.

## Give the electrons more freedom

How do you improve a guess? Ask what the electrons would like to do and are not allowed to.

*Different sizes.* Both electrons have the same cloud so far. Suppose that one is close to the nucleus while the other is further out. Then they would meet less often. So give them two charges, $\zeta_1$ and $\zeta_2$. Electrons are identical, so the function must not say which of them is outside. Add the state with the two places swapped:
$$ \phi = e^{-(\zeta_1r_1 + \zeta_2r_2)/a_0} + e^{-(\zeta_2r_1 + \zeta_1r_2)/a_0} . $$ {#eq:vwk-two-charges}
A computer finds the lowest energy at $\zeta_1 = 2.18$ and $\zeta_2 = 1.19$. So one electron sits deep inside, closer than it would without the other one. The outer one feels little more than a single charge. The energy is $-\qty{78.25}{eV}$.

*Keep away from each other.* In both guesses the electrons do not care where the other one is. Even when they are close together, nothing changes. In a true atom each electron avoids the other at every moment. In 1929 the Norwegian physicist Egil Hylleraas put their distance into the guess [@hylleraas1929]. The simplest form is
$$ \phi = e^{-\zeta(r_1 + r_2)/a_0}\left(1 + b\,\frac{r_{12}}{a_0}\right) . $$ {#eq:vwk-avoid}
The bracket grows with the distance, so places where the two are far apart count more, @fig:vwk-avoid. The best values are $\zeta = 1.85$ and $b = 0.37$, and the energy is $-\qty{78.67}{eV}$.

::: figure fig:vwk-avoid {fig=q2-12-avoid width=1}
Where is the second electron, if the first one is at the red point, $0.6a_0$ from the nucleus? (a) With one free number the cloud takes no notice. (b) With the distance $r_{12}$ in the guess it moves to the other side. A darker tone means a higher density.
:::

@tbl:vwk-helium puts the guesses in a row. One free number brings the error from 4.2 down to $\qty{1.5}{eV}$. The distance brings it to $\qty{0.3}{eV}$. With one more term, and with six numbers, Hylleraas came so close that theory and measurement agreed to a few hundredths of an electronvolt. It was a great success for the new quantum mechanics. The old theory of orbits had failed at helium completely.

::: table tbl:vwk-helium
The energy of helium from better and better guesses. The last column is the distance to the measured value, $-\qty{79.005}{eV}$. All values are calculated for a nucleus at rest.

| Guess | Free numbers | Energy (eV) | Too high by (eV) |
| --- | --- | --- | --- |
| both electrons see the charge 2 | 0 | $-74.83$ | 4.17 |
| both see the charge $\zeta$ | 1 | $-77.49$ | 1.52 |
| two different charges | 2 | $-78.25$ | 0.75 |
| one charge and the distance $r_{12}$ | 2 | $-78.67$ | 0.33 |
| the same and one more term | 3 | $-78.98$ | 0.03 |
| six terms | 6 | $-79.00$ | 0.00 |
:::

Look at the two rows with two free numbers. The number of free numbers is the same, but the energies are not. It pays more to have the right *idea* than to have many numbers.

One warning belongs here. The rows end so close to the measured value that small effects begin to count. The nucleus is not at rest, and the electrons are fast. Such effects shift the energy of helium by about $\qty{0.01}{eV}$. The theorem speaks about the operator that you wrote down, and not about the measured number.

## What a guess can prove

Can a proton hold two electrons? The ion H⁻ would be such a thing, a hydrogen atom with an electron too many. For $Z = 1$, @eq:vwk-best-charge gives $\zeta = \frac{11}{16}$ and the energy $-0.945E_\mathrm{R}$. A hydrogen atom and a free electron far away have $-E_\mathrm{R}$ together. That is lower. According to this guess the ion should fall apart.

Does this prove that H⁻ does not exist? No. The energy is only an upper limit, and the truth may lie lower. Take the guess with two charges. The best values are 1.04 and 0.28, and the energy is $-1.027E_\mathrm{R}$. Now the ion lies $\qty{0.36}{eV}$ *below* the atom with a free electron. The true energy lies even lower. So H⁻ exists, and this small calculation proves it.

Notice the logic. A guess that is low enough proves that a bound state exists. A guess that is too high proves nothing at all. The measured value is $\qty{0.75}{eV}$, and you can see its effect every day. The outer layer of the Sun contains a few of these ions. They swallow most of the visible light that comes from below, so the light that reaches your eye has its start in this layer.

::: check chk:vwk-helium
1. The ion Li⁺ has two electrons and a nucleus with $Z = 3$. Calculate the best $\zeta$ and the energy.
2. For which $Z$ is the error of one free number larger in percent, for $Z = 2$ or for $Z = 10$? Think of the size of the repulsion.
3. A guess for a new negative ion gives an energy that lies $\qty{0.1}{eV}$ above the neutral atom. Your friend concludes that the ion does not exist. What do you answer?
:::
