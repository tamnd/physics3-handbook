---
title: What a measurement does
---

An instrument shows one of its numbers, by chance. Then you measure once more. What comes out now? The three films have given the answer already, and this section turns it into a rule for every quantity. With it our list is complete: six rules, and the rest of this volume follows from them.

## Ask the same question twice

Put a second calcite crystal into the upper beam behind the first one, with its mark at the same angle. Every photon that arrives takes the upper exit again. In the lower beam it is the same: there a second crystal sends every photon to its lower exit. You can go on like this as long as you like. Before the first crystal the result was open. Behind it the result is sure.

A state that gives the value $a_n$ for sure is the eigenvector $\lvert a_n\rangle$. So this is the state of the photon now. A **quantum measurement** of a quantity $A$ gives one of its values $a_n$ by chance. It leaves the system in the state that belongs to this value.

Now ask a different question in between. In @fig:brk-tree a photon with the direction $30°$ meets three crystals, with their marks at $0°$, at $45°$ and at $0°$ again. The first one sends it up with the probability 0.75. Behind it the photon is $\lvert\mathrm{H}\rangle$. But the second crystal asks about $45°$, and there $\lvert\mathrm{H}\rangle$ has no sure answer. The two results are equally likely, and after each of them the photon has a new state. When the third crystal repeats the first question, half of the photons give the opposite answer. The new result has wiped out the old one.

::: figure fig:brk-tree {fig=q2-05-tree width=1 interactive=brk-measure}
One photon meets three crystals. The short arrows show its state at each stage, and the numbers are the probabilities of the branches. Along the two upper branches at the end, the photon has answered the first question a second time. The answer is $+1$ or $-1$ with equal chances, whatever it was before.
:::

::: example ex:brk-two-orders (Two questions in two orders)
A photon has the components $(0.6, 0.8)$. You ask the crystal at $0°$ first, and then the one at $45°$. How probable is $+1$ both times? And in the other order?

*First $0°$.* The first $+1$ has the probability $0.6^2 = 0.36$. The state is then $\lvert\mathrm{H}\rangle$, and the second $+1$ has $\frac12$. Together this is 0.18.

*First $45°$.* The amplitude is $0.7071 \times (0.6 + 0.8) = 0.990$, so the first $+1$ has the probability 0.98. The state is then $\lvert45°\rangle$, and the second $+1$ has $\frac12$. Together this is 0.49.

So the order of two measurements can matter. Chapter 6 is about the pairs of quantities for which it does.
:::

## The part that is left

