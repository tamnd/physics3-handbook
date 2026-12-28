---
title: What stays constant
---

A mean value belongs to a state, and the state moves in time. So the mean value moves as well, at least in general. In this section you will see that its pace is a commutator with $\hat{H}$. This gives Newton's mechanics back, and it tells you at once which quantities never change.

## The pace of a mean value

::: derivation der:cmt-rate (How fast a mean value changes)
In $\langle A\rangle = \langle\psi\vert\hat{A}\vert\psi\rangle$ the state stands twice, on the left and on the right. The Schrödinger equation @eq:brk-time gives the change of both:
$$ \frac{\mathrm{d}}{\mathrm{d}t}\,\lvert\psi\rangle = -\frac{i}{\hbar}\,\hat{H}\,\lvert\psi\rangle , \qquad \frac{\mathrm{d}}{\mathrm{d}t}\,\langle\psi\rvert = +\frac{i}{\hbar}\,\langle\psi\rvert\,\hat{H} . $$
The bra has a star on every number, so its $i$ has the other sign. Now use the product rule:
$$ \frac{\mathrm{d}\langle A\rangle}{\mathrm{d}t} = \frac{i}{\hbar}\,\langle\psi\vert\hat{H}\hat{A}\vert\psi\rangle - \frac{i}{\hbar}\,\langle\psi\vert\hat{A}\hat{H}\vert\psi\rangle . $$
In the first term $\hat{H}$ stands to the left of $\hat{A}$, in the second one to the right.
:::

