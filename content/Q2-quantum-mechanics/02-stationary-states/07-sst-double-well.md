---
title: Two wells side by side
---

Put two equal wells next to each other, with a barrier between them. A ball in the left well stays there for ever if its energy is below the top of the barrier. An electron does not. This section finds its levels, and shows how the electron goes over to the other side and comes back.

## One level becomes two

Start with two wells far apart. An electron can be in the left one or in the right one, with the same energy $E_1$ in both. So the level $E_1$ belongs to two states.

Now bring the wells closer. The potential has a mirror in the middle, and by @sec:sst-shape every bound state is even or odd. So neither "left" nor "right" is a state with one energy. The two lowest states are the sum and the difference of the two, @fig:sst-pair. In the even state $\psi_\mathrm{e}$ the bumps in the two wells have the same sign, in the odd state $\psi_\mathrm{o}$ opposite signs.

::: figure fig:sst-pair {fig=q2-02-pair width=1}
The two lowest states of two wells of $\qty{0.5}{nm}$ and $\qty{10}{eV}$, for three barriers. Solid line: the even state. Dashed line: the odd state. (a) A barrier of $\qty{0.3}{nm}$. Inside the wells the two curves differ only in sign. (b) $\qty{0.2}{nm}$. (c) $\qty{0.1}{nm}$. The even curve now runs high through the barrier.
:::

Outside the barrier the two look nearly the same. The difference is in the barrier itself. The odd state has a node in the middle, so it must come down to zero there. The even state may stay above zero. It needs less bending inside the wells, its wavelength is a little longer, and its kinetic energy is lower. So the even state lies below the odd one. This also agrees with the rule of the nodes.

The difference $\Delta = E_\mathrm{o} - E_\mathrm{e}$ is called the **tunnel splitting**. "Tunnel" is the word for a wave that reaches through a region where $E < U$. @tbl:sst-splitting gives the numbers for the wells of @fig:sst-pair, solved by the method of the circle and checked with the program of @sec:sst-matrix.

| Barrier (nm) | $E_\mathrm{e}$ (eV) | $E_\mathrm{o}$ (eV) | $\Delta$ (eV) |
| --- | --- | --- | --- |
| 0.1 | 0.8750 | 1.0299 | 0.1549 |
| 0.2 | 0.9442 | 0.9771 | 0.0329 |
| 0.3 | 0.9575 | 0.9646 | 0.0071 |
| 0.4 | 0.9603 | 0.9618 | 0.0015 |
| none (one well) | 0.9610 | | |

