---
title: Gauss's law in two forms
---

Suppose that a locked box stands on the table, and you have a meter for the electric field. Go over the outside of the box with the meter and add up the flux through its faces. You then know the charge inside without opening the box. This is Gauss's law: the flux of the electric field out of a closed surface is the charge inside, divided by $\varepsilon_0$.

E1 gave this law as a fact. Here it comes out of the divergence theorem and the field of one point charge. Then the theorem turns it into a statement about each point of space, and back. The same steps work for gravity.

## Any surface about a charge

A point charge $q$ at the origin has the field
$$ \mathbf{E} = \frac{q}{4\pi\varepsilon_0}\,\frac{\hat{\mathbf{r}}}{r^2} . $$ {#eq:ith-point-field}
On a sphere of radius $R$ about the charge, the field points straight out, with the size $q/(4\pi\varepsilon_0 R^2)$. The area of the sphere is $4\pi R^2$. So the flux out is $q/\varepsilon_0$, whatever the radius.

Now take any closed surface $S$ about the charge, as the cube B of @fig:ith-predict, and a small sphere about the charge inside $S$. In the region between the two surfaces the field is smooth, and its divergence is zero, as @sec:ith-gauss-theorem found for $\hat{\mathbf{r}}/r^2$. So by the divergence theorem the total flux out of this region is zero. Its boundary has two pieces. On $S$ the normal of the region points out, and on the small sphere it points in, toward the charge. So the flux that enters the region through the small sphere leaves it through $S$, and both are $q/\varepsilon_0$.

Each closed surface about the charge therefore has the flux $q/\varepsilon_0$, and the sphere A and the cube B of @fig:ith-predict have the same flux. The far parts of the cube are in a weaker field and tilted to it, but their larger area makes up for both.

You can also see directly why the shape does not matter (@fig:ith-any-surface). From the charge, draw a thin cone of solid angle $\mathrm{d}\Omega$. It cuts $S$ in a small patch of area $\mathrm{d}A$ at the distance $r$, whose normal makes the angle $\alpha$ with $\hat{\mathbf{r}}$. The solid angle of the patch is
$$ \mathrm{d}\Omega = \frac{\cos\alpha\,\mathrm{d}A}{r^2} , $$ {#eq:ith-solid-angle}
and the flux of the field through the patch is $E \cos\alpha\,\mathrm{d}A = (q/4\pi\varepsilon_0)\,\mathrm{d}\Omega$. The distance and the tilt drop out: each cone carries the same flux, wherever the surface cuts it. The cones fill a solid angle of $4\pi$, so the total is $q/\varepsilon_0$, as in @sec:gau-law.

::: figure fig:ith-any-surface {fig=f3-08-any-surface width=0.8 interactive=any-surface}
A cut through a closed surface of an odd shape about a point charge $q$, with a thin cone from the charge (accent) that meets the surface in a patch. The patch, at the distance $r$ and tilted by $\alpha$ to the radial direction, has the flux $(q/4\pi\varepsilon_0)\,\mathrm{d}\Omega$ for each place of the cone. If you change the shape of the surface or turn the cone, the flux through the patch and the total flux, $q/\varepsilon_0$, stay the same.
:::

## A charge outside

If the charge is outside the closed surface, the field is smooth inside, with zero divergence, so the divergence theorem gives zero flux out. The cones say the same. A cone that meets the surface goes in as often as it comes out: in @fig:ith-charge-outside, once each. The patches carry the same flux with opposite signs. So the potato C of @fig:ith-predict has zero flux, though field lines cross it.

::: figure fig:ith-charge-outside {fig=f3-08-charge-outside width=0.8}
A closed surface with a point charge outside it. Each cone from the charge that meets this surface meets it twice: in a near patch where the field goes in (negative flux) and in a far patch where it comes out (positive flux, accent). The far patch is larger, the field there is weaker, and the two fluxes cancel.
:::

The fields of many charges add, and so do their fluxes. A charge $q$ inside $S$ adds $q/\varepsilon_0$, and a charge outside adds zero. So for any closed surface $S$,
$$ \oint_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \frac{Q_\text{enc}}{\varepsilon_0} , $$ {#eq:ith-gauss-integral}
with $Q_\text{enc}$ the charge inside $S$, as in @eq:gau-law. A law that ties an integral over a surface, or around a loop, to an amount inside it is the **integral form of a law**.

## From the surface to the point

Now let the charge be spread through space with the charge density $\rho_q$. (As in the rest of this book, $\rho$ stays the mass per unit volume.) The charge inside $S$ is the integral of $\rho_q$ over the region $V$ inside, and the divergence theorem turns the left side of @eq:ith-gauss-integral into an integral over the same region:
$$ \int_V \nabla\cdot\mathbf{E}\,\mathrm{d}V = \int_V \frac{\rho_q}{\varepsilon_0}\,\mathrm{d}V . $$
Two equal integrals do not in general have equal integrands. But this equation holds for each region $V$, and that is much more. Suppose that at some point $P$ the left integrand were larger than the right one. Both are continuous, so it would be larger in a whole small ball about $P$, and the integrals over that ball would differ. So the integrands are equal at each point:
$$ \nabla\cdot\mathbf{E} = \frac{\rho_q}{\varepsilon_0} . $$ {#eq:ith-gauss-differential}

This is Gauss's law at a point: the divergence of the field is the charge density there, over $\varepsilon_0$. A law that ties the derivatives of a field at a point to a source at the same point is the **differential form of a law**. A small box, as in @fig:ith-small-box, holds the charge $\rho_q\,\Delta V$, so by the integral form its flux is $\rho_q\,\Delta V/\varepsilon_0$, and by @eq:ith-box-flux it is $(\nabla\cdot\mathbf{E})\,\Delta V$.

::: figure fig:ith-small-box {fig=f3-08-small-box width=0.7}
A small box in a region of charge. The field (arrows) is a little stronger on the far side of the box than on the near side, and the difference, summed over the faces, is the flux out of the box (accent), $(\nabla\cdot\mathbf{E})\,\Delta V$. Gauss's law makes it the charge in the box over $\varepsilon_0$, so the divergence is $\rho_q/\varepsilon_0$.
:::

The way back is shorter: integrate @eq:ith-gauss-differential over any region $V$ and use the divergence theorem on the left, and you get @eq:ith-gauss-integral. So for a smooth field the two forms say the same thing, but they are good at different jobs. With the integral form you find the field of a body with symmetry in one line. With the differential form you find the charge from a known field, and this form goes into Maxwell's equations in E1. Programs that solve for a field on a grid use it too. @fig:ith-ball-field shows both forms for the ball of the next example.

::: figure fig:ith-ball-field {fig=f3-08-ball-field width=0.8}
The field of a ball of the radius \qty{0.10}{m} with the charge \qty{5.0}{nC} spread evenly through it. The size of the field grows in proportion to $r$ inside the ball and falls as $1/r^2$ outside it, with the largest value \qty{4494}{N/C} at the surface (accent). The dots mark the three values of @ex:ith-ball. The dashed line is $\nabla\cdot\mathbf{E}$ in units of $\rho_q/\varepsilon_0$: 1 inside the ball and 0 outside.
:::

::: example ex:ith-ball (The field of a charged ball)
A ball of the radius $R = \qty{0.10}{m}$ holds the charge $Q = \qty{5.0e-9}{C}$, spread evenly. Use $\varepsilon_0 = \const{epsilon_0}$. With the integral form, find the field at $r_1 = \qty{0.050}{m}$ and $r_2 = \qty{0.20}{m}$ from the centre and at the surface. Then check the differential form inside.

*Estimate.* Outside, the ball acts as a point charge: at \qty{0.20}{m}, $\qty{9e9}{N.m^2/C^2} \times \qty{5e-9}{C}/(\qty{0.2}{m})^2$ is about \qty{1100}{N/C}.

*Integral form.* By symmetry the field is radial, so the flux out of a sphere of radius $r$ is $4\pi r^2 E(r)$. The sphere holds the part $(r/R)^3$ of the charge inside the ball, and all of it outside. So the field inside is $Q r/(4\pi\varepsilon_0 R^3)$, and the field outside is $Q/(4\pi\varepsilon_0 r^2)$. This gives
$$ E_1 = \frac{Q r_1}{4\pi\varepsilon_0 R^3} = \qty{2247}{N/C} , \qquad E_R = \frac{Q}{4\pi\varepsilon_0 R^2} = \qty{4494}{N/C} , \qquad E_2 = \frac{Q}{4\pi\varepsilon_0 r_2^2} = \qty{1123}{N/C} . $$

*Differential form.* Inside, the field is $Q\mathbf{r}/(4\pi\varepsilon_0 R^3)$, and the divergence of $\mathbf{r}$ is 3. So the divergence of the field is $3Q/(4\pi\varepsilon_0 R^3) = \qty{1.348e5}{V/m^2}$. The charge density is
$$ \rho_q = \frac{Q}{\tfrac{4}{3}\pi R^3} = \qty{1.194e-6}{C/m^3} , \qquad \frac{\rho_q}{\varepsilon_0} = \qty{1.348e5}{V/m^2} , $$
the same, as @eq:ith-gauss-differential says. Outside, $\mathbf{E}$ is a point field, with zero divergence and no charge.

*Check.* At the surface the two formulas for $E$ agree, at \qty{4494}{N/C}, so the field has no jump. The units: $\mathrm{V/m}$ over $\mathrm{m}$ is $\mathrm{V/m^2}$, and $(\mathrm{C/m^3})/(\mathrm{C/(V\,m)})$ is $\mathrm{V/m^2}$.
:::

## Gravity

The field of gravity of a point mass $M$, $\mathbf{g} = -GM\,\hat{\mathbf{r}}/r^2$, is @eq:ith-point-field with $q/(4\pi\varepsilon_0)$ replaced by $-GM$. So every step above holds again, and
$$ \oint_S \mathbf{g}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = -4\pi G M_\text{enc} , \qquad \nabla\cdot\mathbf{g} = -4\pi G \rho , $$ {#eq:ith-gauss-gravity}
with $M_\text{enc}$ the mass inside $S$ and $\rho$ the mass density. The minus sign says that mass pulls: the field points in, and its flux out is negative. The integral form is @eq:gau-gravity.

For a body with spherical symmetry, the integral form gives $g(r) = G M(r)/r^2$, with $M(r)$ the mass inside the radius $r$. With $M(r)$ from Chapter 4 for the model PREM of the Earth [@dziewonski1981], this gives the gravity at each depth. Going down a shaft, you would not feel gravity fade away. All the way to the core it stays near its value at the ground (@fig:ith-earth-gravity).

::: figure fig:ith-earth-gravity {fig=f3-08-earth-gravity width=0.8}
The gravity inside the Earth against the distance $r$ from the centre. The straight line is a uniform Earth, with $g = GM r/R^3$. The curve (accent) is $G M(r)/r^2$ for the density of PREM, from the data of Chapter 4. It rises from the centre to \qty{10.69}{m/s^2} at the surface of the core, at \qty{3480}{km}, and falls to a minimum of \qty{9.94}{m/s^2} near \qty{4880}{km}. It then rises again to \qty{10.02}{m/s^2} near \qty{5700}{km}, and ends at \qty{9.82}{m/s^2} at the surface.
:::

::: example ex:ith-earth-gravity (Gravity inside the Earth)
Use $GM = \const{GM_E}$, $R = \const{R_E_mean}$ and $G = \const{G}$. For a uniform Earth, find $g$ at the surface, at half the radius, $r_1 = \qty{3.1855e6}{m}$, and at the surface of the core, $r_2 = \qty{3.48e6}{m}$. Then find $g$ at the core for PREM, which puts the mass $M_c = \qty{1.940e24}{kg}$ inside $r_2$.

*Estimate.* At the surface $g$ is near \qty{9.8}{m/s^2}. In a uniform Earth $g$ grows as $r$, so at half the radius it is half as large.

*Uniform Earth.* By @eq:ith-gauss-gravity on a sphere of radius $r$, $4\pi r^2 g = 4\pi G M (r/R)^3$, so $g = GM r/R^3$ inside. This gives
$$ g_0 = \frac{GM}{R^2} = \qty{9.820}{m/s^2} , \qquad g_1 = \frac{GM r_1}{R^3} = \qty{4.910}{m/s^2} , \qquad g_2 = \frac{GM r_2}{R^3} = \qty{5.364}{m/s^2} . $$

*PREM.* The same law with the mass of PREM gives $g_c = G M_c/r_2^2 = \qty{10.69}{m/s^2}$.

*Check.* The core of iron is on average about two and a half times as dense as the rock of the mantle, so a third of the mass is in a sixth of the volume. That doubles the gravity at the core. The units: $(\mathrm{m^3/s^2})/\mathrm{m^2}$ is $\mathrm{m/s^2}$.
:::

## What the two forms hide

The integral form holds for any charge, smooth or not: point charges, charged sheets and wires. The differential form needs continuous derivatives: at a point charge the divergence is not defined, and at a charged sheet the field jumps. Physics gets round this with a limit. A point charge is a ball that shrinks, as in @sec:ith-gauss-theorem, and a sheet is a slab that gets thinner. In the limit, the divergence is zero everywhere except on the charge, where all the flux starts.

Gauss's law also does not fix the field by itself. At each point it gives one number, while the field has three components. For the ball and the Earth, symmetry gave the rest. A cube of charge has less symmetry: Gauss's law still gives the flux out of each closed surface around it, but not the field. A second law, about the curl, fixes the rest when the field goes to zero far away, and @sec:ith-faraday-ampere gives it.

::: check chk:ith-gauss-law
1. A point charge $q$ sits at the centre of a cube. Find the flux out of one face, without an integral. Then move the charge near a corner of the cube, still inside it, and say why the flux out of the whole cube does not change.
2. A field in a region is $\mathbf{E} = E_0 (x/a)^2\,\hat{\mathbf{x}}$, with constants $E_0$ and $a$. Find the charge density that makes it, and the charge in the cube $0 \le x, y, z \le a$, in two ways.
3. Use @fig:ith-earth-gravity to say whether a person at the bottom of a mine \qty{3}{km} below the ground weighs more or less than at the surface, in the real Earth and in a uniform Earth.
:::
