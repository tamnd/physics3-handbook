---
title: Gauss's law in two forms
---

E1 gave Gauss's law as a fact about the electric field: the flux out of a closed surface is the charge inside, divided by $\varepsilon_0$. In this section the law comes out of the divergence theorem and the field of one point charge. Then the theorem turns the law into a statement about each point of space, and back again. The same steps work for gravity, and for each law of this chapter.

## Any surface about a charge

A point charge $q$ at the origin has the field
$$ \mathbf{E} = \frac{q}{4\pi\varepsilon_0}\,\frac{\hat{\mathbf{r}}}{r^2} . $$ {#eq:ith-point-field}
On a sphere of radius $R$ about the charge, the field points along the outward normal and has the same size $q/(4\pi\varepsilon_0 R^2)$ at each point. The area of the sphere is $4\pi R^2$, so the flux out of the sphere is $q/\varepsilon_0$, whatever the radius. The field falls as $1/R^2$ and the area grows as $R^2$, and the two cancel.

Now take any closed surface $S$ about the charge, as the cube B of @fig:ith-predict. Draw a small sphere about the charge, inside $S$, and look at the region between the two surfaces. The field is smooth there, because the charge is not in the region. The field of a point charge has zero divergence at each point other than the charge, as @sec:ith-gauss-theorem found for $\hat{\mathbf{r}}/r^2$. So the divergence theorem, applied to the region between, says that the total flux out of the region is zero. The boundary has two pieces: $S$, with its normal pointing out, and the small sphere, with the normal of the region pointing in toward the charge. The flux out of $S$ is therefore equal to the flux out of the small sphere, $q/\varepsilon_0$.

So each closed surface about the charge has the flux $q/\varepsilon_0$. In @fig:ith-predict, the sphere A and the cube B have the same flux, though the corners of the cube are far from the charge. Far from the charge the field is weak. But the far parts of the cube are tilted to the field, and the larger area there makes up for the weaker field and the tilt. Each part of the cube is seen from the charge under the same cone as the part of the sphere that it hides, so it carries the same flux.

@fig:ith-any-surface shows why the shape does not matter in another way. From the charge, draw a thin cone of solid angle $\mathrm{d}\Omega$. It cuts the surface $S$ in a small patch of area $\mathrm{d}A$ at the distance $r$, tilted by the angle $\alpha$ between its normal and $\hat{\mathbf{r}}$. The solid angle of the patch is
$$ \mathrm{d}\Omega = \frac{\cos\alpha\,\mathrm{d}A}{r^2} , $$ {#eq:ith-solid-angle}
and the flux of the field through the patch is $E \cos\alpha\,\mathrm{d}A = (q/4\pi\varepsilon_0)\,\mathrm{d}\Omega$. The distance and the tilt drop out: each cone carries the same flux to the surface, wherever the surface cuts it. The cones about the charge fill a solid angle of $4\pi$, so the total is $q/\varepsilon_0$. E1 gives the same argument in @sec:gau-law.

::: figure fig:ith-any-surface {fig=f3-08-any-surface width=0.8 interactive=any-surface}
A cut through a closed surface of an odd shape about a point charge $q$, with a thin cone from the charge (accent) that meets the surface in a patch. The patch is tilted by $\alpha$ to the radial direction and is at the distance $r$. Its flux is $(q/4\pi\varepsilon_0)\,\mathrm{d}\Omega$ for each place of the cone. The moving version lets you drag the points of the surface and turn the cone: the flux through the patch and the total flux, $q/\varepsilon_0$, stay the same.
:::

## A charge outside

If the charge is outside the closed surface, the field is smooth at each point inside, and its divergence is zero there. The divergence theorem then gives zero flux out of the surface. In the language of the cones, each cone from the charge that meets the surface meets it an even number of times, half of them going in and half going out. For the surface of @fig:ith-charge-outside it is twice, once going in and once going out. The two patches carry the same flux with opposite signs. So the potato C of @fig:ith-predict has zero flux, even though field lines cross it.

::: figure fig:ith-charge-outside {fig=f3-08-charge-outside width=0.8}
A closed surface with a point charge outside it. Each cone from the charge that meets this surface meets it twice: in a near patch where the field goes in (negative flux) and in a far patch where it comes out (positive flux, accent). The far patch is larger and the field there is weaker, and the two fluxes cancel.
:::

Many charges add their fields, so they add their fluxes. A charge inside $S$ adds its charge over $\varepsilon_0$, and a charge outside adds zero. So for any closed surface $S$,
$$ \oint_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \frac{Q_\text{enc}}{\varepsilon_0} , $$ {#eq:ith-gauss-integral}
with $Q_\text{enc}$ the charge inside $S$. This is the law as E1 states it in @eq:gau-law. It speaks of a surface of any size and of the total charge inside it. A law of this kind is the **integral form of a law**: it ties an integral over a surface, or around a loop, to an amount inside it.

## From the surface to the point

Now let the charge be spread through space with the charge per unit volume $\rho_q$. We write $\rho_q$ for the charge density, so that $\rho$ stays the mass per unit volume, as in the rest of this book. The charge inside $S$ is the integral of $\rho_q$ over the region $V$ inside, and the divergence theorem turns the left side of @eq:ith-gauss-integral into an integral over the same region:
$$ \int_V \nabla\cdot\mathbf{E}\,\mathrm{d}V = \int_V \frac{\rho_q}{\varepsilon_0}\,\mathrm{d}V . $$
This holds for each region $V$, large or small. Suppose that at some point $P$ the two integrands differed, with $\nabla\cdot\mathbf{E}$ larger than $\rho_q/\varepsilon_0$. Both are continuous, so the difference is positive in a small ball about $P$, and the integrals over that ball would differ. They do not, so the integrands are equal at each point:
$$ \nabla\cdot\mathbf{E} = \frac{\rho_q}{\varepsilon_0} . $$ {#eq:ith-gauss-differential}

This is Gauss's law at a point. It says nothing about surfaces: at each point, the divergence of the field is the charge density there, over $\varepsilon_0$. A law of this kind is the **differential form of a law**: it ties the derivatives of a field at a point to a source at the same point. @fig:ith-small-box shows the meaning. A small box at the point holds the charge $\rho_q\,\Delta V$, so by the integral form its flux is $\rho_q\,\Delta V/\varepsilon_0$, and by @eq:ith-box-flux its flux is $(\nabla\cdot\mathbf{E})\,\Delta V$.

::: figure fig:ith-small-box {fig=f3-08-small-box width=0.7}
A small box in a region of charge. The field (arrows) is a little stronger on the far side of the box than on the near side, and the difference, summed over the faces, is the flux out of the box (accent), $(\nabla\cdot\mathbf{E})\,\Delta V$. Gauss's law says it is the charge in the box over $\varepsilon_0$, so the divergence is the charge density over $\varepsilon_0$.
:::

The way back is shorter. Integrate @eq:ith-gauss-differential over any region $V$, and use the divergence theorem on the left: the result is @eq:ith-gauss-integral. So for a smooth field the two forms say the same thing, and you can use the one that fits the problem. The integral form gives the field of a body with symmetry in one line. The differential form gives the charge from a known field by taking derivatives. It is the form that goes into the equations of Maxwell in E1 and into the programs that solve for a field on a grid. @fig:ith-ball-field shows both forms at work for the ball of the next example.

::: figure fig:ith-ball-field {fig=f3-08-ball-field width=0.8}
The field of a ball of the radius \qty{0.10}{m} with the charge \qty{5.0}{nC} spread evenly through it. The size of the field grows in proportion to $r$ inside the ball and falls as $1/r^2$ outside it, with the largest value \qty{4494}{N/C} at the surface (accent). The dots mark the three values of @ex:ith-ball. The dashed line is $\nabla\cdot\mathbf{E}$ in units of $\rho_q/\varepsilon_0$: 1 inside the ball and 0 outside.
:::

::: example ex:ith-ball (The field of a charged ball)
A ball of the radius $R = \qty{0.10}{m}$ holds the charge $Q = \qty{5.0e-9}{C}$, spread evenly. Use $\varepsilon_0 = \const{epsilon_0}$. Find the field at the distances $r_1 = \qty{0.050}{m}$ and $r_2 = \qty{0.20}{m}$ from the centre and at the surface with the integral form, and then check the differential form inside the ball.

*Estimate.* Outside, the ball acts as a point charge. At \qty{0.20}{m}, $\qty{9e9}{N.m^2/C^2} \times \qty{5e-9}{C}/(\qty{0.2}{m})^2$ is about \qty{1100}{N/C}.

*Integral form.* By symmetry the field is radial and its size $E$ depends only on $r$, so the flux out of a sphere of radius $r$ is $4\pi r^2 E$. Inside, the sphere holds the part $(r/R)^3$ of the charge. Outside, it holds all of it. So inside the field is $Q r/(4\pi\varepsilon_0 R^3)$, and outside it is $Q/(4\pi\varepsilon_0 r^2)$. This gives
$$ E_1 = \frac{Q r_1}{4\pi\varepsilon_0 R^3} = \qty{2247}{N/C} , \qquad E_R = \frac{Q}{4\pi\varepsilon_0 R^2} = \qty{4494}{N/C} , \qquad E_2 = \frac{Q}{4\pi\varepsilon_0 r_2^2} = \qty{1123}{N/C} . $$

*Differential form.* Inside, the field is $Q\mathbf{r}/(4\pi\varepsilon_0 R^3)$, a constant times $\mathbf{r}$, and the divergence of $\mathbf{r}$ is $1 + 1 + 1 = 3$. So the divergence of the field is $3Q/(4\pi\varepsilon_0 R^3) = \qty{1.348e5}{V/m^2}$. The charge density is
$$ \rho_q = \frac{Q}{\tfrac{4}{3}\pi R^3} = \qty{1.194e-6}{C/m^3} , \qquad \frac{\rho_q}{\varepsilon_0} = \qty{1.348e5}{V/m^2} , $$
the same, as @eq:ith-gauss-differential says. Outside, $\mathbf{E}$ is a point field, with zero divergence and no charge.

*Check.* At the surface the two formulas for $E$ agree, at \qty{4494}{N/C}, so the field has no jump there. The units: $\mathrm{V/m}$ over $\mathrm{m}$ is $\mathrm{V/m^2}$, and $(\mathrm{C/m^3})/(\mathrm{C/(V\,m)})$ is $\mathrm{V/m^2}$.
:::

## Gravity

The field of gravity of a point mass $M$ is $\mathbf{g} = -GM\,\hat{\mathbf{r}}/r^2$. It has the same form as @eq:ith-point-field, with $q/(4\pi\varepsilon_0)$ replaced by $-GM$. So every step above holds again, and
$$ \oint_S \mathbf{g}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = -4\pi G M_\text{enc} , \qquad \nabla\cdot\mathbf{g} = -4\pi G \rho , $$ {#eq:ith-gauss-gravity}
with $M_\text{enc}$ the mass inside $S$ and $\rho$ the mass density. The minus sign says that mass pulls: the field points in, so its flux out is negative. E1 gives the integral form in @eq:gau-gravity.

For a body with spherical symmetry, the integral form gives $g(r) = G M(r)/r^2$, with $M(r)$ the mass inside the radius $r$. Chapter 4 computed $M(r)$ for the model PREM of the inside of the Earth [@dziewonski1981]. With it, you can find the gravity at each depth, as in @fig:ith-earth-gravity.

::: figure fig:ith-earth-gravity {fig=f3-08-earth-gravity width=0.8}
The gravity inside the Earth against the distance $r$ from the centre. The straight line is a uniform Earth, with $g = GM r/R^3$. The curve (accent) is $G M(r)/r^2$ for the density of PREM, from the data of Chapter 4. It rises from the centre to \qty{10.69}{m/s^2} at the surface of the core, at \qty{3480}{km}, and falls to a minimum of \qty{9.94}{m/s^2} near \qty{4880}{km}. It then rises again to \qty{10.02}{m/s^2} near \qty{5700}{km}, and ends at \qty{9.82}{m/s^2} at the surface.
:::

::: example ex:ith-earth-gravity (Gravity inside the Earth)
Use $GM = \const{GM_E}$, $R = \const{R_E_mean}$ and $G = \const{G}$. Find $g$ at the surface, at $r_1 = \qty{3.1855e6}{m}$, which is half the radius, and at the surface of the core, $r_2 = \qty{3.48e6}{m}$, for a uniform Earth. Then find $g$ at the core for PREM, which puts the mass $M_c = \qty{1.940e24}{kg}$ inside $r_2$.

*Estimate.* At the surface $g$ is near \qty{9.8}{m/s^2}. In a uniform Earth the mass inside $r$ grows as $r^3$ and $g$ as $r$, so at half the radius $g$ is half as large.

*Uniform Earth.* By @eq:ith-gauss-gravity on a sphere of radius $r$, $4\pi r^2 g = 4\pi G M (r/R)^3$, so $g = GM r/R^3$ inside. This gives
$$ g_0 = \frac{GM}{R^2} = \qty{9.820}{m/s^2} , \qquad g_1 = \frac{GM r_1}{R^3} = \qty{4.910}{m/s^2} , \qquad g_2 = \frac{GM r_2}{R^3} = \qty{5.364}{m/s^2} . $$

*PREM.* The same law, with the mass of PREM inside the core, gives $g_c = G M_c/r_2^2 = \qty{10.69}{m/s^2}$.

*Check.* On average the core of iron is about two and a half times as dense as the rock of the mantle. So a third of the mass of the Earth is in a sixth of its volume. The gravity at the core is therefore twice the uniform value, and larger than at the surface. The units: $(\mathrm{m^3/s^2})/\mathrm{m^2}$ is $\mathrm{m/s^2}$.
:::

## What the two forms hide

The integral form holds for any distribution of charge, smooth or not: point charges, charged sheets and wires. The differential form needs a field with continuous derivatives. At a point charge the divergence is not defined, and at a charged sheet the field jumps, so its derivative across the sheet is not a number. Physics treats a point charge as the limit of a small ball, as @sec:ith-gauss-theorem did, and a sheet as the limit of a thin slab. In the limit, the differential form says that the divergence is zero everywhere except on the charge, where all the flux starts.

Gauss's law also does not fix the field by itself, even with a field that goes to zero far away. It gives one number for each closed surface, or one number at each point, while the field has three components at each point. In the examples above, symmetry gave the rest: the field had to be radial and the same in each direction. For a cube of charge, Gauss's law still gives the flux out of each surface, but not the field. The second law, which with Gauss's law and a field that goes to zero far away fixes the field, is about its curl, and @sec:ith-faraday-ampere gives it.

::: check chk:ith-gauss-law
1. A point charge $q$ sits at the centre of a cube. Find the flux out of one face, without an integral. Then move the charge to a corner of the cube, inside it, and say why the flux out of the whole cube does not change.
2. A field in a region is $\mathbf{E} = E_0 (x/a)^2\,\hat{\mathbf{x}}$, with constants $E_0$ and $a$. Find the charge density that makes it, and the charge in the cube $0 \le x, y, z \le a$, in two ways.
3. Use @fig:ith-earth-gravity to say whether a person at the bottom of a mine \qty{3}{km} below the ground weighs more or less than at the surface, in the real Earth and in a uniform Earth.
:::
