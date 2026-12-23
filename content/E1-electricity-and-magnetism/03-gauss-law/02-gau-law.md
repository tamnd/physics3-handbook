---
title: Gauss's law
---

In @fig:gau-predict you counted the lines that leave each curve minus the lines that enter it. We now do the same with the field itself, and compute the flux of a point charge through a closed surface. First the surface is a sphere with the charge at its centre. Then the surface has any shape, the charge sits anywhere inside it or outside it, and there are many charges. At each step the answer stays simple.

## A charge at the centre of a sphere

::: derivation der:gau-sphere-flux (The flux of a point charge through a sphere)
A point charge $q$ sits at the centre of a sphere of radius $r$. By Coulomb's law (Chapter 1) its field at each point of the sphere is
$$ \mathbf{E} = \frac{q}{4\pi\varepsilon_0 r^2}\,\hat{\mathbf{r}} . $$
The outward normal of the sphere is $\hat{\mathbf{n}} = \hat{\mathbf{r}}$, so $\mathbf{E}\cdot\hat{\mathbf{n}} = q/(4\pi\varepsilon_0 r^2)$ at every point of the sphere. This value is the same at every point, so it comes out of the integral, and the integral of $\mathrm{d}A$ over the sphere is its area $4\pi r^2$:
$$ \Phi_E = \oint_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \frac{q}{4\pi\varepsilon_0 r^2}\,4\pi r^2 = \frac{q}{\varepsilon_0} . $$ {#eq:gau-sphere-flux}
:::

::: lean der:gau-sphere-flux
Lean checks the last step of this derivation for $\varepsilon_0 \ne 0$ and $r \ne 0$: $q/(4\pi\varepsilon_0r^2)$ times $4\pi r^2$ is $q/\varepsilon_0$, as in @eq:gau-sphere-flux. The field from Coulomb's law and the integral over the sphere are not in Lean.
:::

The radius has gone. @fig:gau-sphere-flux shows why. On a sphere twice as large the field is four times weaker, but the area is four times larger, and the product stays the same. In the line picture, all the lines that leave the charge cross each sphere once, and no line begins or ends between two spheres. This works only because the field falls as $1/r^2$ and the area grows as $r^2$. With a force law $1/r^{2+\epsilon}$ the flux would change with $r$.

::: figure fig:gau-sphere-flux {fig=e1-03-sphere-flux width=1}
(a) A point charge $q$ at the centre of two spheres of radii $r$ and $2r$, seen as a cut. On the larger sphere the field is a quarter as large. (b) Against the radius: the field falls as $1/r^2$, the area grows as $r^2$, and the flux, their product, stays at $q/\varepsilon_0$. Each quantity is a fraction of its value at $r_0$.
:::

## Solid angle

To go from a sphere to any surface we need a way to measure how large a surface looks from a point. In the plane, an arc of length $s$ on a circle of radius $r$ is seen from the centre under the angle $s/r$, in radians. A full circle is $2\pi$. The same idea in space gives the solid angle.

::: definition def:gau-solid-angle (Solid angle)
A small patch of area $\mathrm{d}A$ at the distance $r$ from a point $P$, with its normal at the angle $\alpha$ to the line from $P$, is seen from $P$ under the **solid angle**
$$ \mathrm{d}\Omega = \frac{\mathrm{d}A\cos\alpha}{r^2} . $$ {#eq:gau-solid-angle}
It is the area that the cone from $P$ through the edge of the patch cuts out of the sphere of radius 1 round $P$. Its unit is the [steradian]{.idx}, $\mathrm{sr}$, a pure number. The whole sphere round $P$ is seen under $\Omega = 4\pi$.
:::

@fig:gau-solid-angle shows the cone. Its cut with the sphere of radius $r$ has the area $r^2\,\mathrm{d}\Omega$, because areas grow as the square of the distance. A patch $\mathrm{d}A$ that is tilted by $\alpha$ has a larger area, $r^2\,\mathrm{d}\Omega/\cos\alpha$, for the same cone. So $\mathrm{d}A\cos\alpha$ is the part of the patch that faces $P$, and the solid angle does not depend on the tilt or on the distance, only on the cone. Math 3.0 treats the solid angle as an area on the unit sphere (math3:N2, Chapter 14).

::: figure fig:gau-solid-angle {fig=e1-03-solid-angle width=0.9}
A thin cone from a charge $q$, seen as a cut. It cuts the solid angle $\mathrm{d}\Omega$ out of the sphere of radius 1 and the area $r^2\,\mathrm{d}\Omega$ out of the sphere of radius $r$. It also cuts the area $\mathrm{d}A$ out of a patch whose normal $\hat{\mathbf{n}}$ makes the angle $\alpha$ with $\hat{\mathbf{r}}$.
:::

## A charge inside any closed surface

::: derivation der:gau-any-surface (The flux through any closed surface round a charge)
A point charge $q$ sits at the origin inside a closed surface $S$ of any shape. On a patch $\mathrm{d}A$ of $S$ at the distance $r$, with its normal at the angle $\alpha$ to $\hat{\mathbf{r}}$, the field of the charge gives the flux
$$ \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \frac{q}{4\pi\varepsilon_0 r^2}\cos\alpha\,\mathrm{d}A = \frac{q}{4\pi\varepsilon_0}\,\mathrm{d}\Omega , $$
by @eq:gau-solid-angle. The distance and the tilt have gone: the flux through a patch depends only on the solid angle under which the charge sees it. Now add the patches. Each ray from the charge leaves $S$ at least once. If $S$ is folded, a ray may cross it three times: out, in and out. At the crossing where it goes in, $\cos\alpha < 0$, and the patch gives $-\mathrm{d}\Omega$. So the three crossings give $\mathrm{d}\Omega - \mathrm{d}\Omega + \mathrm{d}\Omega = \mathrm{d}\Omega$, the same as one crossing. Every cone round the charge counts once, and all the cones together fill the solid angle $4\pi$:
$$ \Phi_E = \frac{q}{4\pi\varepsilon_0}\oint_S \mathrm{d}\Omega = \frac{q}{4\pi\varepsilon_0}\,4\pi = \frac{q}{\varepsilon_0} . $$
:::

## A charge outside

Now put the charge outside the closed surface. Each ray from the charge that meets the surface crosses it an even number of times: it goes in, and it must come out again. @fig:gau-charge-outside shows one thin cone. Where it enters, the patch $\mathrm{d}A_1$ gives $-q\,\mathrm{d}\Omega/(4\pi\varepsilon_0)$. Where it leaves, the patch $\mathrm{d}A_2$ is farther away and larger, but it is seen under the same solid angle, and gives $+q\,\mathrm{d}\Omega/(4\pi\varepsilon_0)$. The two cancel. So a charge outside a closed surface gives it a net flux of zero.

::: figure fig:gau-charge-outside {fig=e1-03-charge-outside width=0.9}
A point charge outside a closed surface, seen as a cut. Each field line that enters the surface leaves it again. A thin cone from the charge enters through $\mathrm{d}A_1$ and leaves through $\mathrm{d}A_2$. The patches have different areas and different fields, but they are seen under the same solid angle, so their fluxes are equal and opposite.
:::

This does not say that the field of the outside charge is zero on the surface. It is not. It says that the field adds as much flux on one part of the surface as it takes away on another part.

## Many charges

Many charges $q_1, q_2, \ldots$ make the field $\mathbf{E} = \mathbf{E}_1 + \mathbf{E}_2 + \cdots$, by superposition (Chapter 2). The flux is an integral of $\mathbf{E}\cdot\hat{\mathbf{n}}$, so it is the sum of the fluxes of the separate fields. Each charge inside adds $q_i/\varepsilon_0$, and each charge outside adds zero. A charge spread through a volume is a limit of many small point charges, so the same holds for it. We have derived the law of this chapter.

::: law law:gau-gauss (Gauss's law) {evidence=xp:gau-williams lean="none: an empirical law; the evidence is the test of Williams, Faller and Hill and the tests of the inverse square law"}
The electric flux through any closed surface $S$ equals the charge enclosed by $S$ divided by $\varepsilon_0$:
$$ \oint_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \frac{q_\text{enc}}{\varepsilon_0} . $$ {#eq:gau-law}
Here $\mathbf{E}$ is the total field at each point of $S$, from all charges, inside and outside, and $q_\text{enc}$ is the sum of the charges inside $S$, with their signs.
:::

This is **Gauss's law**, named after Carl Friedrich Gauss, who used it in his work on gravity and on electric and magnetic forces in the first half of the nineteenth century. Read it carefully. The left side contains the total field, also the field of charges outside. Those charges change the field on the surface, but not the net flux. The right side contains only the charges inside. A charge on the surface itself is a limit case that we avoid: we always choose surfaces that do not pass through a point charge.

@fig:gau-lines-count shows the law with the field lines of two charges, $+2q$ and $-q$. The figure draws 8 lines for each unit $q$ of charge, so 16 lines leave $+2q$. Eight of them end on $-q$, and eight go far away. For each closed curve, count the lines that go out and the lines that come in. Out minus in is 8 times the enclosed charge in units of $q$, whatever the shape of the curve. The program `sims/E1/fieldlines` traces the same lines and counts them: out minus in is 16, $-8$, 8 and 0 for the curves $S_1$ to $S_4$ of @fig:gau-lines-count. Now go back to @fig:gau-predict, which draws 16 lines for its charge $+q$: the number of lines for each unit of charge is a choice, and it must stay the same within one figure. The circle $S_1$ and the wavy curve $S_2$ enclose the same charge, so both have the same net count: all 16 lines go out. The wavy shape does not change it. The curve $S_3$ encloses no charge. Each line that enters it leaves it again, so its net count is zero.

::: figure fig:gau-lines-count {fig=e1-03-lines-count width=1 interactive=gauss-curve}
The computed field lines of $+2q$ and $-q$, with 8 lines for each unit of charge. For each closed curve the label gives the lines out, minus the lines in, and the net. $S_1$ encloses $+2q$, $S_2$ encloses $-q$, $S_3$ encloses both, and $S_4$ encloses no charge. On the site you can drag the points of a curve: the net count changes only when a charge crosses the curve.
:::

::: example ex:gau-cube-charge (A charge in a cube)
A charge $q = \qty{1.0}{nC}$ sits at the centre of a cube, @fig:gau-cube-charge (a). Find the flux through one face. Then move the charge to a corner of the cube, (b), and find the flux through each face.

*Estimate.* The total flux is $q/\varepsilon_0$, about $10^{-9} \times 10^{11} = 100$ in $\mathrm{N\,m^2/C}$, and one face gets about one sixth of it.

*Solution.* The total flux through the cube is
$$ \Phi_E = \frac{q}{\varepsilon_0} = \qty{113}{N m^2/C} . $$
With the charge at the centre, the six faces are all alike as seen from the charge, so each gets one sixth:
$$ \Phi_E = \frac{q}{6\varepsilon_0} = \qty{18.8}{N m^2/C} . $$
With the charge at a corner, the integrals are hard, but a symmetry argument is easy. Put eight equal cubes round the corner. Together they make one large cube with the charge at its centre. Each face of the large cube gets $q/(6\varepsilon_0)$, and it is made of four small faces that the charge sees in the same way. Each of the three far faces of the first small cube is one of them, so
$$ \Phi_E = \frac{q}{24\varepsilon_0} = \qty{4.71}{N m^2/C} . $$
On the three faces that meet at the corner, the field runs along the face, and the flux is zero. Here the surface of the small cube passes through the charge, the limit case that Gauss's law avoids. So we find the flux of each face from the large cube, not from the law for the small cube.

*Check.* The three far faces give $3 \times 4.71 = 14.1$ in $\mathrm{N\,m^2/C}$, one eighth of $q/\varepsilon_0$. The charge at the corner is shared by eight cubes, and each holds one eighth of the solid angle round it. The program `sims/E1/fieldlines` integrates the field over each face and finds the same fractions of $q/\varepsilon_0$. Each face gets 1/6 with the charge at the centre, and each far face gets 1/24 with the charge at a corner.
:::

::: figure fig:gau-cube-charge {fig=e1-03-cube-charge width=1}
(a) A charge $q$ at the centre of a cube: each face has the flux $q/(6\varepsilon_0)$. (b) The charge at a corner: each of the three far faces has $q/(24\varepsilon_0)$, and the three near faces have 0. The program of the figure checks both values with a numerical sum over each face.
:::

## How well is the law tested?

Gauss's law rests on the exponent 2 in Coulomb's law. The cancellation of @fig:gau-sphere-flux needs it, and so does the cancellation for a charge outside. So a test of Gauss's law is a test of the [inverse square law]{.idx}. The most sensitive test uses a consequence that @sec:gau-symmetry derives for a charged spherical shell and @sec:gau-conductors for any closed conductor: there is no field inside. @fig:gau-shell-test shows what a small change of the exponent would do. The pushes of the near and the far parts of the shell no longer cancel, and a field appears inside.

::: figure fig:gau-shell-test {fig=e1-03-shell-test width=0.9}
The field inside a positively charged spherical shell along a diameter, for a force law $1/r^{2+\epsilon}$, summed over 20000 rings of the shell. For $\epsilon = 0$ the field is zero everywhere inside. For $\epsilon = +0.05$ it points toward the centre, and for $\epsilon = -0.05$ it points away. A real test looks for a field far smaller than this.
:::

::: experiment xp:gau-williams (The test of Williams, Faller and Hill)
In 1971 [Williams]{.idx key="Williams, E. R."}, [Faller]{.idx key="Faller, J. E."} and [Hill]{.idx key="Hill, H. A."} built five nested metal shells, each in the shape of an icosahedron [@williams1971]. They put a voltage of radio frequency, $\qty{4}{MHz}$, between the two outer shells. With an exact inverse square law, the charge that this voltage moves onto the outer shells makes no field inside, and no voltage appears between the inner shells. They measured the voltage between two inner shells with a lock-in detector, and sent the reading out by optical fibre, so that no wire could carry a field in. They found nothing. As a change of the exponent in $1/r^{2+\epsilon}$, their result is $\epsilon = (2.7 \pm 3.1) \times 10^{-16}$, which is zero within its uncertainty.
:::

Chapter 1 told the history of these tests, from the first test of [Cavendish]{.idx key="Cavendish, Henry"} in about 1773. The result of Williams, Faller and Hill means that Gauss's law holds to better than one part in $10^{15}$ at the scale of a laboratory. Gauss's law is more than a restatement of Coulomb's law. It also holds for charges that move, when Coulomb's law does not. Chapter 12 makes it the first of [Maxwell's equations]{.idx}.

::: check chk:gau-law
1. A closed surface encloses the charges $\qty{3.0}{nC}$ and $\qty{-5.0}{nC}$, and a charge of $\qty{4.0}{nC}$ sits outside it. What is the flux through the surface?
2. The flux through a closed surface is zero. Is the field on the surface zero? Give an example.
3. A point charge sits at the centre of a cube. You replace the cube by a sphere that passes through its corners. Does the flux change?
4. Why would Gauss's law fail if the force fell as $1/r^3$?
:::
