---
title: Using symmetry
---

Gauss's law holds for every closed surface and every charge distribution. But it gives one number, the flux, and the field has a size and a direction at every point. One number cannot fix a field in general. It can when the charge has enough symmetry. Then the symmetry tells us the direction of the field and the surfaces on which its size is constant, and Gauss's law gives the size. This section answers the question of the chapter in this way.

## What symmetry tells us

Take a ball with a charge spread through it so that all directions from the centre look the same. The charge per volume may change with the distance from the centre, but not with the direction. We say that the charge has [spherical symmetry]{.idx key="symmetry!spherical"}. What can the field at a point $P$ outside look like? @fig:gau-symmetry (a) gives the argument. Suppose the field at $P$ had a part across the line from the centre $O$ to $P$. Turn the whole picture by half a turn about the line $OP$. The charge looks the same as before, so the field must be the same as before. But the turn has moved the part across $OP$ to the other side. So that part is zero, and the field at $P$ points along $OP$, straight away from the centre or straight toward it. A turn about the centre also leaves the charge the same, so the size of the field can depend only on the distance $r = OP$.

::: figure fig:gau-symmetry {fig=e1-03-symmetry width=1}
Two symmetry arguments. (a) A sphere of charge. A field at $P$ with a part across the radius (grey, dashed) would point the other way after a half turn about the line $OP$, which does not change the charge. So the field lies along $OP$ (accent). (b) A long straight line of charge. A field at $P$ with a part along the line would change that part under a reflection in the plane through $P$ across the line, which does not change the charge. So the field points straight away from the line.
:::

A long straight line of charge, with the same charge $\lambda$ on each metre, has two other symmetries, @fig:gau-symmetry (b). A reflection in a plane across the line leaves the charge the same, so the field has no part along the line. A reflection in the plane that contains the line and $P$ leaves the charge the same, so the field has no part round the line. A turn about the line leaves the charge the same, so the size of the field depends only on the distance $r$ from the line. A large flat plane with the same charge on each square metre has the symmetries of the plane. Its field points straight away from the plane, with a size that can depend only on the distance from it.

These three symmetries go with three surfaces. A **Gaussian surface** is a closed surface that we choose to apply Gauss's law. It is not a real object; it is a surface in our mind, and it can pass through matter or empty space. We choose it so that on each part of it the field is either along the normal with a constant size, or along the surface. Then the flux integral is a product. @fig:gau-gauss-surfaces shows the three surfaces.

::: figure fig:gau-gauss-surfaces {fig=e1-03-gauss-surfaces width=1}
The three Gaussian surfaces. (a) For spherical symmetry, a sphere: the field is along the normal and has the same size everywhere on it. (b) For a long line, a cylinder of radius $r$ and length $L$: the field is along the normal on the side, and along the two end faces, which have no flux. (c) For a large plane, a short cylinder across it, a pillbox: the field is along the normal on the two end faces, and along the side.
:::

## The shell and the ball

::: derivation der:gau-shell (The field of a charged shell)
A thin [spherical shell]{.idx key="shell!spherical"} of radius $R$ carries the charge $Q$, spread evenly. By symmetry the field is radial, $\mathbf{E} = E(r)\,\hat{\mathbf{r}}$. Take as Gaussian surface a sphere of radius $r$ with the same centre. On it $\mathbf{E}\cdot\hat{\mathbf{n}} = E(r)$ is constant, so the flux is $E(r)\,4\pi r^2$. Outside the shell, $r > R$, the sphere encloses all of $Q$:
$$ E(r)\,4\pi r^2 = \frac{Q}{\varepsilon_0} , \qquad E(r) = \frac{Q}{4\pi\varepsilon_0 r^2} . $$
Inside, $r < R$, the sphere encloses no charge, so $E(r)\,4\pi r^2 = 0$ and $E(r) = 0$.
:::

