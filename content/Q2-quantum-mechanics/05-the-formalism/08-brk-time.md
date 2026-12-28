---
title: How a state moves
---

Between two measurements nobody asks anything, and chance has nothing to do. What happens to the arrow then? It turns. This section shows how, and it finds a machine that nature does not allow.

## The equation without a basis

Chapter 1 gave the Schrödinger equation for a wave function. In the language of states it has no $x$ in it:
$$ i\hbar\,\frac{\mathrm{d}}{\mathrm{d}t}\,\lvert\psi\rangle = \hat{H}\,\lvert\psi\rangle . $$ {#eq:brk-time}
The operator $\hat{H}$ of the energy is called the **Hamiltonian operator**. It has two jobs. Its eigenvalues are the energies that a measurement can give, and it tells every state how to move. In the basis of the places you get the old equation back. For a photon or for ammonia you get two equations for two numbers.

You know the solution in the basis of the energies. There each component turns at its own pace, $c_n(t) = c_n\,e^{-iE_nt/\hbar}$. In the last but one section we learned to write such a rule as an operator. It is a function of $\hat{H}$:
$$ \lvert\psi(t)\rangle = \hat{U}(t)\,\lvert\psi(0)\rangle , \qquad \hat{U}(t) = \sum_n e^{-iE_nt/\hbar}\,\lvert E_n\rangle\langle E_n\rvert = e^{-i\hat{H}t/\hbar} . $$ {#eq:brk-evolution}
So here is a recipe for every system that does not change in time. Find the eigenvectors of $\hat{H}$, write the start as a sum of them, and let the hands turn.

::: example ex:brk-ammonia-time (Ammonia, one more time)
At the time zero the nitrogen atom is above the plane, in the state $\lvert\mathrm{a}\rangle$. How large is the probability to find it above at the time $t$?

*Take apart.* $\lvert\mathrm{a}\rangle = (\lvert\mathrm{e}\rangle + \lvert\mathrm{o}\rangle)/\sqrt2$, with energies that differ by $\Delta$.

*Let the hands turn.* The common phase does not count. So $\lvert\mathrm{e}\rangle$ may stand still, while $\lvert\mathrm{o}\rangle$ turns by the angle $\Delta t/\hbar$.

*Ask.* The amplitude for $\lvert\mathrm{a}\rangle$ is $\frac12\bigl(1 + e^{-i\Delta t/\hbar}\bigr)$, and the square of its size is
$$ P_\mathrm{a} = \cos^2\frac{\Delta t}{2\hbar} = \cos^2\frac{\pi t}{2\,t_\mathrm{over}} , \qquad t_\mathrm{over} = \frac{h}{2\Delta} = \qty{20.9}{ps} . $$ {#eq:brk-above}
After $\qty{20.9}{ps}$ the atom is below. This is @eq:sst-over, now from a table with four entries. @fig:brk-hands shows the two hands.
:::

::: figure fig:brk-hands {fig=q2-05-hands width=1}
Ammonia in motion. (a) The two hands of the energy basis at four times. One is held still, because a common phase does not count. (b) The probability to find the nitrogen atom above the plane, @eq:brk-above. It is 1 when the hands agree, and 0 when they are opposite.
:::

You can read the entry beside the diagonal in a new way too. Write @eq:brk-time in the basis of the places. A molecule that starts above has, after a short time, the amplitude $i\,\Delta t/(2\hbar)$ for below. So an entry $H_{\mathrm{ba}}$ beside the diagonal is a bridge. It says how fast amplitude goes over from $\lvert\mathrm{a}\rangle$ to $\lvert\mathrm{b}\rangle$. If it is zero, the state stays on its side for ever.

## Lengths and angles stay

The operator $\hat{U}(t)$ is unitary. In @eq:brk-evolution every factor $e^{-iE_nt/\hbar}$ has the size 1, so no component grows or shrinks. You can also see this from the equation, for every pair of states.

::: derivation der:brk-keep (The bracket of two moving states)
Let $\lvert\psi\rangle$ and $\lvert\phi\rangle$ both follow @eq:brk-time. By the product rule the rate of their bracket has two terms:
$$ i\hbar\,\frac{\mathrm{d}}{\mathrm{d}t}\,\langle\phi\vert\psi\rangle = \langle\phi\rvert\,\hat{H}\,\lvert\psi\rangle - \langle\psi\rvert\,\hat{H}\,\lvert\phi\rangle^* . $$
The second term is the star of the equation for $\lvert\phi\rangle$. The star changes the sign of $i$, and that gives the minus. By @eq:brk-hermitian-bracket the two terms are equal, because $\hat{H}$ is Hermitian. So
$$ \langle\phi(t)\vert\psi(t)\rangle = \langle\phi(0)\vert\psi(0)\rangle . $$ {#eq:brk-keep}
:::

With $\phi = \psi$ this says that the probabilities always add up to 1. With two different states it says more. All states turn together, like points painted on a ball. Two starts that were hard to tell apart stay so, and two orthogonal ones stay orthogonal.

So a state has two ways to change, and @fig:brk-two-changes compares them. Between two measurements rule 6 turns all arrows together. Nothing is lost, and with $\hat{U}^\dagger$ you could turn everything back. At a measurement rule 5 throws each arrow onto one of the axes. Afterwards nothing tells you where it came from. Different starts can end in the same state.

::: figure fig:brk-two-changes {fig=q2-05-two-changes width=1}
The two ways in which states change. (a) Between two measurements three arrows turn together, and the angles between them stay. (b) At a measurement with the result $+1$ all three end in the same state.
:::

## A machine that cannot exist

A single photon with an unknown direction cannot be measured well. One crystal gives you one result, and the photon is changed. It would help to have copies. With a million photons in the same state you could try all angles. So let us build a copying machine. A photon in any state $\lvert\psi\rangle$ goes in together with a blank photon, and two photons in the state $\lvert\psi\rangle$ come out.

::: derivation der:brk-clone (No copies of an unknown state)
The machine is a physical system, so it follows rule 6 and keeps all brackets. For two photons together the brackets multiply, as the probabilities of independent events do. Feed the machine once with $\lvert\psi\rangle$ and once with $\lvert\phi\rangle$, and call $z = \langle\phi\vert\psi\rangle$.

Before the machine the blank photon is the same both times, so its bracket is 1. The bracket of the pairs is $z \times 1$. Behind the machine both photons carry the copied state, and the bracket is $z \times z$. By @eq:brk-keep the two are equal:
$$ z = z^2 . $$
This has only the solutions $z = 1$ and $z = 0$. So the machine can copy two states only if they are equal or orthogonal. For $\lvert\mathrm{H}\rangle$ and $\lvert45°\rangle$, with $z = 0.71$, it must fail.
:::

William Wootters and Wojciech Zurek published this in 1982, in a paper of two pages [@wootters1982]. Dennis Dieks found it in the same year. No later engineer can get around it, because the argument needs nothing but the rules. It is bad news for anyone who wants to know the state of one photon. And it is good news for secret messages: a spy cannot keep a copy of a photon and send the original on. A page of this book can be copied, by the way. Its letters are states that are orthogonal to each other.

::: check chk:brk-time
1. Ammonia starts above the plane. At which time is the probability to find it above 0.75 for the first time?
2. The state $\lvert\mathrm{e}\rangle$ of ammonia is left in peace for a day. What has changed? What would you measure?
3. A machine copies every photon that is $\lvert\mathrm{H}\rangle$ or $\lvert\mathrm{V}\rangle$ without a fault. What does it make of $\lvert45°\rangle$: two photons in this state?
:::