The two terms make a commutator:
$$ \frac{\mathrm{d}\langle A\rangle}{\mathrm{d}t} = \frac{i}{\hbar}\,\bigl\langle[\hat{H}, \hat{A}]\bigr\rangle . $$ {#eq:cmt-rate}
This holds for every observable whose operator does not contain the time.

Try it with the place and the momentum. The commutators are ready in @eq:cmt-energy, and $i \cdot (-i) = 1$:
$$ \frac{\mathrm{d}\langle x\rangle}{\mathrm{d}t} = \frac{\langle p\rangle}{m} , \qquad \frac{\mathrm{d}\langle p\rangle}{\mathrm{d}t} = -\langle U'(x)\rangle . $$
These are the two laws of Ehrenfest, @eq:wfn-ehrenfest. In Chapter 1 they took a page of integrals. Now they are two lines. This is how Newton's mechanics gets out of the commutators.

## Let the operators move

In @eq:brk-evolution the operator $\hat{U}(t)$ takes the state from the time 0 to the time $t$. Put this into the mean value:
$$ \langle A\rangle_t = \langle\psi(0)\rvert\;\hat{U}^\dagger(t)\,\hat{A}\,\hat{U}(t)\;\lvert\psi(0)\rangle . $$
You can read the right side in two ways. Either the state moves and the operator rests, or the state rests and the operator moves, as $\hat{A}_t = \hat{U}^\dagger\hat{A}\,\hat{U}$. No measurement can tell the two readings apart. The first one is Schrödinger's, and the second one is Heisenberg's.

In the second reading operators follow equations of motion like those of Newton. Take a free particle. Its $\hat{H} = \hat{p}^2/2m$ commutes with $\hat{p}$, so the momentum operator stays as it is. The place operator changes at the steady rate $\hat{p}/m$. So
$$ \hat{p}_t = \hat{p} , \qquad \hat{x}_t = \hat{x} + \frac{t}{m}\,\hat{p} . $$ {#eq:cmt-free-motion}
This is the rule that the last section used for the beam. From it you get the width of any free packet.

::: example ex:cmt-spreading (An electron let out of its box)
An electron is in the lowest state of a box that is $\qty{1.0}{nm}$ wide. Suddenly the walls are gone. How wide is its packet after $\qty{1.0}{fs}$?

*Square.* With @eq:cmt-free-motion the square of the place is
$$ \hat{x}_t^2 = \hat{x}^2 + \frac{t}{m}\,(\hat{x}\hat{p} + \hat{p}\hat{x}) + \frac{t^2}{m^2}\,\hat{p}^2 . $$
Take the mean, and measure $x$ from the middle of the box. The state is real, so the middle term has the mean zero. Both $\langle x\rangle$ and $\langle p\rangle$ are zero too. What is left is
$$ (\Delta x_t)^2 = (\Delta x)^2 + \Bigl(\frac{\Delta p\,t}{m}\Bigr)^2 . $$ {#eq:cmt-spreading}

*Numbers.* From @ex:cmt-box-product you know $\Delta x = 0.181\,a = \qty{0.18}{nm}$ and $\Delta p = \pi\hbar/a$. So $\Delta p/m = \qty{3.64e5}{m/s}$, and in $\qty{1.0}{fs}$ this makes $\qty{0.36}{nm}$. The root of $0.18^2 + 0.36^2$ is 0.41.

The packet is $\qty{0.41}{nm}$ wide, more than twice as wide as at the start. No wave had to be calculated. The equation holds for any real shape, and for a Gaussian it gives @eq:wfn-doubling.
:::

## Quantities that stay

What if $\hat{A}$ commutes with $\hat{H}$? Then the right side of @eq:cmt-rate is zero for *every* state. The mean value stays constant, whatever the state does. And more than the mean stays. If $\hat{A}$ commutes with $\hat{H}$, so does every function of $\hat{A}$, and so does the projection onto each of its values. So each single probability is constant. If you get the value $a$ today, you get it tomorrow as well. We call such a quantity *conserved*.

- The energy is always conserved when nothing outside changes, because $[\hat{H}, \hat{H}] = 0$. In every state each energy keeps its probability for ever.
- The momentum is conserved for a free particle. A force changes it, because $[\hat{H}, \hat{p}] = i\hbar\,U'(\hat{x})$.
- The parity $\hat{M}$ is conserved if $U$ has a mirror. It commutes with $\hat{H}$ then, as Section 3 showed.

::: example ex:cmt-parity (A swinging packet and its mirror image)
The lowest state of a spring is moved to the side by the length $x_0$ and let go. It swings. Which of the quantities place, momentum, energy and parity move, and which stay?

*Move.* The mean place swings between $+x_0$ and $-x_0$, and the momentum swings with it, a quarter of a period ahead. Neither commutes with $\hat{H}$.

*Energy.* It stays at $\frac12\hbar\omega + \frac12m\omega^2x_0^2 = 1.0\,\hbar\omega$.

*Parity.* The mean of $\hat{M}$ is the overlap of the packet with its own mirror image. In units of $x_0$ it is
$$ \langle M\rangle = \frac{1}{\sqrt{\pi}}\int_{-\infty}^{\infty} e^{-(x-1)^2/2}\,e^{-(x+1)^2/2}\,\mathrm{d}x = e^{-1} = 0.37 . $$
The probability of the value $+1$ is $\frac12(1 + 0.37) = 0.68$. So 68 % sit in the even levels 0, 2, 4 and so on.

*Later.* The packet swings to the other side, and its mirror image always moves the opposite way. But 0.37 stays 0.37. When the packet runs through the middle, it lies on top of its image, and you would expect an overlap of 1. The hills do match then. The waves do not, for the packet runs to the left and its image runs to the right. @fig:cmt-rates shows it.
:::

::: figure fig:cmt-rates {fig=q2-06-rates width=1}
The packet of @ex:cmt-parity. (a) The packet (filled) and its mirror image (line) at the start, after an eighth of a period and after a quarter. (b) Four mean values during one period. The place is in units of $x_0$, the momentum in units of $\hbar/x_0$, the energy in units of $\hbar\omega$.
:::

## Where the constants come from

Why is the momentum conserved in empty space? By @eq:cmt-small-move the momentum is the operator that moves a wave along the axis. Move a wave to the side, and then wait. Or wait first, and then move it. If space is the same everywhere, the two orders give the same, @fig:cmt-symmetry. So moving commutes with $\hat{H}$, and therefore the momentum does as well.

::: figure fig:cmt-symmetry {fig=q2-06-symmetry width=1}
Does moving commute with waiting? The filled hill is the start. One way moves it first (upper path), the other way waits first (lower path). (a) In empty space both ways end in the same state. (b) On a spring they do not.
:::

This is the general pattern. *Something is done to a system, and its law stays the same. Then the operator of this action commutes with $\hat{H}$, and there is a conserved quantity.* The mirror gives the parity. Moving gives the momentum. Turning gives the angular momentum, which is the subject of Chapter 7. In a crystal the law is the same only after a step of one spacing, and so only the step itself is conserved (@eq:brk-crystal). Emmy Noether proved the pattern for classical mechanics in 1918 [@noether1918]. In quantum mechanics it takes one line.

Do not mix this up with a state of sharp energy. In such a state *all* mean values are constant, also those of place and momentum. That is a property of one state. A conserved quantity is constant in all states.

::: check chk:cmt-conserved
1. A ball falls, with $U = mgx$. Which of these are conserved: energy, momentum, parity?
2. A particle is in the lowest state of a box. Its mean momentum is constant. Does this show that the momentum is conserved in the box?
3. You measure the parity of a swinging ion today and get $-1$. What do you get when you measure it again after 20 periods?
:::