::: lean der:gau-shell
Lean checks, for $\varepsilon_0 \ne 0$, the step from Gauss's law to the field in this derivation and in two more. For the shell and $r \ne 0$, from $E(r)\,4\pi r^2 = Q/\varepsilon_0$ it shows $E(r) = Q/(4\pi\varepsilon_0r^2)$, and from $E(r)\,4\pi r^2 = 0$ it shows $E(r) = 0$. In @der:gau-line, for $r \ne 0$ and $L \ne 0$, from $E\,2\pi rL = \lambda L/\varepsilon_0$ it shows @eq:gau-line. In @der:gau-plane, for $A \ne 0$, from $2EA = \sigma A/\varepsilon_0$ it shows @eq:gau-plane. The fluxes through the Gaussian surfaces come from the symmetry, and they are assumptions in Lean.
:::

This is the answer to the question of the chapter. Outside, the shell has the field of a point charge $Q$ at its centre, because the flux through a sphere is fixed by the enclosed charge, and the symmetry spreads it evenly over the sphere. A point charge at the centre gives the same flux with the same symmetry, so it gives the same field. Inside, the field is zero everywhere, not only at the centre. This is the result that the test of Cavendish in Chapter 1 and the test of @xp:gau-williams rely on.

A ball with charge spread through its volume is a set of nested shells. Outside, every shell acts as a point charge at the centre, so the whole ball does too. Inside, at the radius $r$, the shells outside $r$ give no field, and the shells inside $r$ act as a point charge equal to the charge inside $r$. @fig:gau-ball-enclosed shows this for a uniform ball.

::: figure fig:gau-ball-enclosed {fig=e1-03-ball-enclosed width=1 interactive=gauss-ball-radius}
(a) A Gaussian sphere of radius $r$ inside a uniform ball of radius $R$, seen as a cut. It encloses only the darker inner ball. (b) Against $r/R$: the enclosed charge grows as $(r/R)^3$, the area of the sphere as $(r/R)^2$, and the field, their ratio, as $r/R$. On the site a slider moves the Gaussian sphere through the ball.
:::

::: example ex:gau-ball (A uniformly charged ball)
A plastic ball of radius $R = \qty{0.050}{m}$ carries the charge $Q = \qty{20}{nC}$, spread evenly through its volume. Find the field at $r = \qty{0.020}{m}$ from the centre, at the surface and at $\qty{0.10}{m}$ from the centre.

*Estimate.* At the surface the field is that of a point charge at $\qty{5}{cm}$, about $10^{10} \times 2 \times 10^{-8}/0.0025 = 8 \times 10^4$ in N/C.

