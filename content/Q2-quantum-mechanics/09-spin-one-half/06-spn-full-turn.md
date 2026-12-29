---
title: Two turns to come back
---

In Section 3 a spin went once around the ball, and its state came back with a minus sign. A single spin does not show it. Now you have a machine that turns spins, and a crystal that splits a wave into two parts. Together they make the sign visible.

## The operator of a turn

The field along $z$ has turned the spin by the angle $\alpha = \omega_\mathrm{L}t$. The operator that did it is $e^{-i\hat{H}t/\hbar}$, and with $\hat{H} = \omega_\mathrm{L}\hat{S}_z$ this is $e^{-i\alpha\hat{\sigma}_z/2}$. It contains only the angle. How strong the field was, and how long it took, no longer matters. For a turn around any axis $\mathbf{n}$ put $\hat{\sigma}_{\mathbf{n}}$ in the place of $\hat{\sigma}_z$.

::: derivation der:spn-turn (The turn as a table)
A function of an operator acts on each of its states with the function of the value (@sec:brk-basis). $\hat{\sigma}_{\mathbf{n}}$ has the values $+1$ and $-1$. So the operator of the turn gives the factors
$$ e^{-i\alpha/2} = \cos\tfrac{\alpha}{2} - i\sin\tfrac{\alpha}{2} \qquad \text{and} \qquad e^{+i\alpha/2} = \cos\tfrac{\alpha}{2} + i\sin\tfrac{\alpha}{2} . $$
Both have the form $\cos\frac{\alpha}{2} - i\,(\pm1)\sin\frac{\alpha}{2}$. Replace the value by its operator:
$$ \hat{R}_{\mathbf{n}}(\alpha) = e^{-i\alpha\hat{\sigma}_{\mathbf{n}}/2} = \cos\tfrac{\alpha}{2} - i\,\hat{\sigma}_{\mathbf{n}}\sin\tfrac{\alpha}{2} . $$ {#eq:spn-turn}
:::

Test it with a turn that you know. Turn $\lvert{+z}\rangle$ around the axis $y$ by $\theta$. $\hat{\sigma}_y$ makes $(0, i)$ of $(1, 0)$, so the result is the list $(\cos\frac{\theta}{2}, \sin\frac{\theta}{2})$. This is the state at the angle $\theta$ from $z$ towards $x$, as in @eq:spn-n-state.

Now put in a full turn. The cosine of $180°$ is $-1$, and its sine is zero:
$$ \hat{R}_{\mathbf{n}}(360°) = -1 , \qquad \hat{R}_{\mathbf{n}}(720°) = 1 . $$ {#eq:spn-full-turn}
This holds for every axis and for every state. The arrow of the direction is back after one turn, and the state is back after two, @fig:spn-two-turns.

::: figure fig:spn-two-turns {fig=q2-09-two-turns width=1}
An electron with the spin along $+x$ at the start, in a field along $z$. Upper row: the direction, seen against the field. Middle and lower row: the amplitudes for $\lvert{+z}\rangle$ and $\lvert{-z}\rangle$. After $360°$ the direction is back, and both hands are opposite to the start.
:::

You may want to repair this by a better choice of the phases. It does not work. Two half turns around one axis make a full turn. A half turn is $-i\,\hat{\sigma}_{\mathbf{n}}$, and its square is $-1$. If you give every half turn an extra factor $i$, this sign is gone. But the half turns around $x$, $y$ and $z$ must also fit together, and there a sign comes back (@exr:spn-no-repair). The lab of this chapter shows the same fact with a belt (@lab:spn-belt).

## How two beams show a sign

A common sign changes no probability. So you need a second part of the wave that has not turned. In @fig:spn-opening the first slab of the crystal splits the wave of each neutron, and one part runs through the magnet. At the last slab the parts meet. For the first detector they add up, and for the second one they are subtracted.

::: derivation der:spn-two-paths (The sign in the counts)
Let the neutron start with any spin state $\lvert\psi\rangle$. For the first detector the spin part behind the crystal is $\frac12(1 + \hat{R})\lvert\psi\rangle$, with $\hat{R} = \hat{R}_{\mathbf{n}}(\alpha)$. The square of its length is
$$ P_1 = \tfrac14\,\langle\psi\rvert\,(1 + \hat{R}^\dagger)(1 + \hat{R})\,\lvert\psi\rangle = \tfrac14\,\bigl(2 + \langle\psi\rvert\,\hat{R} + \hat{R}^\dagger\,\lvert\psi\rangle\bigr) , $$
because $\hat{R}^\dagger\hat{R} = 1$. In the sum $\hat{R} + \hat{R}^\dagger$ the terms with $i$ cancel, and $2\cos\frac{\alpha}{2}$ is left. This is a number, so the state $\lvert\psi\rangle$ drops out.
:::

The two detectors get the shares
$$ P_1 = \tfrac12\,\bigl(1 + \cos\tfrac{\alpha}{2}\bigr) , \qquad P_2 = \tfrac12\,\bigl(1 - \cos\tfrac{\alpha}{2}\bigr) . $$ {#eq:spn-paths}
Without a field all neutrons go to the first detector. After one full turn all of them go to the second one. After two turns the old counts are back. The result does not depend on the spin at the start. So the beam needs no filter for the spin.

::: figure fig:spn-paths {fig=q2-09-paths width=1 interactive=spn-turn}
(a) The two parts when they meet, for a spin along the field. The hand of the free path is black, the hand of the turned part is red, and the dashed arrow is their sum. (b) The shares of the two detectors against the angle of the turn, @eq:spn-paths. In the moving figure you set the field and send single neutrons.
:::

A real crystal is not perfect. Its two paths differ a little, and this adds a fixed phase between the parts. The group of 1975 used it. They set this phase so that the lead of the first detector was lowest without a field. So the lead starts at the bottom and first grows, as in @fig:spn-opening (b).

::: example ex:spn-half-way (What happens at half a turn?)
At $\alpha = 180°$ both detectors get one half. Is this because the parts have a phase of $90°$ between them, or for another reason? Look at two starts, with the field along $z$.

*Along the field.* For $\lvert{+z}\rangle$ the turn is only the factor $e^{-i\,90°} = -i$. The two parts have the same spin, and their hands stand at a right angle. The phase makes the shares equal.

*Across the field.* For $\lvert{+x}\rangle$ the turned part is $-i\,\hat{\sigma}_z\lvert{+x}\rangle = -i\,\lvert{-x}\rangle$. The spins of the two parts are now opposite. A filter along $x$ could tell you which path the neutron has taken. So nothing can add up or cancel, and you must add the probabilities.

*Read it.* The same formula, and two reasons. In the second case the spin itself is the trace of the way.
:::

## What the counts say

The neutrons of 1975 had the wavelength $\qty{0.1445}{nm}$, so they flew at $\qty{2738}{m/s}$. By @eq:spn-angle one turn needs $\qty{2738}{m/s}/\qty{29.16}{MHz/T} = \qty{9.39e-5}{T.m}$. In the magnet of the group this was a field of $\qty{3.5}{mT}$ in the gap, and two turns needed $\qty{7.0}{mT}$ [@werner1975].

@fig:spn-two-periods compares the thirty points with two curves. One comes back after $360°$ and the other one after $720°$. The first curve fails at once. At one full turn it is back at its lowest value, and there the counts are highest. The second curve goes with the points.

::: figure fig:spn-two-periods {fig=q2-09-two-periods width=1}
The measured counts of @fig:spn-opening against the calculated angle of the turn. (a) With a curve that repeats after $360°$. (b) With a curve that repeats after $720°$. Both curves start at the lowest value. Their mean and their swing, which gets weaker to the right, are the ones that fit best in (b).
:::

The agreement is not perfect. The best curve through the points repeats after $\qty{6.5}{mT}$ and not after 7.0. The group found $\qty{6.2}{mT}$ and gave a reason. The field of the magnet reaches beyond its gap, and it was hard to measure along the whole path. This can explain ten percent. For a return after one turn it would have to explain a factor of two. A second group with another crystal came to the same result in the same year [@rauch1975].

The swings also get weaker to the right. A likely reason is that the field is not the same all over the beam. Then the turn is not the same for each neutron, and after several turns the differences wash out the swing.

So the sign is real. Does it mean that you come back with a minus sign when you turn around once? For one particle of spin one half, yes. You consist of many of them, and each one gives a factor $-1$. With an even number the product is $+1$. Chapter 10 shows how much depends on such signs.

::: check chk:spn-full-turn
1. A spin is turned by $360°$ around $x$ and then by $360°$ around $z$. Does its state have the old sign?
2. How large is $P_1$ in @eq:spn-paths for a turn by $120°$? For which angles does the second detector get nothing?
3. Someone turns both parts of the wave by $360°$, each with its own magnet. What do the detectors show?
:::
