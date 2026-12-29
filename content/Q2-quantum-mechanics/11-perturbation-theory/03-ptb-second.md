---
title: Second order
---

The first order uses the old state and nothing else. But a state gives way when something disturbs it, and this saves energy. How much? For some problems this is not a small detail. If the first order is zero, the second order is all there is. A hydrogen atom in an electric field is such a case.

## The sum over the neighbours

The terms with $\eta^2$ in the equation of @fig:ptb-orders are
$$ \hat{H}_0\,\lvert n^{(2)}\rangle + \hat{H}'\,\lvert n^{(1)}\rangle = E_n^{(0)}\,\lvert n^{(2)}\rangle + E_n^{(1)}\,\lvert n^{(1)}\rangle + E_n^{(2)}\,\lvert n\rangle . $$

::: derivation der:ptb-second (The shift of second order)
Multiply from the left with $\langle n\rvert$. The terms with $\lvert n^{(2)}\rangle$ cancel for the same reason as before. The term with $E_n^{(1)}$ is zero, since we chose $\langle n|n^{(1)}\rangle = 0$. What remains is
$$ E_n^{(2)} = \langle n\rvert\hat{H}'\lvert n^{(1)}\rangle . $$
Put in the state @eq:ptb-state. Each term contains $\langle n\rvert\hat{H}'\lvert m\rangle\langle m\rvert\hat{H}'\lvert n\rangle$, a number times its star.
:::

