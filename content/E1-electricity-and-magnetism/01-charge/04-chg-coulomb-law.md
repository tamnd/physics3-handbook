---
title: Coulomb's law
---

Hang two light charged balls and bring them nearer to each other: they push harder. Put more charge on one of them: it pushes harder again. How much harder? In 1785 Charles-Augustin Coulomb answered both questions with a balance that measured forces smaller than the weight of a grain of sand [@coulomb1785].

## The torsion balance

A thin silver wire holds a light horizontal needle with a small pith ball at one end, @fig:chg-torsion-balance. A second ball is fixed. Coulomb charged both balls with the same sign, and the moving ball swung away. A twisted wire pulls back with a torque proportional to the angle of twist, so the angle measures the force. By turning the head at the top of the wire, Coulomb pushed the ball back to a smaller separation and read the twist needed to hold it there.

::: figure fig:chg-torsion-balance {fig=e1-01-torsion-balance width=1 alt="A sketch of Coulomb's torsion balance. A glass cylinder holds a light horizontal needle hung from a thin silver wire. The needle carries a small pith ball at one end and a paper counterweight at the other. A second ball on an insulating rod is fixed inside the cylinder. A scale in degrees runs around the cylinder. At the top, a torsion head with a pointer and a scale lets the experimenter twist the wire by a measured angle."}
Coulomb's torsion balance, simplified. A thin wire holds a needle with a small ball. A second ball is fixed. When both balls are charged, the moving ball is pushed away, and the experimenter turns the head at the top to twist the wire back. The twist angle measures the force.
:::