*Solution.* The charge inside a sphere of radius $r$ within the ball is $Q r^3/R^3$, so Gauss's law with this sphere gives $E\,4\pi r^2 = Q r^3/(\varepsilon_0 R^3)$. At $r = \qty{0.020}{m}$,
$$ E = \frac{Q r}{4\pi\varepsilon_0 R^3} = \qty{2.88e4}{N/C} . $$ {#eq:gau-ball-inside}
At the surface, where $r$ is equal to $R$, both forms give
$$ E = \frac{Q}{4\pi\varepsilon_0 R^2} = \qty{7.19e4}{N/C} . $$
Outside, at $r = \qty{0.10}{m}$,
$$ E = \frac{Q}{4\pi\varepsilon_0 r^2} = \qty{1.80e4}{N/C} . $$

*Check.* At two fifths of the radius, the inside field is $2/5$ of the surface value, $0.4 \times 71900 = 28760$ in N/C. At twice the radius, the outside field is a quarter of it. The field is continuous at the surface, as it must be for a charge spread through a volume.
:::

@fig:gau-ball-field compares the uniform ball with a thin shell of the same charge and radius. Outside they are the same. Inside, the field of the ball grows in a straight line from zero at the centre, and the field of the shell is zero. The dots come from a sum over 4169 point charges on a cubic lattice that fills the ball, with Coulomb's law only. They agree with Gauss's law to better than one percent.

::: figure fig:gau-ball-field {fig=e1-03-ball-field width=0.9}
The field of a uniform ball (accent) and of a thin shell (dashed) with the same charge $Q$ and radius $R$, against $r/R$. Outside, both are $kQ/r^2$. The dots are sums of Coulomb fields over 4169 point charges that fill the ball.
:::

The charge need not be uniform. If the density depends only on $r$, the symmetry is the same and only the enclosed charge changes. For $\rho = \rho_0 r/R$ the charge inside $r$ grows as $r^4$, so the field inside grows as $r^2$, @fig:gau-ball-slab (a). Outside it is again $kQ/r^2$. @exr:gau-rho-r asks you to derive it.

## Gravity has the same law

Newton's law of gravitation has the same form as Coulomb's law: a force that falls as $1/r^2$, along the line between two bodies. Only the sign differs, because masses attract. So the [gravitational field]{.idx key="gravitational field!Gauss's law for"} $\mathbf{g}$ obeys its own Gauss's law,
$$ \oint_S \mathbf{g}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = -4\pi G M_\text{enc} , $$ {#eq:gau-gravity}
where $M_\text{enc}$ is the mass inside $S$, and the minus sign says that the field points inward. Everything that we derived for the shell and the ball holds for gravity. Outside a planet with spherical symmetry, the planet acts as a point mass at its centre. This is the theorem that Newton proved with geometry, and that lets M1 treat the Earth as a point. Inside, only the mass at smaller radius pulls.

@fig:gau-earth-g uses this to find $g$ inside the Earth. For a uniform Earth, $g$ would fall in a straight line to zero at the centre. The real Earth has a dense core. A simple model has a core of radius $\qty{3480}{km}$ and mass $\qty{1.94e24}{kg}$, and a uniform mantle. On the way down, its $g$ falls to about $\qty{9.3}{m/s^2}$ in the middle of the mantle, and then grows to about $\qty{10.7}{m/s^2}$ at the top of the core, more than at the surface. Only below that does it fall to zero. Seismic models of the Earth, in which the mantle is denser at depth, also give the largest $g$ at the top of the core.

::: figure fig:gau-earth-g {fig=e1-03-earth-g width=0.9}
The field of gravity against the distance from the centre of the Earth, from Gauss's law for gravity. Dashed: a uniform Earth. Accent: an Earth with a dense core (radius $\qty{3480}{km}$, mass $\qty{1.94e24}{kg}$) and a uniform mantle. Outside, both give $GM/r^2$.
:::

## A line and a cylinder

::: derivation der:gau-line (The field of a long line of charge)
A long straight line carries the charge $\lambda$ per length. By symmetry the field points straight away from the line and its size depends only on the distance $r$. Take as Gaussian surface a cylinder of radius $r$ and length $L$ round the line, @fig:gau-gauss-surfaces (b). On the side the field is along the normal and constant, so the side has the flux $E\cdot 2\pi r L$. On the two end faces the field lies along the face, so they have no flux. The cylinder encloses the charge $\lambda L$:
$$ E\,2\pi r L = \frac{\lambda L}{\varepsilon_0} , \qquad E = \frac{\lambda}{2\pi\varepsilon_0 r} . $$ {#eq:gau-line}
:::

The field of a line falls as $1/r$, more slowly than the field of a point. Since $k = 1/(4\pi\varepsilon_0)$, the result is $2k\lambda/r$, the same as @eq:efl-line, which took a long integral in Chapter 2. The length $L$ cancels, as it must, since we chose it. The same argument works for any charge with [cylindrical symmetry]{.idx key="symmetry!cylindrical"}: a charged tube, or a long cylinder with charge through its volume. Outside, each acts as a line with the same charge per length. Inside a thin charged tube the field is zero, as inside a shell.

::: example ex:gau-coax (The field in a coaxial cable)
A [coaxial cable]{.idx} has an inner wire of radius $a = \qty{1.0}{mm}$ and an outer metal tube of radius $b = \qty{3.5}{mm}$. The wire carries $\lambda = \qty{5.0}{nC/m}$, and the tube carries $-\lambda$. Find the field between the conductors at $r = \qty{2.0}{mm}$ and at the surface of the wire, and the field outside the cable.

*Estimate.* A charge of $\qty{5}{nC}$ on each metre, seen from $\qty{2}{mm}$: $2 \times 10^{10} \times 5 \times 10^{-9}/0.002 = 5 \times 10^4$ in N/C.

*Solution.* A Gaussian cylinder of radius $a < r < b$ encloses only the wire, @fig:gau-coax (a). By @eq:gau-line,
$$ E = \frac{\lambda}{2\pi\varepsilon_0 r} = \qty{4.49e4}{N/C} . $$
At the surface of the wire, $r = \qty{1.0}{mm}$, the field is twice as large:
$$ E = \frac{\lambda}{2\pi\varepsilon_0 r} = \qty{8.99e4}{N/C} . $$
A Gaussian cylinder outside the tube encloses $\lambda - \lambda = 0$. The symmetry says that the field there is radial and the same all round, so $E\,2\pi r L = 0$, and $E = 0$.

*Check.* The field is largest at the wire, which is where a cable breaks down first when the voltage is too high. Outside, the cable has no field, so it does not disturb the cables next to it. This is one reason to use coaxial cables for signals.
:::

::: figure fig:gau-coax {fig=e1-03-coax width=1}
A coaxial cable with $a = \qty{1}{mm}$, $b = \qty{3.5}{mm}$ and $\lambda = \qty{5}{nC/m}$. (a) The end view, with a Gaussian cylinder $S_1$ between the conductors and $S_2$ outside. The arrows have lengths in proportion to $E$. (b) The field against $r$: zero in the wire, $\lambda/(2\pi\varepsilon_0 r)$ between the conductors, and zero outside.
:::

## A plane and a slab

::: derivation der:gau-plane (The field of a large plane of charge)
A large flat plane carries the charge $\sigma$ per area. By symmetry the field points straight away from the plane on both sides, with the same size at the same distance. Take as Gaussian surface a [pillbox]{.idx}, a short cylinder with end faces of area $A$ on the two sides of the plane, @fig:gau-gauss-surfaces (c). On each end face the field is along the outward normal, so each has the flux $EA$. On the side the field lies along the surface. The pillbox encloses the charge $\sigma A$:
$$ 2EA = \frac{\sigma A}{\varepsilon_0} , \qquad E = \frac{\sigma}{2\varepsilon_0} . $$ {#eq:gau-plane}
:::

This is @eq:efl-plane of Chapter 2, found here in two lines. The field of a plane does not fall at all with the distance. That seems strange, but the line picture explains it: the lines leave the plane parallel to each other, and they do not spread. Across the plane the field jumps by $\sigma/\varepsilon_0$, from $\sigma/(2\varepsilon_0)$ on one side to the same size in the other direction. No real plane is infinite. @fig:gau-plane-disc compares the plane with a disc of radius $R$. Close to the disc, at distances small compared with $R$, the disc acts as a plane. Far away it acts as a point charge.

::: figure fig:gau-plane-disc {fig=e1-03-plane-disc width=0.9}
The field on the axis of a uniform disc of radius $R$ (accent), and the field of an infinite plane with the same charge per area (dashed), against the height $z/R$. The program checks the disc formula against a sum over 4000 rings.
:::

A [slab]{.idx key="slab of charge"} of thickness $d$ with the charge density $\rho$ through its volume has the same symmetry. A pillbox that is centred on the middle plane and reaches out to the height $z$ encloses $\rho\cdot 2zA$ when $|z| < d/2$, and $\rho dA$ when the pillbox reaches past the slab. So the field grows in a straight line, $E = \rho z/\varepsilon_0$, inside, and is the constant $\rho d/(2\varepsilon_0)$ outside, @fig:gau-ball-slab (b).

::: figure fig:gau-ball-slab {fig=e1-03-ball-slab width=1}
(a) The field of a ball whose charge density grows as $\rho \propto r$: it grows as $r^2$ inside, and is $kQ/r^2$ outside. A uniform ball (dashed) is drawn for comparison. (b) The field of a thick slab of uniform density: it grows in a straight line across the slab and is constant outside.
:::

## The charge of the Earth

The plane field has a large example under our feet. In [fair weather]{.idx key="fair-weather field"}, far from storms, there is a field of about $\qty{130}{V/m}$ near the ground, and it points down. The volt per metre is the unit that weather scientists use; Chapter 4 shows that it is the same as the newton per coulomb. The best record of it over the oceans comes from the research ship Carnegie, which measured it on its cruises until 1929. @fig:gau-carnegie shows the mean field of each hour of the day from these measurements, as [Harrison]{.idx key="Harrison, R. Giles"} analysed them again in 2013 [@harrison2013]. The field is largest at about 19 hours universal time, at every place on the oceans at the same moment. This daily curve, the [Carnegie curve]{.idx}, follows the thunderstorms of the whole world, which are most active in the afternoon over the Americas. The storms charge the Earth, and the fair-weather air slowly lets the charge leak back.

::: figure fig:gau-carnegie {fig=e1-03-carnegie width=0.9}
The fair-weather field over the oceans against universal time, from the cruise of the Carnegie in 1928 and 1929 [@harrison2013]. Dots: the mean of each hour. Curve: the annual fit. Band: the range of the fits for the seasons. The right scale gives the size of the charge per area on the sea, $\sigma = \varepsilon_0 E$.
:::

Close to the ground the Earth is nearly a plane. But unlike the plane of @eq:gau-plane, the Earth is a conductor with no field inside, so all the flux is in the air above the ground. A pillbox at the surface then gives $EA = \sigma A/\varepsilon_0$, or $\sigma = \varepsilon_0 E$. Later in this chapter we derive this rule for every conductor. The field points down, so the charge of the ground is negative.

::: estimate est:gau-earth-charge (The charge of the Earth)
Take the mean of the Carnegie curve, $E = \qty{132}{V/m}$, as the field everywhere on a spherical Earth of radius $R = \const[3]{R_E_mean}$. A sphere a little above the ground encloses the charge of the Earth, and the field on it points inward, so Gauss's law gives the size of the charge:
$$ Q = 4\pi\varepsilon_0 R^2 E = \qty{6e5}{C} . $$
The charge per area is
$$ \sigma = \varepsilon_0 E = \qty{1.2e-9}{C/m^2} , $$
about $7 \times 10^9$ extra electrons on each square metre of ground.
:::

Half a million coulombs sounds large, but it is spread over the whole Earth, and the field that it makes at the ground is far below the field of $\qty{3e6}{N/C}$ at which air breaks down. The charge of the air above balances it, so that the Earth and the air together are neutral. The field falls with height, and at a few tens of kilometres it is nearly zero.

## Where symmetry fails

Gauss's law holds for every surface, but it gives the field only when the symmetry fixes the direction of $\mathbf{E}$ and makes its size constant on the surface. A finite rod of charge has neither. @fig:gau-symmetry-fails shows the field on a cylinder round a rod, summed from Coulomb's law. Near the middle of a long rod the field is close to that of an infinite line. Near the ends it tilts and weakens, and beyond the ends it points partly along the rod. The flux through the cylinder is still $q_\text{enc}/\varepsilon_0$, but we cannot pull $E$ out of the integral, so the law does not give $E$ by itself.

::: figure fig:gau-symmetry-fails {fig=e1-03-symmetry-fails width=1}
A rod of length $2h$ with charge $\lambda$ per length. (a) The field on a cylinder round the rod, from a sum over 2000 short pieces: it is radial near the middle and tilts near the ends. (b) The radial part of the field on the cylinder, as a fraction of the value $2k\lambda/r$ for an infinite line, against $z/h$, for two radii $r$ of the cylinder. For the thin cylinder it is within one percent of the line value near the middle, and only half of it at the ends.
:::

So the method of this section works for exactly three cases: spherical, cylindrical and planar symmetry, and their combinations, as a set of nested shells or a plane next to a slab. For any other shape we must add Coulomb fields, as in Chapter 2, or solve the equations of Chapter 4 on a computer. A cube of charge has a high symmetry, but not enough: no closed surface has a constant field on it.

::: check chk:gau-symmetry
1. A thin shell of radius $R$ carries the charge $Q$. What is the field at $R/2$ from the centre? What is it at $2R$?
2. Why does the field of a long line fall as $1/r$, and the field of a large plane not at all?
3. Can you use Gauss's law to find the field at the centre of one face of a uniformly charged cube? Why or why not?
4. Inside the Earth, where would a uniform Earth and the real Earth differ most in $g$?
:::
