---
title: Many electrons
---

The state of the 26 electrons of iron is one function of 26 places, and each place has three coordinates. Suppose that you want to write it down as a table, with only ten values for each coordinate. You need $10^{78}$ numbers. All the atoms of the Earth are far too few to store them. So nobody has the full function of iron. How can we still say so much about its electrons?

## The field of the others

The way out is an old trick of astronomers. The Earth feels the Sun and all other planets. To first order you may smear out each planet over its path. For electrons the smearing is even better, because they are clouds already. Take one electron. It feels the nucleus and the average cloud of all the others. This is called the mean field. In it the electron has a wave function of its own, with levels of its own, as in hydrogen.

There is a circle in this plan. To find the field, you need the clouds. To find the clouds, you need the field. The circle is solved by going round. Guess a field, find the states in it, and fill them from the bottom with two electrons for each function. Then find the new field of these clouds and begin again. After some ten rounds nothing changes any more. Douglas Hartree did this in 1928, with pencil and a hand calculator [@hartree1928].

A cloud that is round is easy to handle. An electron at the distance $r$ feels only the charge that lies closer to the nucleus than itself. This follows from the law of Gauss (@law:gau-gauss). So the electron sees the nucleus with a part of its charge covered. This is called screening. Write its potential energy as $-Z(r)\,e^2/4\pi\varepsilon_0r$. Then $Z(r)$ is the charge that it feels, and @fig:idp-screened (a) shows it for an electron of sodium. Close to the nucleus it is nearly the full 11. At $r = a_0$ only 2.2 are left. Beyond $2a_0$ it is almost exactly 1: ten electrons cover ten of the eleven protons.

::: figure fig:idp-screened {fig=q2-10-screened width=1}
Sodium in its own mean field, calculated with a correction for the electron's action on itself [@latter1955]. (a) The charge that an electron feels at the distance $r$, in units of $e$. (b) The probability density of the distance, for the last electron in 3s and in 3p. The shaded strip is the same in both pictures.
:::

## Why s lies below p

In hydrogen the levels 2s and 2p have the same energy. This was an accident of the pure $1/r$ (@sec:hyd-counting). In a screened field the accident is over.

Compare the two states of the last electron of lithium. The core has two electrons in 1s. An electron in 2s has a small inner bump. By calculation, you find it closer than $a_0$ in a little more than 1 of 100 measurements. Close to the nucleus it feels almost the full charge 3. An electron in 2p is kept out by its angular momentum. You find it closer than $a_0$ only about half as often. Within half of $a_0$ the ratio is more than twenty to one. So 2s gets more of the attraction. The measured levels are $\qty{-5.39}{eV}$ for 2s and $\qty{-3.54}{eV}$ for 2p. In hydrogen both lie at $\qty{-3.40}{eV}$.

The rule holds in every atom with more than one electron: for the same $n$ the level is lower if $l$ is smaller. The order is s, p, d, f.

