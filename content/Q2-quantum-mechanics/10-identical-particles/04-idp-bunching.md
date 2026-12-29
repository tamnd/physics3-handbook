---
title: Together or apart
---

Two particles without charge sit in a box and do not act on each other at all. Can the place of one tell you something about the place of the other? For particles that differ, no. For identical particles, yes. This section measures the effect with a ruler, first in a box and then with atoms that fall on a detector.

## The mean distance

The simplest number to ask for is the mean of the squared distance, $\langle(x_1 - x_2)^2\rangle$. Take one particle in the state $a$ and one in $b$. Write $\langle x\rangle_a$ for the mean of $x$ in the state $a$, and $x_{ab}$ for the integral of $a^*(x)\,x\,b(x)$ over the box.

::: derivation der:idp-distance (The sign in the distance)
*Three parts.* Multiply out:
$$ \langle(x_1 - x_2)^2\rangle = \langle x_1^2\rangle + \langle x_2^2\rangle - 2\,\langle x_1x_2\rangle . $$

*The squares.* In $\psi_\pm$ each particle is in $a$ or in $b$ with equal weight. The cross terms contain the integral of $a^*b$, which is zero. So $\langle x_1^2\rangle = \langle x_2^2\rangle = \frac12\bigl(\langle x^2\rangle_a + \langle x^2\rangle_b\bigr)$, for both signs.

*The product.* Here the cross terms stay. The two direct terms give $\langle x\rangle_a\langle x\rangle_b$. Each of the two cross terms is an integral over $x_1$ times an integral over $x_2$, and together they give $\pm|x_{ab}|^2$. So
$$ \langle x_1x_2\rangle = \langle x\rangle_a\langle x\rangle_b \pm |x_{ab}|^2 . $$
:::

