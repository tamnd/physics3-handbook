---
title: Why so many things are springs
---

Two atoms in a molecule have no spring between them. There are nuclei, and there are electrons that hold them together. Yet the two atoms swing as if a spring were there. The same is true for an atom in a crystal, a bridge in the wind and a marble in a bowl. This section shows why one model fits them all, and where it stops.

## A minimum seen close up

Let two atoms have the distance $r$ and the potential energy $U(r)$. Far apart they do not feel each other. Closer together they attract, and too close they push each other away. In between, $U$ has a minimum, at the bond length $r_\mathrm{e}$.

Stay near the minimum, and write $x = r - r_\mathrm{e}$ for the small distance from it. The Taylor series of $U$ is
$$ U(r_\mathrm{e} + x) = U(r_\mathrm{e}) + U'(r_\mathrm{e})\,x + \tfrac12U''(r_\mathrm{e})\,x^2 + \tfrac16U'''(r_\mathrm{e})\,x^3 + \dots $$
The first term is a constant, and we are free to count energies from there. The second term is zero, because the slope at a minimum is zero. So the first term that matters is the third one:
$$ U \approx \tfrac12kx^2 , \qquad k = U''(r_\mathrm{e}) . $$ {#eq:qho-stiffness}
This is the potential energy of a spring with the stiffness $k$. M1 found it for a ball in a valley (@eq:small-oscillation), and nothing in the argument asks what the valley is made of.

How small is small? @fig:qho-well shows the potential energy of carbon monoxide and its parabola. Seen as a whole, the two have little in common. The real well is steep on the left. On the right it flattens out, because two atoms far apart are free. But look at the bottom. At $x = \qty{4.3}{pm}$ the term with $x^3$ is 10 % of the term with $x^2$. There the energy is $\qty{0.11}{eV}$, about 1 % of the depth of the well.

::: figure fig:qho-well {fig=q2-04-well width=1}
The potential energy of a carbon atom and an oxygen atom (solid) and the parabola that fits its minimum (dashed). The solid curve is a model with the measured stiffness and depth [@huber1979]. (a) The whole well. (b) The bottom, up to $\qty{0.8}{eV}$. Here $x$ is counted from the bond length $r_\mathrm{e} = \qty{112.8}{pm}$.
:::

So "everything is a spring" is a statement about small swings. It fails in two ways. High up in the well the other terms count, and the molecule can even break. And some valleys have no parabola at their bottom. For $U \propto x^4$ the second derivative at the minimum is zero, and a valley with a sharp corner, $U \propto |x|$, has none at all.

## Two atoms, one spring

In a molecule both ends of the spring move. Stretch the bond by $x$. The spring pulls the carbon atom one way and the oxygen atom the other way, with equal forces. M1 showed that the distance between them then obeys the equation of one single body (@eq:two-body). Its mass is the reduced mass
$$ \mu = \frac{m_1m_2}{m_1 + m_2} . $$
It is smaller than each of the two masses. For two equal atoms it is half of one.

::: figure fig:qho-two-atoms {fig=q2-04-two-atoms width=1}
(a) The bond of carbon monoxide, longer by $x$ than at rest (dashed circles). The carbon atom is lighter and moves $\frac47$ of $x$, the oxygen atom moves $\frac37$. The cross marks the mass centre, which rests. (b) One body with the reduced mass $\mu$ on the same spring, with the other end at a wall. Its $x$ is the same at each moment.
:::

The energy splits in the same way (@eq:k-cm-mu). One part belongs to the flight of the whole molecule. The other part is the energy of one body with the mass $\mu$ on the spring, @fig:qho-two-atoms. Chapter 8 shows that the wave function of two particles splits like this too, and here we use it. The molecule can also turn. Chapter 7 deals with that, and until then our molecule only swings.

How can light make it swing? In carbon monoxide the electrons are not shared evenly. One end is a little negative, the other a little positive. The electric field of the light pulls the two ends in opposite directions, and it pulls to and fro at its own frequency. In nitrogen and oxygen the two atoms are alike, and no end is charged. So the light finds nothing to pull at. This is why air, which is nearly all nitrogen and oxygen, lets infrared light pass.

## The spring of carbon monoxide

What do we get if we take the word spring seriously and ask for its stiffness?

::: example ex:qho-co (A spring between two atoms)
From many bands of carbon monoxide one finds the frequency of its small swings. As a wave number it is $1/\lambda = \qty{2169.8}{cm^{-1}}$ [@huber1979]. The atoms have the masses 12.000 and $\qty{15.995}{u}$. How stiff is the bond?

The reduced mass is $\mu = 12.000 \times 15.995/27.995 = \qty{6.856}{u} = \qty{1.1385e-26}{kg}$. The angular frequency is
$$ \omega = \frac{2\pi c}{\lambda} = 2\pi \times \qty{2.998e8}{m/s} \times \qty{2.1698e5}{m^{-1}} = \qty{4.087e14}{s^{-1}} . $$
With $\omega = \sqrt{k/\mu}$ the stiffness is
$$ k = \mu\omega^2 = \qty{1902}{N/m} . $$
One swing takes $2\pi/\omega = \qty{15.4}{fs}$.
:::

A steel spring with this stiffness can lie in your hand. A bag of $\qty{2}{kg}$ makes it longer by one centimetre. The spring in the molecule is no stiffer. What makes it swing so fast is the tiny mass at its end.

You may have noticed that the band in @fig:qho-opening sits at 2143 and not at $\qty{2170}{cm^{-1}}$. The first number is a measured step of energy. The second one belongs to the parabola at the bottom. They differ by 1.2 %, and the difference is the fault of the parabola: the real well opens a little wider. For now we keep the parabola. Its levels have an exact and short formula, and later in the chapter we correct it.

## Heavier atoms, the same spring

About one carbon atom in 90 is a carbon 13. It has one neutron more. The bond is made by the electrons, and they do not notice the neutron. So the well $U(r)$ is the same, with the same $k$. Only the mass changes.

With $\qty{13.003}{u}$ in place of 12 the reduced mass is $\qty{7.172}{u}$. The frequency goes with $1/\sqrt\mu$:
$$ \frac{\omega_{13}}{\omega_{12}} = \sqrt{\frac{6.856}{7.172}} = 0.978 . $$
The heavier molecule swings more slowly by 2.2 %. If the size of the steps follows the frequency, its band must lie 2.2 % lower, near $\qty{2095}{cm^{-1}}$. It does lie there. So the infrared light of a gas tells you which isotopes are in it, without touching a single atom. That the steps do follow the frequency is the business of the next two sections.

::: check chk:qho-everywhere
1. A potential energy has the form $U = \qty{3}{eV} \times (1 - \cos qx)$, with $q = \qty{20}{nm^{-1}}$. Find the stiffness at the minimum $x = 0$, in $\unit{eV/nm^2}$.
2. Two molecules have the same stiffness. In the first one both atoms have the mass $m$. In the second one an atom of the mass $m$ sits on an atom that is far heavier. Which one swings faster, and by which factor?
3. A friend says: "A chemical bond is a spring. Stretch it as far as you like, it will always pull back harder." What do you answer with @fig:qho-well?
:::
