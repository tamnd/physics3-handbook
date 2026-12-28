---
title: Two spins together
---

A hydrogen atom has two spins, one of the electron and one of the proton. A helium atom has two electrons. What is the state of two spins, and how do two halves add up? The answer has a surprise in it: two spins together can know something that neither of them knows by itself.

## Four states

Ask both spins along $z$. There are four pairs of answers, and so there are four basis states:
$$ \lvert{+}{+}\rangle , \qquad \lvert{+}{-}\rangle , \qquad \lvert{-}{+}\rangle , \qquad \lvert{-}{-}\rangle . $$
The first sign belongs to the first spin, and the second sign to the second one. A general state has four amplitudes, one for each pair. The operator $\hat{\mathbf{S}}_1$ acts on the first sign only, and $\hat{\mathbf{S}}_2$ on the second one. Their sum $\hat{\mathbf{S}} = \hat{\mathbf{S}}_1 + \hat{\mathbf{S}}_2$ is the total spin.

Along $z$ the answers add up. The four states have the total components $+\hbar$, $0$, $0$ and $-\hbar$. The total spin is an angular momentum, so it must stand on the ladders of Chapter 7. A ladder with the rungs $+\hbar$, $0$ and $-\hbar$ is the one with the number 1. It uses three states. One state is left over, and it has to be a ladder with a single rung, at zero.

::: derivation der:spn-triplet (Three states and one)
*Three.* Start at the top, with $\lvert{+}{+}\rangle$, and step down. The step $\hat{S}_- = \hat{S}_{1-} + \hat{S}_{2-}$ turns one spin over, first the one and then the other:
$$ \hat{S}_-\,\lvert{+}{+}\rangle = \hbar\,\bigl(\lvert{-}{+}\rangle + \lvert{+}{-}\rangle\bigr) . $$
Divide by the length, and you have the state in the middle. One more step gives $\lvert{-}{-}\rangle$.

*One.* The last state has the total component zero, so it is $c\,\lvert{+}{-}\rangle + d\,\lvert{-}{+}\rangle$. It must be orthogonal to the state in the middle, so $c + d = 0$. This fixes it, up to a common phase.

*Test.* Step up from it. $\lvert{+}{-}\rangle$ and $\lvert{-}{+}\rangle$ both become $\lvert{+}{+}\rangle$, with opposite signs, and the sum is zero. The step down gives zero too. So the ladder has one rung, and the total spin is 0.
:::

