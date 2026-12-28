---
title: The modes of a molecule
---

Tyndall found that carbon dioxide stops infrared heat and that oxygen and nitrogen let it pass. The methods of this chapter explain both halves of that result. A molecule is a few masses near a balance, and its Lagrangian is that of @sec:sml-linearize. Its modes say at which frequencies it can shake, and the motion of its charges in each mode says whether light can shake it. F3 found the two stretches of CO$_2$ from a model on a line. This section counts the modes of any molecule, adds the bend, and asks which modes take up light.

## Counting the vibrations

A molecule of $N$ atoms has $3N$ coordinates, three for each atom, so $\mathsf{M}$ and $\mathsf{K}$ have $3N$ rows. But a free molecule has shapes that cost no energy. If all the atoms move by the same step, no bond changes length and no angle changes, so $U$ stays the same. The same holds if the molecule turns as a whole by a small angle. Each such shape has $\mathsf{K}\mathbf{a} = \mathbf{0}$, and so $\omega = 0$: it is a [[zero-mode]], as F3 found for the model on a line. There are three moves, one along each axis, and three turns, one about each axis.

The other modes vibrate. The **vibrational mode count** of a molecule of $N$ atoms is

$$ 3N - 6 \text{ if the molecule is not straight,} \qquad 3N - 5 \text{ if it is straight.} $$ {#eq:sml-count}

A straight molecule has one turn fewer. A turn about its own axis moves no atom, if the atoms are points on the axis, so it is no motion at all. Water has $N = 3$ and is bent, so it has three vibrations. Carbon dioxide has $N = 3$ and is straight, so it has four. A molecule of nitrogen has $N = 2$ and one vibration, the stretch of its bond. An atom of argon has three moves and no vibration. @fig:sml-count sorts the nine motions of CO$_2$.

::: figure fig:sml-count {fig=m3-06-count width=1}
The nine ways a molecule of CO$_2$ can move, three for each atom. Top row: three moves of the whole molecule. Middle row: two turns, about the two axes across the molecule, and the turn about its own axis, which moves no atom. Bottom row: the four vibrations, the symmetric and antisymmetric stretches and two bends at right angles to each other.
:::

The two bends have the same frequency, because the molecule looks the same from every side of its axis. One bends in the plane of the page and one out of it. Two modes with equal frequencies are called degenerate. Any sum of the two is again a mode. So a bend in any plane through the axis is a mode, and so is a bend whose plane turns round the axis.

## The bend

F3 found the stretches from springs along the line. The bend needs a different spring, one that resists a change of the angle at the carbon. Let the three atoms lie on the $x$ axis, a distance $l$ apart. Let them move across it by $y_1$, $y_2$ and $y_3$, all in one plane (@fig:sml-bend). The angle by which the molecule bends at the carbon is

$$ \delta = \frac{y_1 - y_2}{l} + \frac{y_3 - y_2}{l} = \frac{y_1 - 2y_2 + y_3}{l} $$

for small shifts, and the simplest potential energy is $U = \tfrac12\kappa\delta^2$. The constant $\kappa$ is the stiffness of the angle, in joules per square radian.

::: figure fig:sml-bend {fig=m3-06-bend width=0.85}
The bend of CO$_2$. (a) The atoms move across the line by $y_1$, $y_2$ and $y_3$, and the line bends by the angle $\delta$ at the carbon. (b) The shape of the bend: both oxygen atoms move one way and the carbon moves the other way, by $2m_\mathrm{O}/m_\mathrm{C}$ times as far. The centre of mass stays still and the molecule does not turn.
:::

::: derivation der:sml-bend (The frequency of the bend)
The mass matrix has $m_\mathrm{O}$, $m_\mathrm{C}$ and $m_\mathrm{O}$ on its diagonal. With $\mathbf{v} = (1, -2, 1)$ the angle is $\delta = \mathbf{v}^\mathsf{T}\mathbf{y}/l$, so
$$ U = \frac{\kappa}{2l^2}\,(\mathbf{v}^\mathsf{T}\mathbf{y})^2 , \qquad \mathsf{K} = \frac{\kappa}{l^2}\,\mathbf{v}\mathbf{v}^\mathsf{T} . $$
Every shape with $\mathbf{v}^\mathsf{T}\mathbf{y} = 0$ has $\mathsf{K}\mathbf{y} = \mathbf{0}$. The move $(1, 1, 1)$ and the turn $(1, 0, -1)$ are two such shapes, the two zero modes in this plane. The bend is orthogonal to both with the weight $\mathsf{M}$. The turn gives $m_\mathrm{O}(a_1 - a_3) = 0$, so $\mathbf{a} = (1, c, 1)$. The move gives $2m_\mathrm{O} + m_\mathrm{C}c = 0$, so $c = -2m_\mathrm{O}/m_\mathrm{C}$. Then $\mathbf{v}^\mathsf{T}\mathbf{a} = 2(1 + 2m_\mathrm{O}/m_\mathrm{C})$, and @eq:sml-quotient gives
$$ \omega_\mathrm{b}^2 = \frac{(\kappa/l^2)\cdot 4(1 + 2m_\mathrm{O}/m_\mathrm{C})^2}{2m_\mathrm{O}(1 + 2m_\mathrm{O}/m_\mathrm{C})} = \frac{2\kappa}{m_\mathrm{O}l^2}\left(1 + \frac{2m_\mathrm{O}}{m_\mathrm{C}}\right) . $$ {#eq:sml-bend}
:::

The bend has the shape $(1, -2m_\mathrm{O}/m_\mathrm{C}, 1)$, the same as the antisymmetric stretch, but across the line instead of along it. The two frequencies also share their factor of the masses. F3 found $\omega_\mathrm{a}^2 = (k/m_\mathrm{O})(1 + 2m_\mathrm{O}/m_\mathrm{C})$, so

$$ \frac{\omega_\mathrm{b}^2}{\omega_\mathrm{a}^2} = \frac{2\kappa}{kl^2} , $$ {#eq:sml-bend-ratio}

with no masses at all. The measured wave numbers 667 and \qty{2349}{cm^-1} [@herzberg1945; @cccbdb2022] give $\omega_\mathrm{b}^2/\omega_\mathrm{a}^2 = (667/2349)^2 = 0.0806$, so $\kappa/l^2 = 0.040k$. A sideways push on an oxygen atom meets a spring about 25 times softer than the bond. That is why the bend has the lowest frequency of the three.

Now the predict question has its answer. Put carbon-13 in the middle, and $m_\mathrm{C}$ grows from 12.000 to \qty{13.003}{u}. The symmetric stretch does not move the carbon, so its frequency stays the same. The antisymmetric stretch and the bend both carry the factor $1 + 2m_\mathrm{O}/m_\mathrm{C}$, which falls from 3.666 to 3.460. Both frequencies fall by the factor $\sqrt{3.460/3.666} = 0.9715$. So two of the three bands move, and they move by the same fraction. F3 compared the antisymmetric stretch with the measurement in @exr:eig-co2-isotope, and @exr:sml-isotope-bend does the bend.

## Which modes take up light

The electric field of infrared light pushes the positive and negative charges of a molecule in opposite directions. It can drive a mode only if the motion of that mode moves charge from one side to the other. In the language of E1, the mode must change the electric dipole of the molecule. If a mode leaves the dipole as it was, the field gets no grip on it, and light at its frequency passes by.

Symmetry decides this for CO$_2$ without any numbers. In the symmetric stretch the two oxygen atoms move apart and together. The molecule stays the same in a mirror that swaps its two ends. That mirror turns a dipole along the line into its opposite. So a dipole along the line that stays the same in the mirror must be zero, at every instant of the stretch. In the antisymmetric stretch the carbon moves to one side of the middle and the oxygen atoms to the other. The symmetry of that mirror is lost. In the bend the carbon moves off the line, and the oxygen atoms the other way.

::: figure fig:sml-dipole {fig=m3-06-dipole interactive=sml-co2 width=1}
The charge of CO$_2$ in its three vibrations, with a charge $-\epsilon$ on each oxygen atom and $+2\epsilon$ on the carbon. (a) The symmetric stretch: the charges move in pairs that cancel, and the dipole stays zero. (b) The antisymmetric stretch: the dipole swings along the line. (c) The bend: the dipole swings across the line.
:::

A simple charge model shows the sizes. Give each oxygen atom a charge $-\epsilon$ and the carbon $+2\epsilon$, so that the molecule is neutral, and shift the atoms by small steps $\mathbf{s}_i$. The dipole changes by $\sum_i \epsilon_i\mathbf{s}_i$, where $\epsilon_i$ is the charge of atom $i$. For the symmetric stretch, with steps $(a, 0, -a)$ along the line, this is $-\epsilon a + 0 + \epsilon a = 0$. For the antisymmetric stretch, with steps $(a, ca, a)$, it is $-2\epsilon a(1 - c) = -2\epsilon a(1 + 2m_\mathrm{O}/m_\mathrm{C})$, along the line. The bend has the same steps across the line, so its change is the same, across the line (@fig:sml-dipole). The zero modes change nothing: a move adds $\sum_i \epsilon_i = 0$ times the step, and a turn turns a dipole that was zero.

In the moving version of @fig:sml-dipole, you pick the mode and the carbon in the middle. With carbon-13 the antisymmetric stretch and the bend move down together by 2.85 percent, and the symmetric stretch stays at \qty{1333}{cm^-1}.

Nitrogen and oxygen have two equal atoms, which share their electrons evenly, so neither atom carries a charge. The stretch of the bond moves no charge from one end to the other. Argon has no vibration at all. So the gases that make up most of the air have no mode that infrared light can drive, as Tyndall found. Carbon dioxide has three modes that it can drive, the antisymmetric stretch and the two bends.

## Where the bend sits

Which of the modes matters for the heat of the ground? Ground at \qty{288}{K} gives off heat as a black body, more or less, and per unit of wave number its emission peaks near \qty{565}{cm^-1}. The antisymmetric stretch at \qty{2349}{cm^-1} sits far out in the tail, where the ground gives off almost nothing. The bend at \qty{667}{cm^-1} sits a little above the peak. The band from 600 to \qty{750}{cm^-1} carries \qty{15.6}{\%} of the emission of a black body at \qty{288}{K}. Pierrehumbert writes that this feature of the spectrum of the Earth "arises from vibrational bending modes of the linear triatomic molecule" [@pierrehumbert2011, p. 34]. Seen from space, the light of the Earth has "the ditch carved out of the Planck spectrum near 667 cm−1" [@pierrehumbert2011, p. 37].

The lowest mode does the work because it is the softest one. Its frequency is low because $\kappa/l^2$ is small beside $k$. That is a fact about the angle at the carbon, found here from two measured wave numbers. What the band does to the temperature of a planet is a question of how light travels through the air, which belongs to B2.

::: check chk:sml-molecule
1. Hydrogen cyanide, HCN, is a straight molecule. How many vibrations does it have?
2. In @der:sml-bend, the shape of the bend did not depend on $\kappa$. Why not?
3. Carbon monoxide, CO, has one vibration. Can it take up infrared light?
4. Ozone, O$_3$, is bent, with the middle atom at the corner. Does the mirror argument forbid its symmetric stretch to take up light?
:::