How much of the nucleus does the last electron get to see on the whole? One number tells it. Pretend that the electron is in the state $n$ of an atom with one electron and the charge $Z_\mathrm{eff}$. Choose $Z_\mathrm{eff}$ so that the energy is right:
$$ E = -\frac{Z_\mathrm{eff}^2\,E_\mathrm{R}}{n^2} . $$ {#eq:idp-zeff}
This is the **effective nuclear charge**. If the core covered the nucleus perfectly, it would be 1 for the last electron of a neutral atom.

::: example ex:idp-lithium (The last electron of lithium)
The ionization energy of lithium is $\qty{5.392}{eV}$. Find $Z_\mathrm{eff}$ for the electron in 2s. The level 2p is bound with $\qty{3.544}{eV}$. Find its $Z_\mathrm{eff}$ too.

*2s.* Solve @eq:idp-zeff for the charge: $Z_\mathrm{eff} = n\sqrt{|E|/E_\mathrm{R}} = 2\sqrt{5.392/13.606} = 1.26$.

*2p.* $2\sqrt{3.544/13.606} = 1.02$.

*Read it.* The nucleus has the charge 3, and the electron in 2p sees almost exactly 1. For it the core is like a point. The electron in 2s sees a quarter of a charge more, because of its visits inside.
:::

The number is a summary. It does not say that the electron feels the charge 1.26 all the time. It is a kind of average over all places where the electron can be, and there it feels anything from nearly 3 down to 1. The quantum defect of @eq:hyd-defect says the same in another language. There $n$ is made smaller, here $Z$ is made larger.

## The order of filling

Now build the atoms one after the other. Each new atom has one more proton and one more electron, and the electron takes the lowest state that is free. The list of filled states is the **electron configuration**. A small number at the top gives the electrons of each kind. Lithium is $1\mathrm{s}^2\,2\mathrm{s}$ and neon is $1\mathrm{s}^2\,2\mathrm{s}^2\,2\mathrm{p}^6$. A level $l$ has $2l + 1$ functions with room for two electrons each. So s takes 2, p takes 6, d takes 10 and f takes 14.

In what order are they filled? You would expect the second shell after the first one and the fourth shell after the third one. This holds up to argon, where 3p is full. Then comes a surprise. The next electron, in potassium, does not go to 3d. It goes to 4s.

@fig:idp-order shows why. In the field of the potassium core the state 3d is kept out by the hill of its angular momentum. It sees one charge and lies at $\qty{-1.7}{eV}$, nearly as in hydrogen. The state 4s is farther out on average, but it dives in and lies at $\qty{-4.3}{eV}$. So 4s wins. The numbers are measured: they are levels of the potassium atom.

::: figure fig:idp-order {fig=q2-10-order width=1}
The levels of the outer electrons against the atomic number, calculated in the mean field. The scale is logarithmic. Up to potassium 3d lies high and does not move, because it sees only one charge. Then it falls, and at calcium it lies under 4s.
:::

But look what happens next. With each proton the hill in front of 3d gets less important, and suddenly the state slips inside. There it feels a large charge and falls steeply. In the calculation it passes 4s already at calcium. In nature calcium still takes 4s, and scandium is the first element with an electron in 3d. After that ten elements in a row fill 3d. So "4s lies below 3d" is true for potassium and for calcium, and not for iron.

A simple rule describes nearly the whole order: the level with the smaller sum $n + l$ comes first, and for equal sums the one with the smaller $n$, @fig:idp-filling. It gives
$$ 1\mathrm{s},\ 2\mathrm{s},\ 2\mathrm{p},\ 3\mathrm{s},\ 3\mathrm{p},\ 4\mathrm{s},\ 3\mathrm{d},\ 4\mathrm{p},\ 5\mathrm{s},\ 4\mathrm{d},\ 5\mathrm{p},\ 6\mathrm{s},\ 4\mathrm{f},\ 5\mathrm{d},\ 6\mathrm{p},\ 7\mathrm{s},\ 5\mathrm{f},\ 6\mathrm{d} . $$ {#eq:idp-filling}

::: figure fig:idp-filling {fig=q2-10-filling width=0.8 interactive=idp-fill}
The rule for the order of filling. Each cell is a level with its number of places for electrons. Follow the arrows from the top, one after the other. In the moving figure you add the electrons one at a time, and you can give them another spin.
:::

The rule is not a law. Among the first 108 elements 20 have another ground state. Chromium has $3\mathrm{d}^5\,4\mathrm{s}$ in place of $3\mathrm{d}^4\,4\mathrm{s}^2$, and copper has $3\mathrm{d}^{10}\,4\mathrm{s}$ in place of $3\mathrm{d}^9\,4\mathrm{s}^2$. Two levels that lie so close can change places for a small gain in the repulsion. Then only a measurement or a precise calculation can tell the order.

::: example ex:idp-iron (Iron and its ion)
Iron has 26 electrons. (a) Write down its configuration. (b) How many electrons in 3d have no partner with the opposite spin? (c) Which electrons are lost first, when iron becomes the ion Fe²⁺?

*(a)* Go along @eq:idp-filling: $1\mathrm{s}^2\,2\mathrm{s}^2\,2\mathrm{p}^6\,3\mathrm{s}^2\,3\mathrm{p}^6$ takes 18 electrons, and this is argon. $4\mathrm{s}^2$ makes 20. The last 6 go to 3d. In short: $[\mathrm{Ar}]\,3\mathrm{d}^6\,4\mathrm{s}^2$.

*(b)* There are five functions in 3d. The electrons take different functions as long as they can, with spins the same way, because this lowers the repulsion (@sec:idp-helium). Five fit in this way. The sixth one must join one of them with the opposite spin. So four electrons stay without a partner.

*(c)* The two in 4s, although they came first. In iron 3d lies deep in the atom, and 4s is the outer shell. The ion is $[\mathrm{Ar}]\,3\mathrm{d}^6$.

*Read it.* The order of filling goes from element to element, and each step also adds a proton. Taking electrons away from one atom is another path. Nothing says that it must be the same list read backwards.
:::

How good is a mean field? For the last electron of sodium the calculation behind @fig:idp-screened gives $\qty{5.14}{eV}$, and the measured value is $\qty{5.14}{eV}$ too. For 3p and 3d it gives 3.05 and 1.52, against measured 3.04 and 1.52. For argon it gives 14.5 in place of $\qty{15.8}{eV}$. So it is a good picture, and not a perfect one. It leaves out that electrons avoid each other from moment to moment. For exact work this is added step by step, and volume C1 shows how.

::: check chk:idp-screening
1. One electron of an argon atom ($Z = 18$) happens to be far outside. Which charge does it feel? And which one close to the nucleus?
2. The last electron of potassium is in 4s and bound with $\qty{4.34}{eV}$. Find $Z_\mathrm{eff}$.
3. Write down the configuration of phosphorus, $Z = 15$. How many of its electrons have no partner?
:::