The result is a sum of squares, each divided by a distance of levels:
$$ E_n^{(2)} = \sum_{m \ne n}\frac{\bigl|\langle m\rvert\hat{H}'\lvert n\rangle\bigr|^2}{E_n^{(0)} - E_m^{(0)}} . $$ {#eq:ptb-second}

::: example ex:ptb-second-step (The box with a step, once more)
Find the shift of second order of the lowest level in the box with a step.

*The connection.* The small term connects the states 1 and 2 with $\langle2\rvert\hat{H}'\lvert1\rangle = -\frac{4}{3\pi}V = -0.424\,V$. The distance is $E_1^{(0)} - E_2^{(0)} = -3E_1$. So the state 2 contributes $-0.0600\,V^2/E_1$.

*The others.* The state 3 has the same symmetry as the state 1 and is not connected. The state 4 gives $-0.0019$, and the rest is smaller still. All terms together make $-0.0625$, which is $-\frac1{16}$:
$$ E_1 = E_1^{(0)} + \frac{V}{2} - \frac{V^2}{16E_1^{(0)}} + \dots $$

*Test.* For $V = \qty{0.20}{eV}$ and $E_1^{(0)} = \qty{0.3760}{eV}$ the last term is $-\qty{6.6}{meV}$. The level is at $\qty{0.4694}{eV}$, in full agreement with the exact value in @ex:ptb-step.
:::

One neighbour does 96 percent of the work here. This is often so. A quick estimate takes the nearest level that is connected at all, and leaves out the rest.

## Levels push

Look at the signs in @eq:ptb-second. The squares are never negative, so the sign comes from the denominator. A state $m$ that lies *above* the level $n$ gives a negative term and pushes the level down. A state *below* gives a positive term and pushes it up. The two levels push each other away, @fig:ptb-push.

::: figure fig:ptb-push {fig=q2-11-push width=1 interactive=ptb-push}
(a) Two levels at the distance $D$, before and after a small term connects their states with the number $W$. (b) The levels against $W$. Black: exact. Red dashed: second order. On the web page you change the distance and the connection, and you see how the two states mix.
:::

The push is mutual. The level 2 moves the level 1 by some amount, and the level 1 moves the level 2 by the same amount the other way. And one level has no neighbour below it: the ground state. All its neighbours push from above. So in second order the lowest level can only go down.

::: theorem thm:ptb-ground (The lowest level goes down) {lean="none: a target of the Lean list of Q2 for a finite matrix, not written yet"}
For the lowest level $E_1^{(2)} \le 0$, whatever the small term is.
:::

For the other levels both directions are possible. In the box with a step the level 2 has the sum $+\frac{3}{64}V^2/E_1$. It is pushed up from below by the level 1 more strongly than it is pushed down from above. This is why the guess in @ex:ptb-step was too high for one level and too low for the other.

You can test the rule on a problem with only two states, where the exact answer is known. Let the levels be 0 and $D$, and let the small term connect the states with the real number $W$. The table is
$$ \begin{pmatrix} 0 & W \\ W & D \end{pmatrix} , \qquad E_\pm = \frac D2 \pm \sqrt{\frac{D^2}{4} + W^2} . $$ {#eq:ptb-two-levels}
For a small $W$ the root is $\frac D2 + W^2/D$, up to terms with $W^4$. So the levels are $-W^2/D$ and $D + W^2/D$, as @eq:ptb-second says. In M2 two coupled oscillators had the same formula, and there the bending of the curves was called an [[avoided-crossing]]. Ammonia in an electric field follows it too (@eq:brk-ammonia-field).

And you can see where the rule must fail. If $D$ shrinks to the size of $W$, the root does not allow this expansion any more. If $D$ is zero, the fraction $W^2/D$ makes no sense at all. The exact answer is then $\pm W$. This case is so frequent that it gets its own section (@sec:ptb-degenerate).

## An atom in an electric field

A hydrogen atom stands in an electric field $\mathcal{E}$ along $z$. The field pulls the electron one way and the proton the other way. The potential energy of the electron in the field is
$$ \hat{H}' = e\,\mathcal{E}\,z , $$ {#eq:ptb-field}
with $z$ counted from the proton. What does the field do to the ground state?

In first order it does nothing. The cloud of 1s is a ball, so places with $z$ and $-z$ are equally frequent, and the mean of $z$ is zero. An atom in its ground state has no [[dipole-moment]] of its own.

In second order something happens. The field connects 1s with the p states, and a little of them comes into the state. The cloud moves to one side, @fig:ptb-cloud. Now the atom *has* a dipole moment, and the field has made it. For a weak field it is proportional to the field:
$$ d = \alpha_\mathrm{pol}\,\mathcal{E} , \qquad E_1^{(2)} = -\tfrac12\,\alpha_\mathrm{pol}\,\mathcal{E}^2 . $$ {#eq:ptb-polarizability}
The number $\alpha_\mathrm{pol}$ is the [polarizability]{.idx} of the atom. A ready dipole $d$ in the field would have the energy $-d\mathcal{E}$ (@eq:efl-dipole-energy). Here half of this is spent on pulling the cloud out of its shape.

::: figure fig:ptb-cloud {fig=q2-11-cloud width=1}
The ground state of hydrogen in an electric field. (a) The density in a plane through the proton, without a field. (b) The same in first order for a field of $\qty{2.6e10}{V/m}$ that points up. The electron goes against the field. (c) The difference of (b) and (a): red where the electron is found more often, grey where it is found less often. No laboratory field on a free atom is as strong as this one.
:::

::: example ex:ptb-polarizability (Between two bounds)
Find the polarizability of hydrogen, without the exact sum. The nearest state that is connected is 2p with $m_l = 0$, and $\langle2\mathrm{p}\rvert z\lvert1\mathrm{s}\rangle = 0.745\,a_0$.

*Set up.* By @eq:ptb-second and @eq:ptb-polarizability
$$ \alpha_\mathrm{pol} = 2e^2\sum_m\frac{|\langle m\rvert z\lvert1\mathrm{s}\rangle|^2}{E_m - E_1} . $$

*At least.* All terms are positive. Take only the one with 2p, with $E_2 - E_1 = \frac34E_\mathrm{R}$. With $E_\mathrm{R} = e^2/8\pi\varepsilon_0a_0$ you get $\alpha_\mathrm{pol} > 2.96 \times 4\pi\varepsilon_0a_0^3$.

*At most.* No denominator is smaller than $\frac34E_\mathrm{R}$. Replace all of them by this number. Then the sum over all states is $\langle z^2\rangle = a_0^2$ (@eq:brk-closure), and $\alpha_\mathrm{pol} < 5.33 \times 4\pi\varepsilon_0a_0^3$.

*The truth.* The exact sum gives $4.5 \times 4\pi\varepsilon_0a_0^3 = \qty{7.42e-41}{C.m^2/V}$. You find it in @exr:ptb-exact-cloud.

*Numbers.* A strong field in the laboratory is $\qty{e7}{V/m}$. It lowers the ground state by $\qty{23}{neV}$. The cloud moves by $\alpha_\mathrm{pol}\mathcal{E}/e = \qty{4.6e-15}{m}$. This is the size of a nucleus, and one part in 11 000 of the size of the atom.
:::

The polarizability has the size of a volume, apart from the factor $4\pi\varepsilon_0$. A large atom is soft, a small one is hard. This little number decides why light travels more slowly in glass, and why two neutral atoms attract each other.

::: check chk:ptb-second
1. The level 3 of the box with a step has $E_3^{(2)} = -\frac{1}{144}V^2/E_1$. Which levels push it up, and which push it down? Who is stronger?
2. Two levels lie at a distance of $\qty{2.0}{eV}$, and $W = \qty{0.10}{eV}$. How far does each one move? What is the exact answer?
3. In a field of $\qty{2e7}{V/m}$, by how much does the ground state of hydrogen go down? What happens if the field is reversed?
:::
