---
title: Electric potential
---

Hold a small charge at one point near a charged ball, and then a charge twice as large at the same point. By @eq:pot-pair-energy the energy is twice as large too. Divide each energy by its charge, and you get one number, which belongs to the point. In Chapter 2 we divided the force on a test charge by its charge in the same way and got the field.

## Energy per charge

::: definition def:pot-potential (Electric potential)
Put a small test charge $q_0$ at a point, with the other charges fixed. Its electric potential energy there is $U$. The **electric potential** at the point is
$$ V = \frac{U}{q_0} . $$ {#eq:pot-potential}
The difference of the potential between two points $A$ and $B$ is minus the work of the field per unit charge along any path from $A$ to $B$:
$$ V_B - V_A = -\int_A^B \mathbf{E}\cdot\mathrm{d}\mathbf{l} . $$ {#eq:pot-difference}
:::

The potential, like the field, is a property of the place, made by the other charges. It does not depend on $q_0$. Unlike the field, it is a number with no direction, so it is easier to compute and to draw. Only differences of $V$ have a meaning: we may add the same constant to $V$ everywhere, and no force changes. The choice of the point where $V = 0$ is the choice of the zero of the potential. For charges in a finite region we choose $V = 0$ far away. In a circuit we choose $V = 0$ at one wire, called the ground.

In the SI, the unit of potential is the **volt**, $\qty{1}{V} = \qty{1}{J/C}$. A potential difference is also called a [voltage]{.idx}. We can now write the unit of the field, N/C, as V/m: $\qty{1}{N/C} = \qty{1}{N m/(C m)} = \qty{1}{J/(C m)} = \qty{1}{V/m}$. From now on we give fields in V/m.

Now we can answer the question of the chapter. The "1.5 V" on a cell is the potential difference between its two terminals. Each coulomb of charge that moves through a lamp from the positive terminal to the negative terminal gets $\qty{1.5}{J}$ from the electric force, and the lamp turns it into light and heat. Inside the cell, chemical reactions push each coulomb back up to the positive terminal and give it $\qty{1.5}{J}$ again. So the number on a [battery]{.idx} is an energy per charge. A large cell and a small cell give the same energy per coulomb, because the same chemical reaction drives both. The large cell can move more coulombs before it is flat.

When a charge $q$ moves from $A$ to $B$, its potential energy changes by
$$ \Delta U = q\,(V_B - V_A) . $$ {#eq:pot-energy-change}
If only the electric force does work on it, its kinetic energy changes by the same amount with the opposite sign, so
$$ K + qV = \text{constant} . $$ {#eq:pot-energy-conservation}
A positive charge speeds up as it moves toward lower potential, as a ball speeds up when it rolls downhill. A negative charge speeds up as it moves toward higher potential.

## The electronvolt

An electron that moves through a potential difference of $\qty{1}{V}$, from low to high potential, gains the kinetic energy $e \times \qty{1}{V}$. This amount is a unit of energy, the **electronvolt**:
$$ \qty{1}{eV} = e \times \qty{1}{V} = \const[full]{e} \times \qty{1}{V} = \qty{1.602176634e-19}{J} . $$ {#eq:pot-electronvolt}
Since 2019 the elementary charge is exact, so this value is exact too. The electronvolt fits the energies of atoms and molecules. With its multiples keV, MeV, GeV and TeV it also fits nuclei and particles. @fig:pot-electronvolt places some energies on one scale.

::: figure fig:pot-electronvolt {fig=e1-04-electronvolt width=1}
Energies in electronvolts on a scale of powers of ten. From the left: the thermal energy $k_\mathrm{B}T$ at room temperature, the photons of visible light, and the energy to free the electron of hydrogen. Then the electron accelerated through $\qty{100}{V}$ in @ex:pot-electron-gun, and the energy of an X-ray tube. At the right: the rest energy $mc^2$ of the electron, the energy of the fission of a uranium nucleus and the rest energy of the proton.
:::

::: example ex:pot-electron-gun (An electron accelerated through 100 V)
In an [electron gun]{.idx}, @fig:pot-electron-gun, electrons leave a hot cathode with almost no speed. They are accelerated toward an anode that is $\qty{100}{V}$ above the cathode, and some pass through a hole in it. How fast are they? How fast would a proton be after the same potential difference, from the anode to the cathode?

The electron has the charge $-e$, and it moves from $V = 0$ to $V = \qty{100}{V}$. By @eq:pot-energy-conservation its kinetic energy grows by $e \times \qty{100}{V} = \qty{100}{eV} = \qty{1.602e-17}{J}$. Then
$$ v = \sqrt{\frac{2K}{m_\mathrm{e}}} = \sqrt{\frac{2 \times \qty{1.602e-17}{J}}{\const[4]{m_e}}} = \qty{5.93e6}{m/s} . $$
This is 1.98 % of the speed of light. The kinetic energy is $\qty{100}{eV}$ and the rest energy of the electron is $m_\mathrm{e}c^2 = \qty{511}{keV}$, so their ratio is $2.0 \times 10^{-4}$, and Newton's formula for $K$ is good to a few parts in $10^4$.

The proton gains the same energy, $\qty{100}{eV}$, because its charge has the same size. Its mass is 1836 times larger, so its speed is $\sqrt{1836} = 42.85$ times smaller, $\qty{1.38e5}{m/s}$. One voltage gives the same energy to the two particles, but not the same speed.
:::

::: figure fig:pot-electron-gun {fig=e1-04-electron-gun width=1}
(a) An electron gun: electrons leave the hot cathode at $V = 0$ and are pulled toward the anode at $V = \qty{100}{V}$. (b) Along the gap, the potential rises and the potential energy $-eV$ of an electron falls. The kinetic energy grows by the same amount, so the sum stays at zero.
:::

## The potential of a point charge

A point charge $q$ at the origin and a test charge $q_0$ at the distance $r$ have the energy $U = kqq_0/r$ by @eq:pot-pair-energy, with $U = 0$ far apart. Divide by $q_0$:
$$ V = \frac{kq}{r} = \frac{1}{4\pi\varepsilon_0}\frac{q}{r} . $$ {#eq:pot-point}
Round a positive charge the potential is positive, and it rises without limit as you come closer. Round a negative charge it is negative. Both go to zero far away, @fig:pot-point-surface. They fall in size as $1/r$, more slowly than the field, which falls as $1/r^2$.

::: figure fig:pot-point-surface {fig=e1-04-point-surface width=1 interactive=potential-surface}
The potential $V = kq/r$ of a positive point charge, drawn as a height over the plane, with the contour lines of equal $V$ below. The surface is cut at a largest height near the charge, where $V$ grows without limit. The steeper the surface, the stronger the field.
:::

For many point charges, the potentials add, because the energies add:
$$ V = \sum_i \frac{kq_i}{r_i} , $$ {#eq:pot-superposition}
where $r_i$ is the distance of the point from $q_i$. This is a sum of numbers with signs, not of vectors. That makes the potential much easier to compute than the field.

::: example ex:pot-hydrogen (The energy of the electron of hydrogen)
In the simplest model of hydrogen, the electron moves on a circle of radius $a_0 = \const[4]{a_0}$ round the proton. Find the potential of the proton at the electron, the potential energy of the electron, its kinetic energy and its total energy, in electronvolts.

The potential of the proton at the distance $a_0$ is
$$ V = \frac{ke}{a_0} = \frac{\qty{8.988e9}{N m^2/C^2} \times \const[4]{e}}{\const[4]{a_0}} = \qty{27.2}{V} . $$
The electron has the charge $-e$, so its potential energy is $U = -e \times \qty{27.2}{V} = \qty{-27.2}{eV}$, or $\qty{-4.36e-18}{J}$. On a circle the attraction gives the centripetal force: $m_\mathrm{e}v^2/a_0 = ke^2/a_0^2$, so $K = \tfrac12 m_\mathrm{e}v^2 = ke^2/(2a_0) = -U/2 = \qty{13.6}{eV}$. The total energy is $K + U = \qty{-13.6}{eV}$. To free the electron you must give it $\qty{13.6}{eV}$, @fig:pot-hydrogen. The measured energy that frees the electron of a [hydrogen atom]{.idx sub="ionization energy of"} is $\qty{13.6}{eV}$. Volume Q1 explains why this model, which is wrong in its picture of an orbit, gets the energy right.
:::

::: figure fig:pot-hydrogen {fig=e1-04-hydrogen width=0.8}
The energies of the electron of hydrogen in the circle model, in eV. The potential energy is $-27.2$ eV, the kinetic energy $+13.6$ eV, and their sum $-13.6$ eV (dashed). An energy of 13.6 eV brings the electron to $E = 0$, far away and at rest.
:::

## The dipole

A dipole is a charge $+q$ and a charge $-q$ at the distance $d$ (@sec:efl-dipole). Put the dipole along the $x$ axis with its centre at the origin. At a point $x > d/2$ on the axis, @eq:pot-superposition gives
$$ V = \frac{kq}{x - d/2} - \frac{kq}{x + d/2} = \frac{kqd}{x^2 - d^2/4} . $$ {#eq:pot-dipole-axis-exact}
Far away, at $x \gg d$, $V \approx kp/x^2$, with the dipole moment $p = qd$. At a point at the distance $r \gg d$ in a direction at the angle $\theta$ from the axis, measured from the side of $+q$, the two distances differ by about $d\cos\theta$, and the same steps give
$$ V \approx \frac{kp\cos\theta}{r^2} . $$ {#eq:pot-dipole}
The potential of a dipole falls as $1/r^2$, one power faster than the potential of one charge, because the two charges nearly cancel. On the bisector, $\theta = 90^\circ$, $V = 0$ at every distance.

::: example ex:pot-dipole-axis (The potential on the axis of a dipole)
A dipole has $q = \qty{1.0}{nC}$ and $d = \qty{4.0}{cm}$. Find the potential on its axis $\qty{10}{cm}$ from its centre, on the side of $+q$. Compare it with the far-field formula.

The point is $\qty{8.0}{cm}$ from $+q$ and $\qty{12}{cm}$ from $-q$:
$$ V = \qty{8.99e9}{N m^2/C^2} \times \qty{1.0e-9}{C} \times \left(\frac{1}{\qty{0.080}{m}} - \frac{1}{\qty{0.120}{m}}\right) = \qty{37.5}{V} . $$
The far-field formula gives $kp/x^2 = \qty{8.99e9}{N m^2/C^2} \times \qty{4.0e-11}{C m}/(\qty{0.10}{m})^2 = \qty{36.0}{V}$, 4 % low. By @eq:pot-dipole-axis-exact the ratio of the two is $1 - d^2/(4x^2) = 0.96$. @fig:pot-axis-potential shows the exact and the far potential along the whole axis.
:::

::: figure fig:pot-axis-potential {fig=e1-04-axis-potential width=0.8}
The potential along the axis of the dipole of @ex:pot-dipole-axis, with $+q$ at $x = 2$ cm and $-q$ at $x = -2$ cm. The exact potential (solid) goes to $\pm\infty$ at the charges and is zero at the centre. The far-field formula $kp/x^2$ with its sign (dashed) agrees with it beyond about 10 cm. The point marks the example.
:::

## How large are voltages?

The largest voltage that a charged body can hold in air is limited by the breakdown of the air, near $E_\mathrm{b} = \qty{3e6}{V/m}$ (@sec:efl-field) [@purcell2013]. A metal sphere of radius $R$ with the charge $Q$, far from other charges, is, outside, like a point charge at its centre (Chapter 3). So its potential is $V = kQ/R$, and the field at its surface is $E = kQ/R^2 = V/R$. The air breaks down when $V/R$ reaches $E_\mathrm{b}$, so the largest potential is
$$ V_\mathrm{max} = E_\mathrm{b}R . $$ {#eq:pot-sphere-limit}
A large sphere holds a large voltage, and a sharp point holds almost none.

::: estimate est:pot-knuckle (The voltage of your body before a spark)
@est:efl-spark found that a knuckle of radius $\qty{1}{cm}$ sparks when its charge reaches about $\qty{30}{nC}$. By @eq:pot-sphere-limit its potential is then about $\qty{3e6}{V/m} \times \qty{0.01}{m} = \qty{3e4}{V}$. A spark that jumps a gap of $\qty{3}{mm}$ needs a field of $E_\mathrm{b}$ across it, a voltage near $\qty{3e6}{V/m} \times \qty{0.003}{m} = \qty{9}{kV}$. Both estimates say that you were some thousands of volts above the door handle. Yet the spark does you no harm. Its energy is of the order of $QV$, here $\qty{3e-8}{C} \times \qty{3e4}{V} \approx \qty{1}{mJ}$, and it lasts a microsecond or less. A high potential by itself is not dangerous: what matters is the energy and the current that it can drive (Chapter 6).
:::

::: estimate est:pot-van-de-graaff (Van de Graaff generators)
A school [Van de Graaff generator]{.idx} has a metal dome of radius about $R = \qty{0.15}{m}$. By @eq:pot-sphere-limit it can reach
$$ V_\mathrm{max} = \qty{3e6}{V/m} \times \qty{0.15}{m} = \qty{4.5e5}{V} , $$
about $\qty{450}{kV}$, with the charge $Q = V_\mathrm{max}R/k = \qty{7.5}{\mu C}$ on the dome. In 1933 Robert Van de Graaff, Karl Compton and Lester Van Atta described a machine for $\qty{10}{MV}$ with two aluminium spheres 15 feet ($\qty{4.6}{m}$) across, for the acceleration of nuclear particles [@vandegraaff1933]. One sphere was charged positive and the other negative, so the voltage between them is about twice the potential of one sphere. With $R = \qty{2.29}{m}$ our estimate gives $\qty{6.9}{MV}$ for each sphere in dry air, about $\qty{14}{MV}$ between the two. Real spheres have seams and dust that break down sooner, and damp air breaks down sooner too. So the later machines were put in steel tanks filled with a gas at high pressure, which breaks down at a much higher field.
:::

::: estimate est:pot-lightning (The voltage and the energy of lightning)
Balloons that rise through [thunderstorms]{.idx key="thunderstorm!potential in"} carry instruments that measure the field on the way up. By @eq:pot-difference the integral of the field along the path gives the potential. [Marshall]{.idx key="Marshall, Thomas C."} and [Stolzenburg]{.idx key="Stolzenburg, Maribeth"} found potentials from $\qty{-102}{MV}$ to $\qty{+94}{MV}$ inside storms, and differences of 20 to 130 MV between the charged layers of one storm [@marshall2001]. A flash of [lightning]{.idx} to the ground carries about $\qty{20}{C}$ [@rakov2003]. If this charge falls through about $\qty{100}{MV}$, the energy by @eq:pot-energy-change is
$$ |\Delta U| = Q\,\Delta V \approx \qty{20}{C} \times \qty{1e8}{V} = \qty{2e9}{J} . $$
[Rakov]{.idx key="Rakov, Vladimir A."} and [Uman]{.idx key="Uman, Martin A."} give 1 to 10 GJ for one flash [@rakov2003], in agreement. This is the energy of the burning of about 40 kg of petrol, released in less than a second. In one storm in India in 2014, the change of the rate of cosmic-ray muons at the ground gave a potential of $\qty{1.3}{GV}$, but this is an indirect measurement [@hariharan2019].
:::

@fig:pot-voltage-scale places these voltages on one scale, from a cell to a thundercloud.

::: figure fig:pot-voltage-scale {fig=e1-04-voltage-scale width=1}
Voltages on a scale of powers of ten. In daily life: a $\qty{1.5}{V}$ cell, a USB port ($\qty{5}{V}$), a $\qty{9}{V}$ battery and the mains ($\qty{230}{V}$). Sparks and machines: the spark from a knuckle (about $\qty{10}{kV}$), a school Van de Graaff generator ($\qty{450}{kV}$) and the design of Van de Graaff's machine of 1933 ($\qty{10}{MV}$). Thunderstorms: the largest difference measured by balloon ($\qty{130}{MV}$) and the potential of a thundercloud inferred from muons ($\qty{1.3}{GV}$).
:::

::: check chk:pot-potential
1. A proton moves from a point at $\qty{200}{V}$ to a point at $\qty{50}{V}$. Does its kinetic energy grow or fall, and by how many electronvolts, if only the electric force acts?
2. Find the potential $\qty{0.50}{m}$ from a charge of $\qty{-3.0}{nC}$.
3. A charge $+q$ and a charge $-q$ sit at two neighbouring corners of a square with the side $a$. Find the potential at the centre of the square and at each of the two empty corners.
:::
