---
title: The energy of charges and fields
---

A charged [thundercloud]{.idx sub="energy of"} holds a large energy, and a flash of lightning releases it in less than a second. Where was the energy before the flash? In this section we find the energy of a set of charges, first point by point and then for a charged sphere. Then we see that the same energy can be counted as a property of the field, spread through the space round the charges.

## The energy of a set of charges

Bring the charges in from far away, one at a time and slowly, so that they gain no kinetic energy. The work that you do is the potential energy of the set. The first charge costs no work, because no other charge is there. The second costs $q_2$ times the potential of the first at its place, $kq_1q_2/r_{12}$. The third costs $q_3$ times the potential of the first two, $kq_1q_3/r_{13} + kq_2q_3/r_{23}$, and so on. Each pair of charges appears once:
$$ U = \sum_{\text{pairs}} \frac{kq_iq_j}{r_{ij}} . $$ {#eq:pot-system-energy}
The order in which you bring the charges does not change the sum. $U$ is also the work that the electric forces do when the charges fly apart to far away. A negative $U$ means a bound set: you must supply the energy $|U|$ to pull it apart.

There is a second way to write the sum. Let $V_i$ be the potential at the charge $q_i$ due to all the other charges. Then the sum $\sum_i q_iV_i$ counts each pair twice, once from each end, so
$$ U = \frac12\sum_i q_iV_i . $$ {#eq:pot-half-sum}

::: example ex:pot-assemble (Three charges on a triangle)
The charges $q_1 = q_2 = \qty{2.0}{nC}$ and $q_3 = \qty{-2.0}{nC}$ are to sit on the corners of an equilateral triangle with the side $a = \qty{10}{cm}$. How much work does it take to bring them in from far away, one by one? What is the energy of the set?

Each pair has $k|q_iq_j|/a = \qty{8.99e9}{N m^2/C^2} \times (\qty{2.0e-9}{C})^2/\qty{0.10}{m} = \qty{3.60e-7}{J}$. Bring $q_1$ first: $W_1 = 0$. Then $q_2$, against the push of $q_1$: $W_2 = \qty{+3.60e-7}{J}$. Then $q_3$, pulled in by both: $W_3 = 2 \times \qty{-3.60e-7}{J} = \qty{-7.20e-7}{J}$, @fig:pot-assemble. The sum is
$$ U = W_1 + W_2 + W_3 = \qty{-3.60e-7}{J} , $$
the sum over the three pairs, $+1 - 1 - 1$ times $\qty{3.60e-7}{J}$. The set is bound. To take the three charges apart again you must do the work $\qty{3.60e-7}{J}$. By @eq:pot-half-sum, each positive charge sits at the potential $k(q - q)/a = 0$, and $q_3$ at $2kq/a$, so $U = \tfrac12 q_3 \times 2kq/a = -kq^2/a$, the same.
:::

::: figure fig:pot-assemble {fig=e1-04-assemble width=1 interactive=assemble-charges}
The charges of @ex:pot-assemble brought in from far away, one at a time. Each step costs the new charge times the potential of the charges already in place: $0$, then $\qty{+0.36}{\mu J}$ against the push of $q_1$, then $\qty{-0.72}{\mu J}$ for $q_3$, which both pull in. The sum, $\qty{-0.36}{\mu J}$, is the energy of the set.
:::

The same sum explains why a crystal of salt holds together. Its ions of $+e$ and $-e$ sit at the distance $\qty{0.28}{nm}$, so that each unlike pair has about $\qty{-5}{eV}$. Pairs of like ions farther apart add positive terms, but the sum over the whole crystal stays negative. @exr:pot-ion-chain carries out this sum for a row of ions.

## The energy of a charged sphere

For a body with a charge spread through it, the sum of @eq:pot-half-sum becomes an integral over the pieces $\mathrm{d}q$:
$$ U = \frac12\int V\,\mathrm{d}q . $$ {#eq:pot-continuous-energy}
A thin shell of radius $R$ shows where the $\tfrac12$ comes from. Charge it bit by bit. When it holds the charge $q$, its potential is $kq/R$ by @eq:pot-shell, and the next bit $\mathrm{d}q$ costs the work $kq\,\mathrm{d}q/R$. From $0$ to $Q$,
$$ U = \int_0^Q \frac{kq}{R}\,\mathrm{d}q = \frac{kQ^2}{2R} = \frac12 QV . $$ {#eq:pot-shell-energy}
The first bits went in at a low potential and the last at the full $V = kQ/R$, so the work is half of $QV$.

::: derivation der:pot-ball-energy (The energy of a uniformly charged ball)
Build the ball of radius $R$ and charge $Q$ layer by layer from the centre out. When it has the radius $r$, it holds the charge $q = Qr^3/R^3$, and the potential at its surface is $kq/r = kQr^2/R^3$. The next layer, of thickness $\mathrm{d}r$, holds $\mathrm{d}q = 3Qr^2\,\mathrm{d}r/R^3$. To bring it from far away costs
$$ \mathrm{d}U = \frac{kQr^2}{R^3}\,\frac{3Qr^2\,\mathrm{d}r}{R^3} = \frac{3kQ^2r^4}{R^6}\,\mathrm{d}r . $$
From $r = 0$ to $R$,
$$ U = \frac{3kQ^2}{R^6}\,\frac{R^5}{5} = \frac{3}{5}\frac{kQ^2}{R} . $$ {#eq:pot-ball-energy}
:::

::: lean der:pot-ball-energy
Lean checks the integral of this derivation for $R \ne 0$. With the integral of Mathlib, it shows that the integral of $(kQr^2/R^3)(3Qr^2/R^3)$ from $0$ to $R$ is @eq:pot-ball-energy. The potential $kq/r$ at the surface of each layer is an assumption in Lean.
:::

For the same charge and radius the ball has $3/5$ and the shell $1/2$ of $kQ^2/R$. In the ball some of the charge sits close to the centre, near the rest of the charge, so it costs more to build. @fig:pot-build-sphere compares the two. The plastic ball of @ex:pot-ball has $U = 0.6 \times \qty{8.99e9}{N m^2/C^2} \times (\qty{2.0e-8}{C})^2/\qty{0.050}{m} = \qty{4.3e-5}{J}$, a small energy.

::: figure fig:pot-build-sphere {fig=e1-04-build-sphere width=0.8}
The work to build a charged sphere. Each new bit $\mathrm{d}q$ goes in at the potential $V$ of the charge $q$ already in place, and the area under the curve is $U/(kQ^2/R)$. For the shell $V = kq/R$, a straight line (dashed), and the area is $1/2$, half of the square $QV$. For the ball $V = (kQ/R)(q/Q)^{2/3}$ at the surface of the part already built. The curve lies higher, and the area is $3/5$, which is $1/10$ more.
:::

::: example ex:pot-dome (The energy of a Van de Graaff dome)
The school generator of @est:pot-van-de-graaff has a dome of radius $R = \qty{0.15}{m}$ at $V = \qty{450}{kV}$ and the charge $Q = \qty{7.5}{\mu C}$. How much energy does the dome hold? Compare it with a $\qty{9}{V}$ battery, which can move about $\qty{0.5}{A h} = \qty{1800}{C}$.

The dome is a shell, so by @eq:pot-shell-energy
$$ U = \tfrac12 QV = \tfrac12 \times \qty{7.5e-6}{C} \times \qty{4.5e5}{V} = \qty{1.7}{J} . $$
The battery gives $\qty{1800}{C} \times \qty{9}{V} = \qty{1.6e4}{J}$, ten thousand times more. The dome has a high voltage but a small charge. A spark from it stings, but its energy is about that of a ball of $\qty{170}{g}$ that falls $\qty{1}{m}$.
:::

::: estimate est:pot-electron-radius (How large is an electron?)
By @eq:pot-shell-energy the energy of a charge $e$ on a sphere grows without limit as the sphere shrinks. A point charge would have an infinite energy. Suppose that the rest energy $m_\mathrm{e}c^2$ of the electron is the electric energy of its charge on a sphere of radius $r$. Up to a factor of order 1, $ke^2/r \approx m_\mathrm{e}c^2$, so
$$ r_\mathrm{e} = \frac{ke^2}{m_\mathrm{e}c^2} = \frac{\qty{1.440}{MeV fm}}{\qty{0.511}{MeV}} = \qty{2.82}{fm} , $$
with $ke^2 = \qty{1.440}{MeV fm}$, a handy value for atoms and nuclei. This length is the [classical radius of the electron]{.idx key="electron!classical radius of"}, and CODATA gives it as $\qty{2.8179e-15}{m}$ [@mohr2025]. It sets the scale at which the classical picture of the electron fails. Collisions of electrons and positrons at the [LEP collider]{.idx} show no size of the electron. Read as a radius, they put it below \qty{1.1e-19}{m}, more than twenty thousand times smaller than $r_\mathrm{e}$ [@schael2013]. Volume E5 returns to this problem, and [quantum field theory]{.idx} (Volume H2) treats the energy of the electron in another way.
:::

::: estimate est:pot-fission (Why a uranium nucleus splits)
A nucleus has the radius $R \approx r_0A^{1/3}$, with $A$ the number of protons and neutrons and $r_0 \approx \qty{1.2}{fm}$ [@krane1988]. A [uranium 235]{.idx sub="fission of"} nucleus that has taken a neutron has $Z = 92$ protons and $A = 236$, so $R = \qty{7.42}{fm}$. Treat its charge $Ze$ as a uniform ball. By @eq:pot-ball-energy its electric energy is
$$ U = \frac35\,\frac{k(Ze)^2}{R} = 0.6 \times \frac{92^2 \times \qty{1.440}{MeV fm}}{\qty{7.42}{fm}} = \qty{986}{MeV} . $$
Split it into two equal halves with $Z = 46$ and $A = 118$, so $R = \qty{5.886}{fm}$ and $U = \qty{310.6}{MeV}$ each. Far apart the halves hold $\qty{621}{MeV}$, so the split lowers the electric energy by $\qty{365}{MeV}$.

The nuclear force works the other way: two halves have more surface than one ball, and each surface nucleon is held less tightly. The net release is about $\qty{200}{MeV}$ [@krane1988]. Most of it is the kinetic energy of the two halves, pushed apart by their repulsion. At contact, their centres are $2R = \qty{11.77}{fm}$ apart, and the repulsion has the energy $k(46e)^2/\qty{11.77}{fm} = \qty{259}{MeV}$, @fig:pot-fission. Real halves separate as stretched drops, farther apart than this, and get less. In 1939 [Meitner]{.idx key="Meitner, Lise"} and [Frisch]{.idx key="Frisch, Otto Robert"} made this estimate from the charge and the radius of the nucleus and found about 200 MeV [@meitner1939].
:::

::: figure fig:pot-fission {fig=e1-04-fission width=0.8}
The electric energy of a uranium 236 nucleus as a uniform ball, $\qty{986}{MeV}$ (left), and of its two halves against the distance $d$ between their centres. The halves have $\qty{880}{MeV}$ when they touch, at $d = \qty{11.8}{fm}$, and $\qty{621}{MeV}$ far apart (dashed). The arrow marks the $\qty{259}{MeV}$ that their repulsion gives them as they fly apart.
:::

## The energy in the field

Where does the energy of a charged shell sit? Compute the integral of $\tfrac12\varepsilon_0E^2$ over all space. Inside the shell $E = 0$. Outside, $E = kQ/r^2$, and a thin spherical layer of radius $r$ and thickness $\mathrm{d}r$ has the volume $4\pi r^2\,\mathrm{d}r$:
$$ \int_R^\infty \frac{\varepsilon_0}{2}\,\frac{k^2Q^2}{r^4}\,4\pi r^2\,\mathrm{d}r = 2\pi\varepsilon_0k^2Q^2\int_R^\infty \frac{\mathrm{d}r}{r^2} = \frac{kQ^2}{2R} , $$
since $2\pi\varepsilon_0 k = 1/2$. This is @eq:pot-shell-energy. So we can say that the energy of the shell is stored in its field, with the energy per volume
$$ u_E = \frac{\varepsilon_0E^2}{2} . $$ {#eq:pot-energy-density}
This is the **energy density of the electric field**. Its unit is $\mathrm{J/m^3}$. For the uniform ball, the same integral over the field inside and outside gives $3kQ^2/(5R)$, @eq:pot-ball-energy. The result holds for every set of charges at rest [@purcell2013; @griffiths2017]: the integral of $u_E$ over all space equals the energy of @eq:pot-system-energy plus the energy that each charge has on its own. Chapter 5 finds the same $u_E$ in a capacitor.

@fig:pot-field-energy shows where the energy of the ball of @ex:pot-ball sits. Half the energy of the shell lies within $r = 2R$, and half the energy of the ball within $r = 5R/3$. Only one sixth of the energy of the ball is inside the ball.

::: figure fig:pot-field-energy {fig=e1-04-field-energy width=1}
(a) The energy per volume $u_E = \varepsilon_0E^2/2$ of the field of the ball of @ex:pot-ball. It grows as $r^2$ inside, reaches $\qty{0.023}{J/m^3}$ at the surface and falls as $1/r^4$ outside. (b) The part of the whole energy that lies within the radius $r$. For the shell it is $1 - R/r$ outside. For the ball it is $1/6$ at the surface and $1/2$ at $r = 5R/3$.
:::

For charges at rest the two pictures give the same total, and either one serves. The picture of the field is the one that lasts. A radio wave carries energy across empty space, far from any charge, and Chapter 13 finds that its energy is the $u_E$ of its electric field and a like term for its magnetic field.

::: estimate est:pot-storm-energy (The energy in the air of a storm)
In [fair weather]{.idx key="fair-weather field"} the field near the ground is about $\qty{100}{V/m}$ [@feynman1964]. By @eq:pot-energy-density its energy per volume is $\tfrac12 \times \const[3]{epsilon_0} \times (\qty{100}{V/m})^2 = \qty{4.4e-8}{J/m^3}$. At the breakdown field of air, $\qty{3e6}{V/m}$, it is $\qty{40}{J/m^3}$. Air can hold no more, and petrol holds about $\qty{3e10}{J/m^3}$. @fig:pot-air-energy shows these values on one scale. Inside a thundercloud, fields of $\qty{1e5}{V/m}$ and more are measured [@rakov2003]. Take this field through a block of air $\qty{5}{km}$ on a side. Then $u_E = \qty{0.044}{J/m^3}$, the volume is $\qty{1.25e11}{m^3}$, and the energy is about $\qty{5.5e9}{J}$. This agrees with the 1 to 10 GJ of a flash in @est:pot-lightning. The energy of the flash was stored in the field of the cloud.
:::

::: figure fig:pot-air-energy {fig=e1-04-air-energy width=0.8}
The energy per volume $u_E = \varepsilon_0E^2/2$ of a field in air, @est:pot-storm-energy, on logarithmic scales. It is \qty{4.4e-8}{J/m^3} in fair weather, \qty{0.044}{J/m^3} in a thundercloud and \qty{40}{J/m^3} at the breakdown field, where the line ends. Petrol (dashed) holds about \qty{3e10}{J/m^3}, nearly $10^9$ times more.
:::

::: check chk:pot-energy
1. Three equal charges $q$ sit on the corners of an equilateral triangle with the side $a$. What is the energy of the set?
2. You double the charge on a metal sphere. By what factor does its energy grow?
3. A region has a uniform field of $\qty{1.0e4}{V/m}$. How much energy does $\qty{1.0}{m^3}$ of its field hold?
:::