::: experiment xp:chg-coulomb-trials (Coulomb's three trials)
Coulomb reported three trials [@coulomb1785]. With the balls $36^\circ$ apart on the scale, the twist was $36^\circ$. To hold them $18^\circ$ apart, he needed a twist of $144^\circ$, four times as much. To hold them $8.5^\circ$ apart, he needed $575.5^\circ$. Half the distance gives four times the force: the force goes as $1/r^2$. The third trial gives $575.5/36 = 16.0$ for a distance ratio of $36/8.5 = 4.24$, where $1/r^2$ predicts 18.0. Coulomb said that the balls lost some charge during the trial, which makes the force smaller. He gave no uncertainties. @fig:chg-coulomb-data plots the three trials on log scales.
:::

::: figure fig:chg-coulomb-data {fig=e1-01-coulomb-data width=1 alt="A log-log plot of the twist angle in degrees against the separation in degrees for Coulomb's three trials. The points at 36, 18 and 8.5 degrees have twists of 36, 144 and 575.5 degrees. A straight line of slope minus 2 passes through the first two points and a little above the third. Horizontal error bars of half a degree show an assumed reading uncertainty."}
Coulomb's three trials on log scales. The line has slope $-2$, the inverse square law. The error bars are an assumed reading uncertainty of $0.5^\circ$ on each separation: Coulomb gave none. A least-squares line through the three points has slope $-1.92$.
:::

The force also depends on the charges. Touch a charged metal ball with an equal neutral ball, and by symmetry the charge divides into two equal halves. With half the charge on one ball, the balance shows half the force. The force is proportional to each charge, so to their product.

## The law

::: law law:chg-coulomb (Coulomb's law) {evidence=xp:chg-coulomb-trials lean="none: an empirical law; the evidence is the torsion balance of this section and the tests of the inverse square law"}
Two point charges $q_1$ and $q_2$ at distance $r$ in vacuum exert forces on each other along the line between them. The size of each force is

$$
F = k \frac{|q_1 q_2|}{r^2}.
$$ {#eq:chg-coulomb-magnitude}

The force is a repulsion when the charges have the same sign and an attraction when they have opposite signs.
:::

This is **Coulomb's law**. A point charge is a charged body whose size is small compared with its distance from the other bodies. Chapter 3 shows that a sphere with its charge spread evenly over it acts like a point charge at its centre.

The number $k$ is the **Coulomb constant**. In SI units it is written as

$$
k = \frac{1}{4\pi\varepsilon_0} = 8.99 \times 10^{9}\ \mathrm{N\,m^2/C^2},
$$ {#eq:chg-coulomb-constant}

where $\varepsilon_0 = 8.854 \times 10^{-12}\ \mathrm{F/m}$ is the **vacuum permittivity**. The $4\pi$ looks strange here, but it makes later laws simpler: Gauss's law in Chapter 3 has no $4\pi$. Before 2019 the value of $\varepsilon_0$ was exact by definition. Since 2019 the SI fixes $e$ instead, and $\varepsilon_0$ is measured, with a relative uncertainty below $10^{-9}$ [@mohr2025].

## The vector form

A force has a direction, so we write the law with vectors. Put charge $q_1$ at position $\mathbf{r}_1$ and charge $q_2$ at $\mathbf{r}_2$. The vector from charge 2 to charge 1 is $\mathbf{r}_{12} = \mathbf{r}_1 - \mathbf{r}_2$. Its length is the distance $r_{12}$, and the unit vector along it is $\hat{\mathbf{r}}_{12} = \mathbf{r}_{12} / r_{12}$. @fig:chg-coulomb-vector shows these vectors.

::: figure fig:chg-coulomb-vector {fig=e1-01-coulomb-vector width=1 interactive=coulomb-drag alt="Two panels with two charges and their position vectors from an origin. The vector r12 runs from charge 2 to charge 1, and the unit vector r-hat-12 lies along it at charge 1. In panel a, both charges are positive: F12 on charge 1 points away from charge 2, along r-hat-12, and F21 on charge 2 points the opposite way. In panel b, the charges have opposite signs: F12 points towards charge 2 and F21 towards charge 1. In each panel the two force arrows have the same length."}
The vector form of Coulomb's law. The vector $\mathbf{r}_{12} = \mathbf{r}_1 - \mathbf{r}_2$ points from charge 2 to charge 1. (a) Like charges: $q_1 q_2 > 0$, and $\mathbf{F}_{12}$ points along $\hat{\mathbf{r}}_{12}$, away from charge 2. (b) Unlike charges: $q_1 q_2 < 0$, and $\mathbf{F}_{12}$ points towards charge 2. In both, $\mathbf{F}_{21} = -\mathbf{F}_{12}$.
:::

The force on charge 1 from charge 2 is then

$$
\mathbf{F}_{12} = k \frac{q_1 q_2}{r_{12}^2} \, \hat{\mathbf{r}}_{12} = k \frac{q_1 q_2}{r_{12}^3} \, \mathbf{r}_{12}.
$$ {#eq:chg-coulomb-vector}

The signs take care of the direction, with no extra rule. When $q_1 q_2 > 0$, the force on charge 1 points along $\hat{\mathbf{r}}_{12}$, away from charge 2: a repulsion. When $q_1 q_2 < 0$, it points the other way: an attraction. The second form, with $r_{12}^3$ in the denominator, is easier to compute with components, because $\mathbf{r}_{12}$ has the components $x_1 - x_2$, $y_1 - y_2$ and $z_1 - z_2$.

The force on charge 2 from charge 1 comes from @eq:chg-coulomb-vector with the labels swapped. Since $\mathbf{r}_{21} = -\mathbf{r}_{12}$ and $q_2 q_1 = q_1 q_2$,

$$
\mathbf{F}_{21} = -\mathbf{F}_{12}.
$$ {#eq:chg-third-law}

The two forces are equal in size and opposite in direction, as Newton's third law asks. A large charge and a small charge push each other with forces of the same size.

::: example ex:chg-bead (A bead that floats)
A small charged ball with $Q = 50\ \mathrm{nC}$ is fixed on an insulating stand. A light plastic bead with charge $q = 2.0\ \mathrm{nC}$ floats at rest $5.0\ \mathrm{cm}$ straight above it. What is the mass of the bead?

The bead is at rest, so the forces on it add to zero, @fig:chg-bead. Gravity pulls down with $mg$. The ball repels the bead, both charges are positive, so the Coulomb force points straight up:

$$
F = k\frac{qQ}{r^2} = 8.99 \times 10^{9}\ \mathrm{N\,m^2/C^2} \times \frac{(2.0 \times 10^{-9}\ \mathrm{C})(5.0 \times 10^{-8}\ \mathrm{C})}{(0.050\ \mathrm{m})^2} = 3.6 \times 10^{-4}\ \mathrm{N}.
$$

Then $m = F/g = (3.6 \times 10^{-4}\ \mathrm{N}) / (9.8\ \mathrm{m/s^2}) = 3.7 \times 10^{-5}\ \mathrm{kg}$, or $37\ \mathrm{mg}$, a bead of a few millimetres. This balance is not stable: push the bead a little sideways, and the push of the ball has a sideways part that moves it further away. Chapter 3 shows that no arrangement of fixed charges can hold a charge in stable rest.
:::

::: figure fig:chg-bead {fig=e1-01-bead width=1 alt="A small fixed ball with charge Q at the bottom and a bead with charge q 5 cm above it. On the bead, the Coulomb force F points up and the weight mg points down, with equal lengths."}
The free-body diagram of the floating bead. The Coulomb force from the ball balances the weight.
:::

## Electricity against gravity

Coulomb's law looks like Newton's law of gravitation: both forces fall as $1/r^2$, and both are proportional to a product. But the sizes differ by many powers of ten.

::: example ex:chg-electric-gravity (Electric and gravitational force between two protons)
Compare the electric force and the gravitational force between two protons.

Both forces fall as $1/r^2$, so their ratio does not depend on the distance:

$$
\frac{F_\mathrm{e}}{F_\mathrm{g}} = \frac{k e^2 / r^2}{G m_\mathrm{p}^2 / r^2} = \frac{k e^2}{G m_\mathrm{p}^2} = 1.24 \times 10^{36},
$$

with $e = 1.602176634 \times 10^{-19}\ \mathrm{C}$, $G = 6.674 \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ and $m_\mathrm{p} = 1.673 \times 10^{-27}\ \mathrm{kg}$. In hydrogen the electron and the proton are about one Bohr radius, $a_0 = 5.29 \times 10^{-11}\ \mathrm{m}$, apart, and their electric attraction is $k e^2 / a_0^2 = 8.2 \times 10^{-8}\ \mathrm{N}$. That is small for us, but it gives the electron an acceleration of about $9 \times 10^{22}\ \mathrm{m/s^2}$, near $10^{22}$ times $g$. @fig:chg-electric-gravity compares the ratio for two protons with the ratio for two electrons.
:::

::: figure fig:chg-electric-gravity {fig=e1-01-electric-gravity width=1 alt="A horizontal log scale of force ratios from 1 to 10 to the 40. A long bar for two protons reaches 1.24 times 10 to the 36. A longer bar for two electrons reaches 4.2 times 10 to the 42, beyond the scale end with an arrow. Markers for scale show 10 to the 9 and 10 to the 18."}
The ratio of the electric force to the gravitational force, on a log scale. For two protons it is $1.24 \times 10^{36}$, and for two electrons $4.2 \times 10^{42}$, at any distance.
:::

If electricity is so much stronger, why does gravity hold the planets in their orbits? Because matter is neutral to the precision of @sec:chg-conservation. The positive and negative charges of a planet cancel, and their electric forces on another planet cancel too. Gravity has only one sign of mass, so nothing cancels it, and it adds up over every atom.

::: estimate est:chg-two-glasses (Two glasses of water)
Take the glass of water of @est:chg-water-charge, with $1.3 \times 10^{7}\ \mathrm{C}$ of electrons. Remove one percent of the electrons from each of two such glasses, and put them $1\ \mathrm{m}$ apart. How hard do they push each other?

Each glass then has $Q = 1.3 \times 10^{5}\ \mathrm{C}$, and

$$
F = k \frac{Q^2}{r^2} = 8.99 \times 10^{9}\ \mathrm{N\,m^2/C^2} \times \frac{(1.3 \times 10^{5}\ \mathrm{C})^2}{(1\ \mathrm{m})^2} = 1.6 \times 10^{20}\ \mathrm{N}.
$$

That is nearly $10^{20}$ times the weight of a glass of water. No glass could hold such a charge: the electrons would be pulled back from the air at once. A real charged body has a tiny excess, of the order of one electron in $10^{12}$, as in @ex:chg-electrons-count.
:::

::: check chk:chg-coulomb-law
1. Two charges are $2\ \mathrm{cm}$ apart. You move them to $6\ \mathrm{cm}$. By what factor does the force change?
2. Charge $q_1 = +3\ \mu\mathrm{C}$ is at the origin and $q_2 = -1\ \mu\mathrm{C}$ is at $(2\ \mathrm{m}, 0, 0)$. What are the direction of $\mathbf{r}_{12}$ and the direction of $\mathbf{F}_{12}$?
3. Charge $Q$ is ten times charge $q$. Which charge feels the larger force?
:::
