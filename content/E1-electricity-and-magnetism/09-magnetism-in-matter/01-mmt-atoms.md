---
title: Atoms as magnets
---

When a magnet breaks in two, each half is a whole magnet, with a north end and a south end. When a half breaks, the same happens again. So the source of the magnetism must be spread through the whole piece, in parts too small to see. In 1820 a current was first seen to turn a compass needle. In the years that followed, Ampère proposed what these parts are: small closed currents, one in each molecule. Nobody then knew what could carry such currents without loss. A century later the electron gave the answer. This section builds the model of an atom as a current loop, computes its moment, and then shows where the model fails.

## The orbit as a current loop

::: derivation der:mmt-orbit-moment (The moment of an orbiting electron)
An electron, with the charge $-e$ and the mass $m_\mathrm{e}$, goes round a circle of radius $r$ at the speed $v$. It passes each point of the circle $v/(2\pi r)$ times each second, and each time it carries the charge $e$ past it. So the orbit is a current loop with the current
$$ I = \frac{e v}{2\pi r} , $$ {#eq:mmt-orbit-current}
which flows the other way round the circle, because the charge of the electron is negative. The moment of a flat loop is the current times the area (Chapter 7), so
$$ m = I\pi r^2 = \frac{e v r}{2} . $$
The angular momentum of the electron about the centre is $L = m_\mathrm{e} v r$. Both $m$ and $L$ are proportional to $vr$, so their ratio does not depend on the size or the speed of the orbit:
$$ \mathbf{m} = -\frac{e}{2m_\mathrm{e}}\,\mathbf{L} . $$ {#eq:mmt-gyro}
The minus sign says that the moment points against the angular momentum.
:::

@fig:mmt-orbit shows the directions. Curl the fingers of your right hand along the motion of the electron, and the thumb gives $\mathbf{L}$. Curl them along the current, which flows the other way, and the thumb gives $\mathbf{m}$. The ratio $e/(2m_\mathrm{e}) = \qty{8.79e10}{C/kg}$ is the same for every orbit. So in this model an atom is a magnet because, and only if, its electrons have a net angular momentum.

::: figure fig:mmt-orbit {fig=e1-09-orbit}
An electron on a circular orbit of radius $r$ round a nucleus. Its velocity $\mathbf{v}$ goes counterclockwise seen from above, so its angular momentum $\mathbf{L}$ points up. The current $I$ goes the other way, and the moment $\mathbf{m}$ points down.
:::

::: example ex:mmt-bohr (The moment of the electron in the Bohr model)
In the [Bohr model]{.idx} of hydrogen, the electron goes round a circle of radius $a_0 = \const[3]{a_0}$ at the speed $v = \alpha c = \qty{2.19e6}{m/s}$. Find the current, the moment and the angular momentum.

*Estimate.* The electron goes round about $10^6/10^{-10} = 10^{16}$ times per second, so the current is about $10^{-19} \times 10^{16} = 10^{-3}$ in amperes. The area is about $10^{-20}$ in square metres, and the moment about $10^{-23}$ in $\mathrm{A\,m^2}$.

*Solution.* From @eq:mmt-orbit-current,
$$ I = \frac{e v}{2\pi a_0} = \qty{1.05e-3}{A} . $$
The area of the orbit is $\pi a_0^2 = \qty{8.80e-21}{m^2}$, so
<!-- phb:allow U008 the moment of the orbit, found from I and a_0; the check compares it with mu_B -->
$$ m = I\pi a_0^2 = \qty{9.27e-24}{A.m^2} . $$
The angular momentum is
<!-- phb:allow U008 the angular momentum of the orbit, found from m_e, v and a_0; the text then says that it is hbar -->
$$ L = m_\mathrm{e} v a_0 = \qty{1.055e-34}{J.s} , $$
which is $\hbar$, the unit of angular momentum of quantum physics.

*Check.* With $L = \hbar$, @eq:mmt-gyro gives $m = e\hbar/(2m_\mathrm{e})$. This is a constant of nature, the [Bohr magneton]{.idx}:
$$ \mu_\mathrm{B} = \frac{e\hbar}{2m_\mathrm{e}} = \const[4]{mu_B} , $$ {#eq:mmt-bohr-magneton}
the same as the value of $m$ above, since $\mathrm{J/T} = \mathrm{A\,m^2}$.
:::

A current of a milliampere in a loop one tenth of a nanometre across: that is one atom. The Bohr magneton is the natural unit of the moments of atoms, and measured atomic moments are indeed a few $\mu_\mathrm{B}$ or less.

## Spin

The orbit model is not the whole story. The electron itself has an angular momentum, its spin, of size $\hbar/2$ along any axis on which it is measured, and a moment of almost exactly one Bohr magneton (more exactly $1.00116\,\mu_\mathrm{B}$). For the spin, the ratio of moment to angular momentum is twice the ratio of @eq:mmt-gyro. [Spin]{.idx key="spin"} is not a small ball that turns. A ball with the mass of the electron and the radius $\qty{2.8e-15}{m}$, which is much larger than the upper limit that experiments set on the size of the electron, would need a speed at its surface of about $\qty{5e10}{m/s}$, 170 times the speed of light, to have the angular momentum $\hbar/2$. Q1 Modern Physics treats spin. Here we take it as a fact that the experiment below shows.

::: experiment xp:mmt-stern-gerlach (The experiment of Stern and Gerlach)
In 1922 Gerlach and Stern sent a narrow beam of silver atoms from an oven through a magnetic field that was strongly non-uniform: one pole was a sharp edge and the other a flat face with a groove [@gerlach1922]. In such a field an atom with the moment component $m_z$ along the field feels the force $F_z = m_z\,\mathrm{d}B_z/\mathrm{d}z$, because its energy $U = -\mathbf{m}\cdot\mathbf{B}$ (Chapter 7) changes with $z$. If the moments of the atoms pointed in all directions, the values of $m_z$ would fill a range, and the beam would spread into one wide band on the plate. But the beam split into two separate traces. The moment of a [silver atom]{.idx key="Stern-Gerlach experiment"} along the field has only two values, $+\mu_\mathrm{B}$ and $-\mu_\mathrm{B}$, within the uncertainty of the experiment.
:::

::: figure fig:mmt-stern-gerlach {fig=e1-09-stern-gerlach width=1}
(a) The experiment of Stern and Gerlach: silver atoms from an oven pass a slit and then a field between a sharp north pole and a grooved south pole, where the field grows toward the edge. The beam splits in two. (b) The trace on the plate: a classical moment with any direction would give one filled patch; the experiment gave two separate lines that meet only at the ends, where the field gradient is small. The drawing is not to scale.
:::

A silver atom has 47 electrons. Its moment is that of one electron spin, because the other 46 electrons cancel in pairs. This is the rule for all atoms. In a [filled shell]{.idx}, each electron has a partner with the opposite spin and the opposite orbital motion, and the pair has no moment. Only the electrons in shells that are not full can give an atom a moment. @fig:mmt-shells shows three cases. Helium has no moment. Sodium has one [unpaired electron]{.idx}, and its moment is about $\mu_\mathrm{B}$. A free iron atom has six electrons in its $3d$ shell, which has room for ten. Five go in with one spin and one with the other, so four are unpaired, and the atom has a moment of about $4\,\mu_\mathrm{B}$.

::: figure fig:mmt-shells {fig=e1-09-shells}
The outer electrons of three free atoms, one box for each orbital and one arrow for each electron with its spin. Helium: one pair, no moment. Sodium: one unpaired electron, a moment of about one Bohr magneton. Iron: six electrons in five $3d$ orbitals, so four are unpaired.
:::

This also explains why most matter is not magnetic at all in the everyday sense. In most molecules all the electrons are paired, as in water, $\mathrm{CO_2}$ and the long molecules of plastics and wood. They have no moment of their own. @sec:mmt-dia-para shows that a field still gives them a small moment, which points against the field.

## The field of a magnetic dipole

A small current loop, and so an atom or a small magnet, is a [magnetic dipole]{.idx sub="atom as"}. @sec:bsv-biot-savart found its far field, and only the results are needed here. On the axis, at the distance $z$, @eq:bsv-dipole-axis gives
$$ B = \frac{\mu_0 m}{2\pi z^3} . $$ {#eq:mmt-dipole-axis}
At the distance $r$ in any direction, @eq:bsv-dipole written with vectors is
$$ \mathbf{B} = \frac{\mu_0}{4\pi r^3}\left[3(\mathbf{m}\cdot\hat{\mathbf{r}})\,\hat{\mathbf{r}} - \mathbf{m}\right] . $$ {#eq:mmt-dipole-field}
The field depends on the loop only through $\mathbf{m}$, so an atom, a coil and a small magnet with the same moment have the same far field. In the middle plane, where $\mathbf{m}\cdot\hat{\mathbf{r}}$ is zero, the field is half the size on the axis and points against $\mathbf{m}$. @fig:mmt-dipole-fall shows the field lines and checks the formula against the exact field of a loop.

::: figure fig:mmt-dipole-fall {fig=e1-09-dipole-fall width=1 interactive=dipole-drag}
(a) The field lines of a small magnet with the moment $\mathbf{m}$ at the centre, from @eq:mmt-dipole-field. At the point $P$, at the distance $r$ and the angle $\theta$ from the axis, the field has the part $B_r$ along $\hat{\mathbf{r}}$ and the part $B_\theta$ across it, drawn to scale; $\mathbf{B}$ is their sum. (b) The exact field of a loop of radius $a$ on its axis and in its middle plane, computed numerically, against the distance on log-log axes. The dashed lines are the dipole fields, two lines of slope $-3$. From $7a$ on, the exact field on the axis is within 3 % of the dipole field.
:::

The fall as $1/r^3$ is fast: at twice the distance the field is eight times weaker. A small magnet can have a strong field at its face. A few tens of centimetres away, its field is weaker than that of the Earth, about $\qty{50}{\mu T}$. The lab of this chapter uses this fall to measure the moment of a magnet.

@fig:mmt-loop-bar compares the field lines of a loop and of a bar magnet. Near the source they differ. Near the loop, the lines circle the wire. Near the bar magnet, they come out of its north end and go into its south end, and inside the magnet they run from the south end to the north end, so they close. Far away, the two patterns are the same dipole pattern. @sec:mmt-magnetization shows that this is no accident: a bar magnet is a set of current loops.

::: figure fig:mmt-loop-bar {fig=e1-09-loop-bar width=1}
The lines of $\mathbf{B}$ in a plane through the axis, computed from Biot and Savart's law. (a) A circular loop: the current comes out of the page on the left and goes in on the right. (b) A bar magnet, north end up. Inside the magnet, $\mathbf{B}$ points from the south end to the north end. Far from both sources the lines are the same.
:::

## A limit of the classical picture

Is a magnet then a classical object, a set of small currents? Not completely. Bohr in 1911, and van Leeuwen on her own in 1919, proved that classical physics gives no magnetism at all to a body in thermal equilibrium [@vanleeuwen1921]. The magnetic force on a charge is at right angles to its velocity, so it does no work. In classical statistical physics the field then drops out of the thermal average, and the average moment comes out exactly zero. The moments of atoms exist because quantum physics fixes the angular momentum of the electrons in units of $\hbar$ and gives the electron its spin. In this chapter we use the moments of the atoms as given, and we treat them with classical physics where this works: for the fields of the moments and for the forces on them.

::: check chk:mmt-atoms
1. An electron goes clockwise round a circle, seen from above. Which way do its angular momentum and its moment point?
2. Why does a helium atom have no moment, but a sodium atom has one?
3. Why did the silver beam split into two traces, and not into one wide band?
4. The field of a small magnet is $\qty{400}{\mu T}$ at $\qty{5}{cm}$ on its axis. What is it at $\qty{10}{cm}$? What is it at $\qty{10}{cm}$ in the middle plane?
:::