The three states with the total spin 1 are the **triplet states**:
$$ \lvert 1, 1\rangle = \lvert{+}{+}\rangle , \qquad \lvert 1, 0\rangle = \frac{\lvert{+}{-}\rangle + \lvert{-}{+}\rangle}{\sqrt2} , \qquad \lvert 1, -1\rangle = \lvert{-}{-}\rangle . $$ {#eq:spn-triplet}
The state with the total spin 0 is the **singlet state**:
$$ \lvert 0, 0\rangle = \frac{\lvert{+}{-}\rangle - \lvert{-}{+}\rangle}{\sqrt2} . $$ {#eq:spn-singlet}
Only a sign tells $\lvert 1, 0\rangle$ and $\lvert 0, 0\rangle$ apart. Two magnets along $z$ show no difference between them. In both states one spin is up and the other is down.

## How the two spins stand to each other

The sign matters as soon as you ask for the angle between the spins. Square the total spin:
$$ \hat{\mathbf{S}}^2 = \hat{\mathbf{S}}_1^2 + \hat{\mathbf{S}}_2^2 + 2\,\hat{\mathbf{S}}_1\cdot\hat{\mathbf{S}}_2 . $$
Each of the first two squares is $\frac34\hbar^2$. The total is $2\hbar^2$ in the triplet and 0 in the singlet. So
$$ \hat{\mathbf{S}}_1\cdot\hat{\mathbf{S}}_2 = +\tfrac14\hbar^2 \quad \text{(triplet)} , \qquad \hat{\mathbf{S}}_1\cdot\hat{\mathbf{S}}_2 = -\tfrac34\hbar^2 \quad \text{(singlet)} . $$ {#eq:spn-scalar}
Think of two arrows of the length $\sqrt{3/4}\,\hbar$, @fig:spn-two-arrows. In the singlet they are exactly opposite. In the triplet they lie at $70.5°$ to each other, in all three states. The words "parallel" and "antiparallel" are common for these cases. The first one is not quite true.

::: figure fig:spn-two-arrows {fig=q2-09-two-arrows width=0.9}
Two spins as arrows. The angle follows from @eq:spn-scalar. (a) In a triplet state the total has the length $\sqrt2\,\hbar$. (b) In the singlet state the total is zero.
:::

::: example ex:spn-hydrogen-line (The radio line of hydrogen)
The spins of the electron and the proton in hydrogen act on each other. In the ground state this adds an energy $A\,\hat{\mathbf{S}}_1\cdot\hat{\mathbf{S}}_2/\hbar^2$ with a positive number $A$. (a) How does the level split? (b) Radio telescopes receive a line of hydrogen at $\qty{1420.4}{MHz}$ [@ewen1951]. Find $A$ and the wavelength.

*(a)* The three triplet states move up by $\frac14A$, and the singlet moves down by $\frac34A$. The distance is $A$. The mean of the four levels stays where it was, because $3 \times \frac14 = \frac34$.

*(b)* $A = h \times \qty{1420.4}{MHz} = \qty{5.87e-6}{eV}$. The wavelength is $c/\nu = \qty{21.1}{cm}$.

*Read it.* The energy is two million times smaller than the binding energy of the atom. Still the cold gas between the stars shines at this wavelength, and with it the arms of our galaxy were mapped.
:::

## A pair without a direction

Section 3 said that every spin points somewhere. Where do the two spins of a singlet point?

::: example ex:spn-singlet-x (The singlet along $x$)
Write the singlet with the states along $x$.

*Products.* By @eq:spn-x the product of $\lvert{+x}\rangle$ for the first spin and $\lvert{-x}\rangle$ for the second one is
$$ \tfrac12\bigl(\lvert{+}{+}\rangle - \lvert{+}{-}\rangle + \lvert{-}{+}\rangle - \lvert{-}{-}\rangle\bigr) . $$
The product the other way round is
$$ \tfrac12\bigl(\lvert{+}{+}\rangle + \lvert{+}{-}\rangle - \lvert{-}{+}\rangle - \lvert{-}{-}\rangle\bigr) . $$

*Difference.* Subtract the first from the second one, and divide by $\sqrt2$. The outer terms cancel, and $(\lvert{+}{-}\rangle - \lvert{-}{+}\rangle)/\sqrt2$ is left. This is the singlet.

*Read it.* Along $x$ the singlet has the same form as along $z$: one spin $+$ and the other $-$, with a minus sign between the two cases.
:::

This holds for every direction. The total spin is zero, so a turn of both spins together has nothing to act on. The state stays the same. No direction is special in it.

So a magnet on one of the spins gives $+\frac12\hbar$ and $-\frac12\hbar$ with the probability $\frac12$ each, in every direction. No list $(a, b)$ does that. The first spin of a singlet has no state of its own. You can see it from the amplitudes too. Suppose the first spin had the list $(a, b)$ and the second one the list $(c, d)$. Then the pair would have the amplitudes $ac$, $ad$, $bc$ and $bd$. In the singlet the first and the last one are zero, and the two in the middle are not. If $ac = 0$, then $a$ or $c$ is zero, and one of the two in the middle is zero as well. So there are no such lists.

The pair has a state that is perfectly sharp: the total spin is zero, for certain. Its parts have none.

## Two filters

Let the two spins of a singlet fly apart, one to the left and one to the right. On each side stands a filter, @fig:spn-two-filters (a). The filters point along $\mathbf{n}$ and $\mathbf{m}$, with the angle $\vartheta$ between them.

::: derivation der:spn-two-filters (Both pass, or only one)
Write the singlet with states along $\mathbf{n}$. The first spin passes its filter with the probability $\frac12$. By the projection rule only the term with $+$ on the left is left, and there the second spin is in the state $\lvert{-\mathbf{n}}\rangle$.

Now the second filter asks for $+$ along $\mathbf{m}$. Between $-\mathbf{n}$ and $\mathbf{m}$ lies the angle $180° - \vartheta$. By @eq:spn-two-directions the chance is $\cos^2(90° - \frac{\vartheta}{2}) = \sin^2\frac{\vartheta}{2}$.
:::

So
$$ P_{++} = \tfrac12\sin^2\tfrac{\vartheta}{2} , \qquad P_{+-} = \tfrac12\cos^2\tfrac{\vartheta}{2} , $$ {#eq:spn-pairs}
and the other two cases have the same chances: $P_{--} = P_{++}$ and $P_{-+} = P_{+-}$. Give each result the number $+1$ or $-1$ and multiply the two numbers of a pair. The mean of the products is
$$ P_{++} + P_{--} - P_{+-} - P_{-+} = \sin^2\tfrac{\vartheta}{2} - \cos^2\tfrac{\vartheta}{2} = -\cos\vartheta . $$ {#eq:spn-correlation}
With equal directions the two results are always opposite. At $90°$ they have nothing to do with each other.

::: figure fig:spn-two-filters {fig=q2-09-two-filters width=1}
(a) The two spins of a singlet fly to two filters. (b) The probabilities that both pass ($P_{++}$, red) and that the first passes and the second is stopped ($P_{+-}$, black), against the angle between the filters.
:::

Does it matter which filter is reached first? No. The formula contains only the angle, and you get the same if you begin on the right. Can the person on the left send a message with it? No again. Whatever is done on the left, the right side sees one half and one half. The order appears only when both lists of results are brought together.

It is tempting to think that the two spins agreed on their answers at the start, as two gloves in two boxes are left and right before anybody looks. For equal filters this idea works well. For all angles together it does not, and experiments can decide. That is the subject of Volume Q5.

::: check chk:spn-two-spins
1. Two spins are in the state $(\lvert{+}{+}\rangle + \lvert{-}{-}\rangle)/\sqrt2$. Is this a triplet state, a singlet state or neither?
2. The two filters behind a singlet are tilted by $60°$ to each other. In how many of 1000 pairs do both spins pass?
3. A pair is prepared in the state $\lvert{+}{-}\rangle$. How probable is it to find the total spin 0?
:::