: The lowest pair of levels of two wells of $\qty{0.5}{nm}$ and $\qty{10}{eV}$. {#tbl:sst-splitting}

## How the barrier counts

Each $\qty{0.1}{nm}$ of barrier makes the splitting 4.7 times smaller. Where does this factor come from?

The two wells know of each other only through the tails. In the barrier each tail falls as $e^{-\kappa x}$ with $\kappa = \sqrt{2m(U_0 - E)}/\hbar$. For a barrier of the width $b$, the tail of the left well arrives at the right well with the factor $e^{-\kappa b}$. The splitting follows this factor:
$$ \Delta \propto e^{-\kappa b} . $$ {#eq:sst-splitting}
Here $U_0 - E$ is $\qty{9.04}{eV}$, so $1/\kappa = \qty{0.065}{nm}$. For $\qty{0.1}{nm}$ this gives $e^{-1.54} = 1/4.7$, as in the table. On a logarithmic scale the splitting is a straight line, @fig:sst-splitting.

::: figure fig:sst-splitting {fig=q2-02-splitting width=0.8}
The splitting against the width of the barrier, on a logarithmic scale. Dots: the lowest pair of @tbl:sst-splitting. Squares: the second pair, which lies higher in the wells. Its tails are longer, so it splits more, and its line is less steep.
:::

An exponential turns small changes into large ones. One more layer of atoms in a barrier can change the splitting by a factor of ten or more. Chapter 3 uses this for a microscope that sees single atoms.

## An electron that starts on the left

Put the electron into the left well at $t = 0$. This start is not a state with one energy. It is the sum
$$ \Psi(x,0) = \frac{1}{\sqrt2}\,(\psi_\mathrm{e} + \psi_\mathrm{o}) . $$ {#eq:sst-left}
On the left the two bumps add, and on the right they cancel. You know what a sum of two states does (@sec:sst-motion). The two clocks turn at different rates. After half a period the sum has become a difference, and the electron is on the right. The time for this is
$$ t_\mathrm{over} = \frac{h}{2\Delta} . $$ {#eq:sst-over}
Then it goes back. @fig:sst-over shows the way.

::: figure fig:sst-over {fig=q2-02-over width=1 interactive=sst-double}
The density of an electron that starts in the left well, for the barrier of $\qty{0.1}{nm}$. The way over takes $\qty{13}{fs}$. At half of this time the density is equal on both sides.
:::

M2 showed you the same with two pendulums and a weak spring (@sec:cpl-beats). Push one of them, and after a while it hangs still and the other one swings. The modes of the pair are "together" and "against each other", and their two frequencies are nearly equal. The weaker the spring, the longer the way over.

::: example ex:sst-over (A thicker barrier)
How long does the electron need for the way over if the barrier is $\qty{0.3}{nm}$ wide? How often does an electron of this energy hit the wall of its well in that time?

With $\Delta = \qty{0.00705}{eV}$,
$$ t_\mathrm{over} = \frac{h}{2\Delta} = \qty{2.93e-13}{s} , $$
which is $\qty{293}{fs}$. A ball with the kinetic energy $E_1 = \qty{0.961}{eV}$ has the speed $\qty{5.8e5}{m/s}$. It crosses the well of $\qty{0.5}{nm}$ in $\qty{0.86}{fs}$. So it would hit the barrier once in $\qty{1.7}{fs}$, about 170 times before the electron is over.
:::

Do not think of 170 blind attempts and one lucky jump. Nothing jumps here. The probability on the left falls smoothly from 1 to 0 as $\cos^2(\pi t/2t_\mathrm{over})$, and the probability on the right grows by the same amount. In between, a measurement finds the electron on the left or on the right, with these probabilities. Without a measurement it is in the superposition @eq:sst-left, with one of the clocks ahead of the other.

In 1991 Karl Leo and others at Bell Laboratories made such a pair from two layers of gallium arsenide with a thin barrier [@leo1991]. A short pulse of light put electrons into one of the layers. They then watched the electrons swing between the two, with a period of about a picosecond.

## The molecule that turns inside out

Nature has made a double well with better precision than any laboratory. The ammonia molecule, $\mathrm{NH_3}$, is a low pyramid. Three hydrogen atoms form the base, and the nitrogen atom sits $\qty{0.038}{nm}$ above it. It could sit just as well $\qty{0.038}{nm}$ below. The two forms are mirror images with the same energy, and in the flat position between them the energy is $\qty{0.25}{eV}$ higher. That is a barrier (@fig:sst-ammonia).

::: figure fig:sst-ammonia {fig=q2-02-ammonia width=1}
(a) The ammonia molecule with the nitrogen atom above and below the plane of the hydrogen atoms. (b) The potential energy against the height of the nitrogen atom, with the lowest two pairs of levels. The splitting of the lower pair is too small to see here. It is 2500 times smaller than the barrier is high.
:::

So the lowest state of this motion is a pair of levels. Light with the frequency $\Delta/h$ takes the molecule from the lower one to the upper one. In 1934 Claud Cleeton and Neal Williams at the University of Michigan built tiny radio tubes, which make waves of about a centimetre. They sent the waves through ammonia, and the gas absorbed most strongly near $\qty{1.25}{cm}$ [@cleeton1934]. This was the first spectrum ever taken with microwaves. Today the frequency of the strongest line is known to many digits. It is $\qty{23.87}{GHz}$.

::: example ex:sst-ammonia (From a radio wave to a molecule)
Find the splitting that belongs to $\qty{23.87}{GHz}$, and the time that the nitrogen atom needs to go to the other side.

With $f = \qty{23.87}{GHz}$ the splitting is
$$ \Delta = hf = \qty{1.582e-23}{J} , $$
which is $\qty{98.7}{\micro eV}$. The time for the way over is $h/(2\Delta) = 1/(2f)$:
$$ t_\mathrm{over} = \frac{1}{2f} = \qty{2.09e-11}{s} . $$
So a molecule that starts with its nitrogen atom above has it below after $\qty{21}{ps}$. In this time an air molecule at room temperature flies about $\qty{10}{nm}$.
:::

A splitting of $\qty{98.7}{\micro eV}$ is tiny next to the barrier of $\qty{0.25}{eV}$. That is the exponential @eq:sst-splitting at work, with the mass inside $\kappa$. The next vibration of the molecule lies closer to the top of the barrier. Its splitting is $\qty{4.4}{meV}$, 45 times larger. For a heavier molecule the way over takes longer. Large molecules with a left and a right form, such as sugar, stay in the form in which they were made.

::: check chk:sst-double-well
1. Two wells are so far apart that the splitting is $\qty{1.0}{neV}$. How long does an electron need to go over?
2. Why does the even state have the lower energy? Answer with the word "wavelength".
3. In ammonia made with deuterium, the heavier form of hydrogen, is the line at a higher or a lower frequency than $\qty{23.87}{GHz}$?
:::