Put the parts together:
$$ \langle(x_1 - x_2)^2\rangle_\pm = \langle x^2\rangle_a + \langle x^2\rangle_b - 2\,\langle x\rangle_a\langle x\rangle_b \mp 2\,|x_{ab}|^2 . $$ {#eq:idp-distance}
Without the last term this is the result for two particles that differ. The last term is new. Bosons are closer together than that, and fermions are farther apart.

::: example ex:idp-box-distance (How far apart in a box?)
Two particles are in a box of the length $L$, one in $\psi_1$ and one in $\psi_2$. Find the root of the mean squared distance for two particles that differ, for bosons, and for fermions with the same spin.

*Numbers for the box.* The mean place is $\frac12L$ in both states. The mean of the square is $\langle x^2\rangle_n = L^2\,\bigl(\frac13 - \frac{1}{2n^2\pi^2}\bigr)$. This gives $0.28267\,L^2$ and $0.32067\,L^2$. The integral of $\psi_1\,x\,\psi_2$ is $-16L/9\pi^2 = -0.1801\,L$, so $2\,|x_{12}|^2 = 0.06489\,L^2$.

*Particles that differ.* $0.28267 + 0.32067 - 2 \times 0.25 = 0.10334$. The root is $0.321\,L$.

*Bosons.* $0.10334 - 0.06489 = 0.03845$. The root is $0.196\,L$.

*Fermions.* $0.10334 + 0.06489 = 0.16823$. The root is $0.410\,L$.

*Read it.* Fermions are about twice as far apart as bosons. The three pairs have the same energy, $E_1 + E_2$, and the density of a single particle is the same too.
:::

@fig:idp-distance shows more than the mean. The most frequent distance of two bosons is zero. For fermions the curve starts at zero, and it has its top at a little more than a third of the box.

::: figure fig:idp-distance {fig=q2-10-distance width=0.9}
How probable is each distance of two particles in a box, one in $\psi_1$ and one in $\psi_2$? The area under each curve is 1.
:::

## It is not a force

It looks as if bosons attract each other and fermions push each other away. Many books speak of an "exchange force". But a force belongs to a term in the Hamiltonian, and there is none here. A force does work when the distance changes, and the energy $E_1 + E_2$ does not depend on the sign. It is better to say what happens: of all the arrangements of two particles, the sign makes some more probable and some less.

When may you forget the sign? Look at $x_{ab}$. If the waves $a$ and $b$ do not overlap, the product $a^*b$ is zero everywhere, and so is the integral. Then @eq:idp-distance is the same for bosons, for fermions, and for particles that differ. An electron in your finger and an electron on the Moon do not overlap. You need not write an antisymmetric function for the two, although you may. This is good news, for otherwise we could not talk about one electron without all the others in the world.

## Atoms that fall

Can you see the effect with free particles, without a box? A group in Amsterdam and Orsay did it in 2007 with the two kinds of helium [@jeltes2007]. The two gases had almost the same temperature and the same size. Only the family was different.

::: experiment xp:idp-falling (Pairs of falling atoms)
A magnetic trap holds a cloud of about 70 000 helium atoms at half a millionth of a kelvin. The cloud is long and thin, and from top to bottom its rms size is only $s = \qty{12}{\micro m}$. The trap is switched off, and the atoms fall. On a detector $\qty{63}{cm}$ below, each atom that is counted gives its place and its time. The cloud arrives as a big soft ball of a few centimetres. The physicists took all pairs of atoms and measured how far apart the two landed. Then they compared the number of pairs with the number that chance would give. They did this with about 1000 clouds of helium 4 and 1000 clouds of helium 3 [@jeltes2007].
:::

::: figure fig:idp-falling {fig=q2-10-falling width=1}
The number of pairs with the distance $d$ along the vertical, divided by the number that chance gives [@jeltes2007]. Red dots: helium 4, bosons. Black dots: helium 3, fermions. The curves have the form of @eq:idp-pairs, with a smaller contrast.
:::

@fig:idp-falling shows the result. Far apart, both kinds land independently of each other, and the ratio is 1. Pairs of helium 4 that land less than a millimetre apart are too frequent. Pairs of helium 3 are too rare. Yet the atoms were far apart most of the time, and they hardly touched each other on the way.

What brings the pair together? Take two atoms that start at the places A and B in the cloud, @fig:idp-two-ways. Later one atom lands at the point 1 and one at the point 2. This can happen in two ways. Either the atom from A lands at 1 and the one from B at 2. Or the atom from A lands at 2 and the one from B at 1. In the end the same thing has happened: one atom at 1 and one at 2. No label tells which way it was. So the amplitudes of the two ways add for bosons, and they subtract for fermions.

::: figure fig:idp-two-ways {fig=q2-10-two-ways width=1 interactive=idp-pairs}
Two atoms start at A and B and land at 1 and 2. There are two ways, and nothing at the end tells which one it was. The amplitudes of the two ways are added or subtracted. In the moving figure pairs of atoms fall on a detector, and you see how the distances fill a histogram.
:::

::: derivation der:idp-pairs (How close is close?)
*A wave far away.* An atom that has travelled the distance $D$ in the time $t$ has the momentum $mD/t$. Its wave has the wavenumber $k = mD/\hbar t$ there.

*Point 1.* Let B lie by $r$ higher than A. The atom from B travels by $r$ farther. This changes the phase of its wave at the point 1 by $k_1r$.

*Point 2.* In the same way the phase changes by $k_2r$ at the point 2. If the points are $d$ apart, $k_1$ and $k_2$ differ by $md/\hbar t$.

*Two ways.* In the first way the atom from B lands at 2, and in the second way it lands at 1. The phases of the two ways differ by
$$ \delta = (k_1 - k_2)\,r = \frac{m\,r\,d}{\hbar t} . $$ {#eq:idp-phase}
Two amplitudes of equal size, with this phase between them, give a probability in proportion to $1 \pm \cos\delta$.

*All pairs.* The atoms of a cloud start at many distances $r$. For $d = 0$ all pairs have $\delta = 0$. For a large $d$ the cosines of the pairs cancel. If the cloud is a Gaussian with the rms size $s$, the mean of the cosine is $e^{-(d/\ell)^2}$ with $\ell = \hbar t/ms$.
:::

So the number of pairs, divided by the number from chance, is
$$ g(d) = 1 \pm e^{-(d/\ell)^2} , \qquad \ell = \frac{\hbar t}{m\,s} . $$ {#eq:idp-pairs}
At $d = 0$ it is 2 for bosons and 0 for fermions. The dip and the bump have the width $\ell$. It is large if the cloud is small, like the pattern behind a narrow slit.

::: example ex:idp-helium-width (The width of the dip)
The atoms fall $\qty{63}{cm}$. Calculate $\ell$ for both kinds of helium with $s = \qty{12}{\micro m}$.

*Time.* $t = \sqrt{2 \times 0.63/9.81}\,\mathrm{s} = \qty{0.358}{s}$.

*Helium 3.* The mass is $\qty{5.01e-27}{kg}$. So $\ell = \hbar t/ms = \qty{0.63}{mm}$.

*Helium 4.* The mass is $\qty{6.65e-27}{kg}$, and $\ell = \qty{0.47}{mm}$.

*Compare.* The measured widths are $0.75 \pm 0.07$ and $0.56 \pm 0.08$ millimetres. Both are a little larger than calculated. The size of the cloud drops out of their ratio. It should be the inverse ratio of the masses, 1.33, and the measured one is $1.3 \pm 0.2$.
:::

Why does the measured curve rise only to 1.03 and not to 2? The cloud is $\qty{110}{\micro m}$ long, nine times its thickness. So by @eq:idp-pairs the pattern in this direction is only one ninth as wide, less than a tenth of a millimetre. The detector blurs the distances there by half a millimetre. So most of the pairs that it calls close are not close enough. The blurring takes away most of the contrast, and it does so for both kinds.

The numbers are small, but the message is strong. Neutral atoms, far apart and without any force between them, land in pairs or avoid each other. One neutron in the nucleus decides which of the two they do.

::: check chk:idp-bunching
1. Two electrons are in a box, one in $\psi_1$ and one in $\psi_2$. One has the spin up and the other one the spin down, and you measure the spins too. Which of the three curves in @fig:idp-distance belongs to them?
2. The cloud of helium 3 is made twice as large. What happens to the width $\ell$ of the dip?
3. A particle is in the left half of a long tube, and a second one of the same kind is in the right half. A wall in the middle keeps them apart. Does the sign matter for their mean distance?
:::
