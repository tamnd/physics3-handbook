---
title: Relatives of hydrogen
---

There are many atoms with two particles and one attraction. The ion He⁺ is one, and heavy hydrogen another. In positronium the proton is replaced by a positron, and in muonic hydrogen the electron by a muon. Q1 calculated the levels of all of them with Bohr's model. Now you have wave functions. Do you need new ones for each atom?

## One picture for all

No, you need none. @eq:hyd-unitless contains no mass and no charge. Everything that belongs to the special atom sits in the two units. If the nucleus has the charge $Ze$, the attraction is $Z$ times as strong, and $e^2$ becomes $Ze^2$ in @eq:hyd-units. So
$$ a = \frac{m_\mathrm{e}}{\mu}\,\frac{a_0}{Z} , \qquad E_\mathrm{R} = Z^2\,\frac{\mu}{m_\mathrm{e}} \times \qty{13.606}{eV} . $$ {#eq:hyd-scales}
Bohr's model gave the same factors (@eq:bhr-ions). But now they hold for more than the radii. The whole cloud shrinks or grows, with all its nodes and its peak, @fig:hyd-same-cloud. In each of these atoms the electron, or the muon, is inside the length $a$ in 32 of 100 measurements. In each of them 2s has its empty sphere at $2a$.

::: figure fig:hyd-same-cloud {fig=q2-08-same-cloud width=1}
Four atoms in the ground state. Each panel is drawn with its own scale, and the bar shows the scale. The clouds cannot be told apart.
:::

| Atom | The two particles | $a$ (pm) | $E_\mathrm{R}$ (eV) |
| --- | --- | --- | --- |
| hydrogen | proton, electron | 52.947 | 13.598 |
| deuterium | deuteron, electron | 52.932 | 13.602 |
| ion He⁺ | helium nucleus, electron | 26.462 | 54.415 |
| positronium | positron, electron | 105.84 | 6.803 |
| muonic hydrogen | proton, muon | 0.2847 | 2528 |

: The two units for five atoms, from @eq:hyd-scales. {#tbl:hyd-scales}

Be careful with one word. In the picture the place $\rho = 0$ is where the partner is. In positronium neither of the two particles rests at the centre of the atom. Both move about the point in the middle between them, and each has a cloud of half the size (@ex:hyd-proton-moves).

::: example ex:hyd-muon (A muon in the proton)
A muon is 207 times heavier than an electron. How large is the chance to find it inside the proton, compared with an electron? Why do people make such atoms?

*Scale.* By @tbl:hyd-scales the unit $a$ shrinks from 52.95 to $\qty{0.2847}{pm}$, by the factor 186.

*Chance.* In @ex:hyd-ground-state the chance was $\frac43(r_\mathrm{p}/a)^3$ with the radius $r_\mathrm{p} = \qty{0.84}{fm}$ of the proton. For the muon it is
$$ \tfrac43 \times \left(\frac{0.84}{284.7}\right)^3 = 3.4 \times 10^{-8} . $$
For the electron it is $5.3 \times 10^{-15}$. The factor is $186^3 = 6.4 \times 10^6$.

*What it is good for.* Inside the proton the attraction is weaker than $1/r$ says, and this lifts the s levels a little. For the electron the shift is tiny. The muon feels it millions of times more often. In 2010 the size of the proton was measured in this way, and it came out smaller than expected [@pohl2010]. Chapter 11 tells the story.
:::

## Size times energy

Multiply the two units, and the mass drops out:
$$ E_\mathrm{R}\,a = \frac{Z\,e^2}{8\pi\varepsilon_0} = Z \times \qty{0.720}{eV.nm} . $$ {#eq:hyd-size-energy}
The binding energy of the level $n$ is $E_\mathrm{R}/n^2$, and the size of the cloud goes as $n^2a$. So the product is the same for all levels too. This is a rule that is worth keeping: whatever is bound by the attraction of two charges $e$, its size times its binding energy is about $\qty{0.7}{eV.nm}$. A large atom is a weak atom.

::: figure fig:hyd-relatives {fig=q2-08-relatives width=1}
Size $n^2a$ and binding energy of atoms with two particles. Both axes go up in factors of ten. All pairs of charges $+e$ and $-e$ in empty space lie on one line. He⁺ has the charge $2e$ and lies a factor of two higher. In a crystal of copper oxide the attraction is weaker, and the pairs lie below the line.
:::

::: example ex:hyd-giant (Room for a giant)
In some nebulae hydrogen atoms fall from the level $n = 110$ to $n = 109$. Radio telescopes have heard them since 1965, at $\qty{5009}{MHz}$ [@hoglund1965]. Q1 found their size with Bohr's circles. Why are such atoms not found in a bottle of hydrogen gas?

*Size.* $110^2\,a = 12\,100 \times \qty{52.95}{pm} = \qty{0.64}{\micro m}$. A ball of this radius has the volume $\qty{1.1e-18}{m^3}$.

*Neighbours in a room.* A cubic metre of gas at room temperature and normal pressure holds $2.5 \times 10^{25}$ molecules. So 27 million of them would be inside the cloud of this one atom.

*Binding energy.* $\qty{13.6}{eV}/12\,100 = \qty{1.1}{meV}$. The thermal energy $k_\mathrm{B}T$ in a room is $\qty{25}{meV}$. One hit is enough to free the electron.

*Neighbours in a nebula.* With $10^4$ atoms in a cubic centimetre the next one is about half a millimetre away. This is 700 times the size of the giant. So it has room, and it has time to send out its light.
:::

The same law works in places where nobody would look for an atom. If light hits a crystal of copper oxide, an electron can leave its place. The empty place that stays behind acts like a positive charge. The two attract each other and form a pair with a series of levels $1/n^2$. Such a pair is called an exciton. The charges of the crystal weaken the attraction. So the pair is larger than a hydrogen atom, and it is bound with only about a tenth of an electronvolt. In 2014 its levels were seen up to $n = 25$ [@kazimierczuk2014]. Such a pair is more than two micrometres wide. It is a piece of quantum mechanics of the size of a small living cell.

## What the scale cannot tell

The picture is one for all as long as the attraction is $1/r$ and all speeds are small. The mean speed in the ground state is $Z\alpha c$. For He⁺ this is 1.5 percent of the speed of light, and for uranium with a single electron it would be 67 percent. There Newton's kinetic energy is wrong, and the levels do not follow @eq:hyd-scales any more. The first sign of this can already be seen in hydrogen, if you look closely enough. Section 10 does it.

::: check chk:hyd-relatives
1. An ion Li²⁺ has one electron and $Z = 3$. How large are $a$ and the energy that frees the electron? Take $\mu = m_\mathrm{e}$.
2. In which of the five atoms of @tbl:hyd-scales is the density at the nucleus largest, and why?
3. A pair of charges $\pm e$ in empty space is bound with $\qty{0.01}{eV}$. About how large is it?
:::
