---
title: Two kinds of helium
---

Helium has the simplest atom with two electrons. In 1895 its light puzzled everybody who measured it. The lines fell into two sets, and no line joined a level of the one set to a level of the other. Some people thought that the gas was a mixture of two elements. But nobody could separate them. How can one kind of atom behave like two?

## A place and a spin

So far we looked at electrons with the same spin. Now let the spins take part. The state of a pair then has two parts, one for the places and one for the spins. In the simplest case it is a product:
$$ \Psi = \psi(x_1, x_2) \times (\text{state of the two spins}) . $$ {#eq:idp-full}
A swap exchanges the places *and* the spins. For electrons the whole product must change its sign. There are two ways to do this. Either the space part changes its sign and the spin part does not, or it is the other way round.

You know the spin parts already. The three triplet states, with the total spin 1, stay the same when you swap the two spins (@eq:spn-triplet). The singlet state, with the total spin 0, changes its sign (@eq:spn-singlet). So the parts have to be joined crosswise, @fig:idp-space-spin:

- a singlet goes with a symmetric space part,
- a triplet goes with an antisymmetric space part.

::: figure fig:idp-space-spin {fig=q2-10-space-spin width=1}
The two parts of the state of two electrons. The squares show the space part, as in @fig:idp-densities, and the arrows stand for the spin part. The sign in each cell is the sign that the whole state gets in a swap. Only the two cells with a minus sign exist in nature.
:::

This little table has a strange consequence. The spins of the two electrons hardly feel each other. But they decide which space part the pair may have. And the space part decides how often the two electrons are close together.

## The ground state has no choice

Put both electrons of helium into 1s. Then the space part is $a(\vec r_1)\,a(\vec r_2)$. It is symmetric, and there is no antisymmetric one, because @eq:idp-pair gives zero. So the spins must form a singlet. The two directions are opposite, as you would expect from the Pauli principle. The table says a little more: the state is the singlet and not one of the triplet states.

Now lift one electron to 2s. Then both signs are possible, and there are two different states: 1s2s as a singlet and 1s2s as a triplet. The same holds for 1s2p, 1s3s and all others. This is the riddle of 1895. One set of levels has the total spin 0, and the other one has the total spin 1. Light pushes the charge of an electron and hardly touches its spin. So it leads from singlet to singlet and from triplet to triplet, and almost never across.

::: figure fig:idp-helium-levels {fig=q2-10-helium-levels width=1}
The levels of helium with one electron in 1s, measured in electronvolts above the ground state [@kramida2026]. The grey lines on the right show where the levels of hydrogen would lie below the same limit, $\qty{24.59}{eV}$. The ground state itself lies far below the picture.
:::

Look at @fig:idp-helium-levels. Two things are easy to see. Each triplet level lies below its singlet partner. And the two come close to each other when the outer electron has a large $l$. In 1s3d the distance is only $\qty{0.0004}{eV}$.

## Why the triplet lies lower

What makes the difference of $\qty{0.80}{eV}$ between the two levels 1s2s? The first idea is magnetism. The spins are small magnets, and parallel magnets have another energy than opposite ones. But at a distance of $\qty{0.1}{nm}$ this energy is of the order of $10^{-4}\,\mathrm{eV}$. It is thousands of times too small.

The right idea is the electric repulsion. In the triplet state the space part is antisymmetric, so the two electrons are never found at the same place, and seldom close together. In the singlet state they are close together more often than chance would have it. The repulsion depends on the distance, so its mean value differs.

::: derivation der:idp-exchange (Two parts of the repulsion)
*The repulsion.* Its energy is $w(r_{12}) = e^2/4\pi\varepsilon_0r_{12}$, where $r_{12}$ is the distance of the two electrons. Take its mean value with the density of @eq:idp-density, with $\vec r$ in place of $x$.

*The direct part.* The first two terms of the density give the same number. Together they are
$$ J = \iint a(\vec r_1)^2\,b(\vec r_2)^2\,w(r_{12})\,\mathrm{d}V_1\,\mathrm{d}V_2 . $$
This is the repulsion of two clouds of charge, one with the shape of $a^2$ and one with the shape of $b^2$.

*The cross term.* It gives $\pm K$ with
$$ K = \iint a(\vec r_1)\,b(\vec r_1)\,w(r_{12})\,a(\vec r_2)\,b(\vec r_2)\,\mathrm{d}V_1\,\mathrm{d}V_2 . $$

*Its sign.* Read $a\,b$ as a cloud of charge. It has positive and negative regions. Then $K$ is the energy of this cloud in its own field, counted twice. The energy of an electric field is never negative. So $K > 0$.
:::

So the mean repulsion is
$$ \langle w\rangle = J \pm K , $$ {#eq:idp-exchange}
with the plus sign for the singlet and the minus sign for the triplet. The two levels lie $2K$ apart, and the triplet is the lower one. Werner Heisenberg found this in 1926 and solved the riddle of helium with it [@heisenberg1926]. The effect is called the **exchange interaction**. The name is a trap. Nothing is exchanged, and there is no new force. It is the ordinary repulsion of two charges, and the sign of the state decides how much of it the pair feels.

::: example ex:idp-helium-order (Reading $K$ from the levels)
The levels 1s2s lie at 19.820 and $\qty{20.616}{eV}$, and the levels 1s2p at 20.964 and $\qty{21.218}{eV}$. Which level is the triplet? How large is $K$? Compare with an electron that sees only one charge.

*Order.* The triplet is the lower one of each pair.

*1s2s.* $2K = 20.616 - 19.820 = \qty{0.796}{eV}$, so $K = \qty{0.398}{eV}$.

*1s2p.* $2K = \qty{0.254}{eV}$, so $K = \qty{0.127}{eV}$. The product $a\,b$ is smaller here, because 2p is small where 1s is large.

*One charge.* Let the outer electron see the nucleus and the inner electron together as one charge $+e$. Then it is bound with $13.606/2^2 = \qty{3.401}{eV}$. The limit is $\qty{24.587}{eV}$, so the level should lie at $24.587 - 3.401 = \qty{21.186}{eV}$.

*Read it.* For 1s2p this lies between the two levels. For 1s2s both levels lie deeper, by $\qty{1.0}{eV}$ on average. An s electron dives into the inner cloud and sees more of the nucleus. The next section makes this precise.
:::

There is one more thing to say, in all honesty. The calculation takes the same functions $a$ and $b$ for both states. In truth the functions adapt to the state. In the triplet the electrons seldom come close, so they cover the nucleus less from each other. Both of them then sit a little deeper. Precise calculations show that much of the lower energy comes from this stronger attraction [@boyd1984]. The order of the levels stays as we found it, and so does the reason behind it, the sign.

## A state that cannot get down

The lowest triplet state, 1s2s, is in a strange position. Below it there is only the ground state, and this is a singlet. To get down, an electron would have to turn its spin, and light hardly ever does this. So the atom waits. Its mean lifetime was measured with cold atoms in 2009 as about 7900 seconds, more than two hours [@hodgman2009]. An ordinary excited state is gone after some nanoseconds.

You have met these atoms already. In @sec:idp-bunching helium fell on a detector that sees single atoms. The atoms were in this state. Each of them carries $\qty{19.8}{eV}$ and sets it free when it hits the detector. An atom in the ground state would leave no trace.

The same rule works in larger atoms. If two electrons have a choice between several functions of the same shell, they take different ones and point their spins the same way. So their space part is antisymmetric, and the repulsion is smaller. In iron four electrons more point up than down for this reason. This is where the moment of an iron atom comes from.

::: check chk:idp-helium
1. Why is there no triplet state of helium with both electrons in 1s?
2. A pair of electrons has a symmetric space part. Is it possible that both spins are up?
3. The levels 1s4p of helium lie at 23.708 and $\qty{23.742}{eV}$. Which one is the triplet, and how large is $K$?
:::
