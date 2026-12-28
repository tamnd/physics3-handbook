---
title: Motion from states at rest
---

Every start is a sum of states that stand still. Now let the time run. Two things in the sum behave in opposite ways. The energies stay as they are, and the density starts to move.

## What a measurement of the energy finds

Measure the energy of an electron in the superposition $\Psi = \sum_n c_n\psi_n e^{-iE_nt/\hbar}$. Two facts are well tested by experiment:

- The result is always one of the energies $E_n$, never a value in between.
- The result $E_n$ comes with the probability $|c_n|^2$.

This is Born's rule once more. For the place, the probability came from the square of the amplitude at $x$. For the energy, it comes from the square of the amplitude of $\psi_n$. The two checks that we can make here both work. The probabilities add up to 1, by @eq:sst-total. And a state with one term, $c_n = 1$, gives $E_n$ each time, as @eq:sst-sharp demands. Chapter 5 of this volume states the rule for every quantity that can be measured.

Take many electrons in the same state and average their energies. Each $E_n$ enters with its probability:
$$ \langle E \rangle = \sum_{n=1}^{\infty} |c_n|^2 E_n . $$ {#eq:sst-energy-mean}
The integral of @eq:sst-mean-energy gives the same number, because the products of two different states drop out. No time appears in it. The clocks turn, but $|c_n e^{-iE_nt/\hbar}|^2 = |c_n|^2$. So in a potential that does not change, each probability $|c_n|^2$ is constant, and so is the mean energy. This is how the conservation of energy looks in quantum mechanics.

An equal sum of the two lowest states of the box of $\qty{1}{nm}$ has the mean energy $(0.376 + 1.504)/2 = \qty{0.940}{eV}$. No measurement ever gives this number. Half of the results are $\qty{0.376}{eV}$, the other half $\qty{1.504}{eV}$. That settles the third question of the start.

After the measurement the electron has the energy that was found. Its wave function is now that one state $\psi_n$, and the superposition is gone.

## Two clocks and one swing

Now let time run, and watch the density. Take the two lowest states with equal parts, $c_1 = c_2 = 1/\sqrt{2}$.

::: derivation der:sst-beat (The density of two states)
The two clocks turn at different rates. Take the square of the absolute value of the sum, as for two slits in @eq:wfn-cross-term:
$$ |\Psi|^2 = \tfrac12\left|\psi_1 e^{-iE_1t/\hbar} + \psi_2 e^{-iE_2t/\hbar}\right|^2 . $$
The square of each term gives a density at rest, $\tfrac12\psi_1^2 + \tfrac12\psi_2^2$. The product of the two terms holds both clocks. One of them comes with its complex conjugate, so only their difference is left:
$$ \tfrac12\psi_1\psi_2\left(e^{i(E_2 - E_1)t/\hbar} + e^{-i(E_2 - E_1)t/\hbar}\right) = \psi_1\psi_2\cos\frac{(E_2 - E_1)t}{\hbar} . $$
:::

The density of the two states together is
$$ |\Psi(x,t)|^2 = \tfrac12\psi_1^2 + \tfrac12\psi_2^2 + \psi_1\psi_2\cos\frac{(E_2 - E_1)\,t}{\hbar} . $$ {#eq:sst-beat}

Read it from left to right. The first two terms stand still. The third one swings up and down with the period
$$ T = \frac{h}{E_2 - E_1} . $$ {#eq:sst-period}

What does the swing look like? The product $\psi_1\psi_2$ is positive in the left half of the box and negative in the right half (@fig:sst-products). At $t = 0$ the cosine is 1. The density is then high on the left and low on the right. Half a period later the cosine is $-1$, and the electron is mostly on the right. After a whole period it is back. @fig:sst-slosh shows half a swing.

::: figure fig:sst-slosh {fig=q2-02-slosh width=1 interactive=sst-sum}
The density of an equal sum of the two lowest box states over half a period. It moves from the left side of the box to the right side. In the second half of the period it goes back the same way.
:::

This answers the question of the chapter. Each single state has a clock, and nobody can see it turn. Two states together have a difference between two clocks, and this difference can be seen. When the clocks agree, the two waves add on the left and cancel on the right. When they point in opposite directions, it is the other way round. The motion is interference, now between two energies instead of two slits.

You know the effect from sound. Two strings that are nearly in tune give beats, and the rate of the beats is the difference of the two frequencies (@sec:cpl-beats).

::: example ex:sst-slosh (How fast is the swing?)
An electron is in the state of @fig:sst-slosh, in the box of $\qty{1.00}{nm}$ of @ex:sst-nanobox. Find the period, the path of the mean position, and its largest speed.

The two levels differ by $E_2 - E_1 = 3E_1$, which is $\qty{1.81e-19}{J}$ or $\qty{1.128}{eV}$. So
$$ T = \frac{h}{E_2 - E_1} = \qty{3.67e-15}{s} , $$
about $\qty{3.7}{fs}$. For the mean position, multiply @eq:sst-beat by $x$ and integrate. The first two terms give $a/2$ together. The third needs the integral of $x\psi_1\psi_2$, which is $-16a/(9\pi^2)$. So
$$ \langle x \rangle = \frac{a}{2} - \frac{16a}{9\pi^2}\cos\frac{2\pi t}{T} . $$
The mean position swings by $0.18a$, or $\qty{0.18}{nm}$, to each side of the middle, @fig:sst-mean. For a swing of this form the largest speed is $2\pi/T$ times the swing:
$$ v_\mathrm{max} = \frac{2\pi}{T}\,\frac{16a}{9\pi^2} = \qty{3.1e5}{m/s} . $$
A ball with the energy $E_1$ has a speed of nearly the same size, $\qty{3.6e5}{m/s}$.
:::

::: figure fig:sst-mean {fig=q2-02-mean width=0.8}
The mean position in the box of @ex:sst-slosh over two periods. The dashed line is the middle of the box. The mean never reaches the walls at 0 and $\qty{1}{nm}$.
:::

## The same frequency as the light

Look at the frequency of the swing. It is $1/T = (E_2 - E_1)/h$. This is Bohr's formula for the light that an atom sends out when it goes from the level $E_2$ to the level $E_1$ (@sec:bhr-bohr-model). Here it is a frequency of light with a wavelength of $\qty{1.10}{\micro m}$.

Bohr had to assume the formula. In his model nothing swings with that frequency, and this troubled physicists for years. Now you see what swings. The electron carries a charge, and in the superposition its charge goes to and fro exactly $(E_2 - E_1)/h$ times a second. A charge that swings sends out light of its own frequency, as in an antenna. In one stationary state the charge density stands still. This is why an atom in its lowest state can last for ever without losing energy.

By this argument a higher state should last for ever too, as long as it is one state and not a sum. Real atoms do leave their higher states, and they send out light when they do. The missing piece is that light is a quantum system as well. Chapter 13 comes back to this.

## A sum is not a choice

People often say that an electron in this superposition is "either in state 1 or in state 2, and we do not know which". The swing shows that this is wrong.

Prepare a thousand electrons in $\psi_1$ and a thousand in $\psi_2$, and mix them. A measurement of the energy gives half and half, exactly as for the superposition. But the density of the mixture is $\tfrac12\psi_1^2 + \tfrac12\psi_2^2$. It has no third term, and it stands still. The superposition moves, the mixture does not. The energies by themselves cannot tell the two apart, but the place of the electron at different times can.

## Many states, and a return

With more than two states, each pair adds its own term with its own difference of clocks. The density is then a sum of many swings. A narrow packet of many states runs to the wall, bounces, and runs back, much as a ball does (@sec:wfn-newton). But the packet also gets broader. After some bounces it fills the box, and nothing in the picture looks like a ball any more.

You might expect that this is the end of the story. In a box it is not. The energies are $n^2E_1$, whole multiples of one energy. Wait until the clock of the lowest state has made one full turn. The clock number 2 has then made exactly 4 turns, number 3 has made 9, and so on. All the clocks point as they did at the start. The sum is again what it was, and the packet is back in its first shape. This is a **quantum revival**. It happens at the time
$$ T_\mathrm{rev} = \frac{h}{E_1} = \frac{4ma^2}{\pi\hbar} . $$ {#eq:sst-revival}

@fig:sst-revival follows a packet through its spread to its return. At half the time, the clocks of the even states point as at the start, and those of the odd states point the opposite way. The result is the mirror image of the start, on the other side of the box. At a quarter of the time there are two smaller copies, one on each side. You work out both in @exr:sst-mirror.

::: figure fig:sst-revival {fig=q2-02-revival width=1}
The density of a narrow packet in a box at six times. It starts on the left and moves to the right. (b) It hits the wall. (c) It fills the box. (d) At a quarter of the revival time there are two copies. (e) At half the time there is one packet, mirrored. (f) At the full time the start is back.
:::

::: example ex:sst-revival-times (Two revival times)
Find the revival time for the electron in the box of $\qty{1}{nm}$, and for a dust grain of $\qty{1e-15}{kg}$ whose centre can move over $\qty{1}{\micro m}$.

For the electron it is one turn of its slowest clock, $\qty{11.0}{fs}$, from @ex:sst-nanobox. For the dust grain, with $m = \qty{1e-15}{kg}$ and $a = \qty{1.0e-6}{m}$,
$$ T_\mathrm{rev} = \frac{4ma^2}{\pi\hbar} = \qty{1.2e7}{s} , $$
which is 140 days. During all this time no molecule of air and no particle of light may hit the grain. That is why nobody has seen a dust grain come back.
:::

In atoms the return has been seen. In 1990 John Yeazell, Mark Mallalieu and Carlos Stroud at Rochester put the outer electron of a potassium atom into a superposition of many high levels with a short pulse of light [@yeazell1990]. The packet ran round the atom, lost its shape, and came together again. The levels of an atom are not $n^2E_1$, so its return is not perfect. In a box it is exact.

::: check chk:sst-motion
1. An electron is in the state $0.6\,\psi_1 + 0.8\,\psi_3$ in the box of $\qty{1}{nm}$. What are the possible results of a measurement of its energy, and what is the mean?
2. How long is the period of the density in this state?
3. You multiply $c_2$ in the state of @fig:sst-slosh by $-1$. What changes in the motion?
:::