What does a measurement do to an arrow? It keeps one part of it. For the value $a_n$ this part is the shadow on $\lvert a_n\rangle$:
$$ \hat{P}_n\,\lvert\psi\rangle = \lvert a_n\rangle\,\langle a_n\vert\psi\rangle , \qquad \hat{P}_n = \lvert a_n\rangle\langle a_n\rvert . $$ {#eq:brk-projection}
Read it from right to left. The bracket says how much of $\lvert a_n\rangle$ is there, and the ket says in which direction to draw it. $\hat{P}_n$ is an operator, and it is called a *projection*. To use it a second time changes nothing, because $\langle a_n\vert a_n\rangle = 1$. So $\hat{P}_n^2 = \hat{P}_n$.

The part is shorter than 1. Its length is $|\langle a_n\vert\psi\rangle|$, and this is the root of the probability $P(a_n)$. A state must have the length 1, so we stretch it. After the result $a_n$ the state is
$$ \lvert\psi'\rangle = \frac{\hat{P}_n\,\lvert\psi\rangle}{\sqrt{P(a_n)}} , \qquad P(a_n) = \langle\psi\rvert\,\hat{P}_n\,\lvert\psi\rangle . $$ {#eq:brk-after}
@fig:brk-projection shows the two steps. The second equation holds because $\langle\psi\vert a_n\rangle\langle a_n\vert\psi\rangle$ is the Born rule. So a projection is an observable too. It asks "is it $a_n$?", with the values 1 for yes and 0 for no, and its mean is the probability of a yes.

::: figure fig:brk-projection {fig=q2-05-projection width=1}
A measurement in two steps. (a) The result picks a part of the arrow, its shadow on the axis of the result. The rest is dropped. (b) The part is stretched to the length 1. The dashed circle holds all arrows of this length.
:::

For a photon this gives $\lvert a_n\rangle$ itself, perhaps with a phase that no one can see. Why go the long way then? Because one value can belong to more than one state.

## One value for two states

A particle sits in one of three cells, with the amplitudes $(0.60, 0.48, 0.64)$. You put a detector at the first cell and at no other. It gives the value 1 for "it is here" and 0 for "it is not here". The states $\lvert2\rangle$ and $\lvert3\rangle$ both have the value 0, and so has every sum of them. Books call such a value degenerate.

Suppose that the detector stays silent. It has not asked whether the particle is in the second cell or in the third. So it must not decide this. What it keeps is the whole part of the arrow that lies in the plane of $\lvert2\rangle$ and $\lvert3\rangle$, @fig:brk-plane. The projection for the value 0 is the sum of both:
$$ \hat{P}_0 = \lvert2\rangle\langle2\rvert + \lvert3\rangle\langle3\rvert . $$ {#eq:brk-plane}

::: figure fig:brk-plane {fig=q2-05-plane width=0.75}
Three cells are three axes. The value 0, "not in cell 1", belongs to a whole plane of states (grey). The dark arrow is the state before the measurement. Its shadow on the plane (dashed) is stretched to the length 1 and is the new state (accent).
:::

::: example ex:brk-silent (A detector that stays silent)
Find the probability of silence, and the state after it.

The part in the plane is $(0, 0.48, 0.64)$. The square of its length is $0.2304 + 0.4096 = 0.64$, and this is the probability. The length is 0.8. So the new state is $(0, 0.6, 0.8)$.

The second and the third amplitude have both grown by the factor $1/0.8$. Their ratio is the old one, and so is the angle between their hands. The chance to find the particle in the second cell has gone up from 0.23 to 0.36.
:::

Nothing has clicked, and yet the state has changed. Silence is an answer too. Take the three slits of @sec:wfn-three-slits, with a perfect detector at the first slit. The electrons that it does not see come from the second and the third slit, and they make the pattern of two slits. For this the ratio of the two amplitudes must have survived.

## Six rules

Now we collect what the chapter has found. The last rule is the Schrödinger equation of the first chapters, and @sec:brk-time writes it in the new language.

::: law law:brk-rules (The rules of quantum mechanics) {evidence=lab:brk-films}
1. *State.* The state of a system is a ket $\lvert\psi\rangle$ of length 1. A common phase factor makes no difference.
2. *Quantity.* Each quantity $A$ that can be measured has a Hermitian operator $\hat{A}$.
3. *Result.* A measurement of $A$ gives one of the eigenvalues $a_n$ of $\hat{A}$, and nothing else.
4. *Chance.* The probability of $a_n$ is $\langle\psi\rvert\,\hat{P}_n\,\lvert\psi\rangle$. For a single eigenvector this is $|\langle a_n\vert\psi\rangle|^2$.
5. *After.* The state after the result $a_n$ is $\hat{P}_n\,\lvert\psi\rangle$, stretched to the length 1.
6. *Time.* Between two measurements the state follows the Schrödinger equation, $i\hbar\,\dfrac{\mathrm{d}}{\mathrm{d}t}\lvert\psi\rangle = \hat{H}\,\lvert\psi\rangle$.
:::

Books call them the postulates of quantum mechanics. Nobody derives them from something deeper. They stand because of what they predict, and @tbl:brk-evidence names an experiment for each. @fig:brk-rules shows how they work together: a state is made, it moves, a question is asked, and the result gives a new state.

| Rule | An experiment behind it | Where |
| --- | --- | --- |
| 1 State | behind two slits the amplitudes add, not the counts | @sec:wfn-two-slits |
| 2 Quantity | a crystal at any angle has the same two values, as the eigenvalues of its matrix | @sec:brk-observables |
| 3 Result | a molecule takes light of certain frequencies only | @sec:qho-molecules |
| 4 Chance | clicks behind a film; no extra term behind three slits | @sec:brk-three-films, @sec:wfn-three-slits |
| 5 After | a third film brings the light back | @sec:brk-three-films |
| 6 Time | electrons swing between two thin layers | @sec:sst-double-well |

: What each rule rests on. Every experiment tests several rules at once. {#tbl:brk-evidence}

::: figure fig:brk-rules {fig=q2-05-rules width=1}
The six rules in the order in which you use them. Between two measurements the state moves smoothly and without chance. At a measurement chance decides, and a new state begins.
:::

The rules leave one question open. What is a measurement? A crystal and a detector are made of atoms, and each atom follows rule 6. Where does rule 5 take over? In practice there is no doubt. As soon as a lasting trace is left, such as a click or a grain on a photographic plate, rule 5 gives the right numbers. Why this is so, physicists still discuss, and Volume Q5 takes part in it. One more point is practical: most detectors swallow the photon that they count. Then rule 5 has nothing left to describe.

::: check chk:brk-measurement
1. A photon in the state $\lvert\mathrm{C}_+\rangle$ leaves a crystal at $0°$ through the upper exit. What is its state now? What will a crystal at $45°$ show?
2. In @ex:brk-silent the detector stands at the third cell instead, and it stays silent. Find the probability and the new state.
3. A friend measures $+1$ on a photon and says: "So it was in the state $\lvert\mathrm{H}\rangle$ before." What can you conclude about the state before?
:::
