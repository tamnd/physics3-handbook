---
title: Spin and place in one state
---

So far the spin has lived by itself. But an atom also has a place, and in the magnet of Stern and Gerlach the two become one story: the spin decides which way the atom flies. This section writes down one state for both. Then it comes back to the question when a magnet has measured something.

## Two wave functions

Ask an atom where it is and whether its spin is up or down along $z$. For each point in space there are two amplitudes. So the atom has two wave functions, $\psi_+(\mathbf{r})$ and $\psi_-(\mathbf{r})$. The density for "here, with the spin up" is $|\psi_+|^2$, and the total is
$$ \int \bigl(|\psi_+|^2 + |\psi_-|^2\bigr)\,\mathrm{d}V = 1 . $$ {#eq:spn-two-waves}
If you only want to know the place, add the two densities. If you only want to know the spin, take the two integrals.

In the simplest case both functions have the same shape, $\psi_+ = a\,\psi$ and $\psi_- = b\,\psi$. Then the spin has the list $(a, b)$ wherever you find the atom, and place and spin know nothing of each other. An electron in hydrogen is of this kind, as long as we leave out the tiny magnetic forces. Each of its wave functions can stand with the spin up or with the spin down. This is why a level has $2n^2$ states and not $n^2$ (@sec:hyd-counting). Chapter 10 builds the table of the elements with these numbers.

## What the magnet does

The field between the poles is strong, and it changes with the height $z$. Near the beam it is $B_0 + Gz$ with the gradient $G$. We take only the component along $z$. The parts across it turn the force around many times, and their effect averages out (@sec:stg-gradient). The energy has the motion and the magnet in it, and $\hat{S}_z$ gives $\pm\frac12\hbar$. So the Schrödinger equation falls apart into two:
$$ i\hbar\,\frac{\partial\psi_\pm}{\partial t} = -\frac{\hbar^2}{2m}\nabla^2\psi_\pm \mp \tfrac12\gamma\hbar\,(B_0 + Gz)\,\psi_\pm . $$ {#eq:spn-two-equations}
In one equation the energy grows with the height, and in the other it falls by the same amount. By the rule for the means (@eq:wfn-ehrenfest) each packet is pushed with a constant force $\pm\frac12\gamma\hbar G$. For a silver atom this is one Bohr magneton times the gradient, the force of Q1. But there we had to say that an atom goes up or down. Here one atom has two packets, and both of them move, @fig:spn-magnet-waves. Which one goes up depends on the signs of $\gamma$ and $G$. We let the field get weaker upwards. Then the part with the spin up is the one that moves up.

::: figure fig:spn-magnet-waves {fig=q2-09-magnet-waves width=1}
An atom with the spin along $+x$ in a magnet with a gradient along $z$. The densities $|\psi_+|^2$ (red) and $|\psi_-|^2$ (black) against the height, at four times. At first they lie on top of each other, and then they part.
:::

After the magnet the state is
$$ \psi_+(\mathbf{r})\,\lvert{+z}\rangle + \psi_-(\mathbf{r})\,\lvert{-z}\rangle , $$ {#eq:spn-joined-state}
with two functions in two different places. Now the place knows the spin. If you find the atom in the upper beam, the spin along $z$ is sure. This is how a magnet lets you see a spin: it moves the answer into the place, and a place leaves a spot on a plate.

## Where does the old answer go?

The atoms came with $\lvert{+x}\rangle$. In a magnet along $x$ they would all have given $+\frac12\hbar$. What would they give behind the magnet along $z$?

::: derivation der:spn-overlap (The mean across)
At each point $\hat{\sigma}_x$ exchanges the two functions. So the mean is
$$ \langle S_x\rangle = \tfrac12\hbar\int\bigl(\psi_+^*\psi_- + \psi_-^*\psi_+\bigr)\,\mathrm{d}V = \hbar\,\operatorname{Re}\int\psi_+^*\psi_-\,\mathrm{d}V . $$ {#eq:spn-overlap}
At the start both functions are $\psi/\sqrt2$. The integral is $\frac12$, and $\langle S_x\rangle = \frac12\hbar$. When the two packets no longer touch, at every point one of the two factors is zero. Then $\langle S_x\rangle = 0$.
:::

The sure answer along $x$ is gone. It goes much earlier than you may think, long before the beams part.

::: example ex:spn-silver-fan (Silver in the magnet of 1922)
The gradient is $\qty{1000}{T/m}$, the beam is $\qty{0.03}{mm}$ high, and the atoms fly at $\qty{639}{m/s}$. At which point in the magnet is the answer along $x$ lost?

*Turning.* At each height the spin turns around the field with the rate $\omega_\mathrm{L} = |\gamma|(B_0 + Gz)$. Between the top and the bottom of the beam the field differs by $\qty{1000}{T/m} \times \qty{3e-5}{m} = \qty{0.030}{T}$. So the rates differ by $\qty{28.0}{GHz/T} \times \qty{0.030}{T} = \qty{0.84}{GHz}$.

*Time.* After $1/\qty{0.84}{GHz} = \qty{1.2}{ns}$ the bottom is one full turn ahead of the top. Now the spins in the beam point in all directions across the field, and their mean is zero.

*Way.* In this time the atom flies $\qty{0.76}{\micro m}$. The magnet is $\qty{3.5}{cm}$ long. By then the two packets have moved apart by $\qty{0.07}{pm}$, and an atom is thousands of times larger.

*Read it.* The mean across is lost at the entrance, @fig:spn-fan. The splitting that you see on the plate comes much later.
:::

::: figure fig:spn-fan {fig=q2-09-fan width=1}
The direction across the field for five heights in the beam, seen against the field, at five times. The time is in units in which the bottom gains one full turn on the top. The turning of the middle is left out.
:::

## Lost, or only spread out?

Look at @fig:spn-fan again. Nothing has been destroyed. At each height the spin still has a sharp direction, and you can calculate it. A second magnet with the opposite gradient gives back to the top what it has lost against the bottom. It brings the packets together as well. If it does so exactly, the atoms leave with $\lvert{+x}\rangle$, all of them. This is what the joined beams in @tbl:spn-joined did. Every step was a step of the Schrödinger equation, and such a step can be undone.

It is different when something else takes note of the path. Let a detector go into the state $\lvert D_+\rangle$ for the upper beam and into $\lvert D_-\rangle$ for the lower one. Then the state of all is
$$ \psi_+\,\lvert{+z}\rangle\,\lvert D_+\rangle + \psi_-\,\lvert{-z}\rangle\,\lvert D_-\rangle . $$ {#eq:spn-trace}
In the mean of $S_x$ each product $\psi_+^*\psi_-$ now has the factor $\langle D_+\vert D_-\rangle$. If the detector is any good, its two states are orthogonal. Then the factor is zero, and it stays zero when you join the beams. To bring the old answer back, you would have to undo the detector too. That means all its electrons, and all the light and heat that it has given off.

In practice nobody can do that. So here is the honest rule for the sentence "the magnet has measured the spin". The magnet joins the spin to the path. The measurement is done when the path is joined to so many other things that nobody can take it back. Where exactly this line lies, and whether nature draws one, is a question for Volume Q5.

::: check chk:spn-space
1. An atom has $\psi_+ = 0.6\,\psi$ and $\psi_- = 0.8i\,\psi$ with one normalized function $\psi$. Which probability has the spin up along $z$? Does it depend on the place?
2. How many states has the level $n = 3$ of hydrogen with the spin?
3. Two packets have parted completely. A friend says: "So now each atom is either up or down." Which experiment would show that this is too much?
:::
