---
title: Continuous charge
---

A plastic rod with a charge of $-\qty{10}{nC}$ carries $6 \times 10^{10}$ extra electrons. You cannot add their fields one by one. Seen from a distance much larger than the distance between the electrons, the charge looks smooth, and you describe it by how much charge each piece of the object carries.

## Charge densities

::: definition def:efl-charge-density (Charge density)
A **charge density** gives the charge per unit size of a body. On a thin rod or wire, the [line density]{.idx key="charge density!line"} $\lambda$ is the charge per unit length, in C/m. On a thin sheet, the [surface density]{.idx key="charge density!surface"} $\sigma$ is the charge per unit area, in C/m². In a volume, the density $\rho$ is the charge per unit volume, in C/m³. A small piece of the body carries the charge
$$ \mathrm{d}q = \lambda\,\mathrm{d}l , \qquad \mathrm{d}q = \sigma\,\mathrm{d}A , \qquad \mathrm{d}q = \rho\,\mathrm{d}V . $$ {#eq:efl-charge-element}
:::

When the charge is spread evenly, the density is the total charge divided by the size: $\lambda = Q/L$ on a rod of length $L$, $\sigma = Q/A$ on a sheet of area $A$. Each piece $\mathrm{d}q$ is so small that it acts as a point charge, and it gives the field $\mathrm{d}\mathbf{E} = k\,\mathrm{d}q\,\hat{\mathbf{r}}/r^2$ at P. Superposition becomes an integral over the body:
$$ \mathbf{E} = \int \frac{k\,\mathrm{d}q}{r^2}\,\hat{\mathbf{r}} , $$ {#eq:efl-continuous}
where $r$ is the distance from the piece to P and $\hat{\mathbf{r}}$ the unit vector from the piece toward P. Both change from piece to piece. The integral of a vector is the integral of each of its components.

The method has five steps, and the rest of this section uses them on four shapes.

1. Cut the body into pieces $\mathrm{d}q$, and write $\mathrm{d}q$ with @eq:efl-charge-element.
2. Draw the field $\mathrm{d}\mathbf{E}$ of one piece at P, and write its components.
3. Use the symmetry of the body: find the components that cancel between pairs of pieces, and drop them.
4. Integrate the components that remain.
5. Check the result in its limits: close to the body and far from it, where you know the answer.

## A charged rod

A thin rod of length $L$ carries the charge $Q$, spread evenly, so $\lambda = Q/L$. We want the field at P, at the distance $x$ from the middle of the rod, on its bisector. Put the rod on the $y$ axis from $-L/2$ to $L/2$ and P at $(x, 0)$ (@fig:efl-rod-element).

::: figure fig:efl-rod-element {fig=e1-02-rod-element width=0.8}
(a) The piece $\mathrm{d}q = \lambda\,\mathrm{d}y$ at the height $y$ gives at P the field $\mathrm{d}\mathbf{E}$, with the parts $\mathrm{d}E_x$ and $\mathrm{d}E_y$. (b) The piece at $-y$ gives the same $\mathrm{d}E_x$ and the opposite $\mathrm{d}E_y$, so the parts along the rod cancel in pairs.
:::

::: derivation der:efl-rod (The field of a rod on its bisector)
The piece at the height $y$ has the charge $\mathrm{d}q = \lambda\,\mathrm{d}y$, and it is at the distance $r = \sqrt{x^2 + y^2}$ from P. Its field has the size $k\lambda\,\mathrm{d}y/r^2$. Its part along $x$ is this size times $x/r$, and its part along $y$ is the size times $-y/r$. The piece at $-y$ gives the same $x$ part and the opposite $y$ part, so $E_y = 0$. For $E_x$, add the $x$ parts of all the pieces:
$$ E_x = \int_{-L/2}^{L/2} \frac{k\lambda x\,\mathrm{d}y}{(x^2 + y^2)^{3/2}} . $$
The substitution $y = x\tan\theta$ (math3:N1, Chapter 12) gives $\int \mathrm{d}y/(x^2 + y^2)^{3/2} = y/(x^2\sqrt{x^2 + y^2})$; you can check it by taking the derivative. So
$$ E_x = k\lambda x \left[\frac{y}{x^2\sqrt{x^2 + y^2}}\right]_{-L/2}^{L/2} = \frac{k\lambda L}{x\sqrt{x^2 + L^2/4}} = \frac{kQ}{x\sqrt{x^2 + L^2/4}} . $$ {#eq:efl-rod}
:::

::: lean der:efl-rod
Lean checks this derivation for $x > 0$ and any $k$, $\lambda$ and $L$. With the integral of Mathlib, it shows that the integral of $k\lambda x/(x^2 + y^2)^{3/2}$ from $-L/2$ to $L/2$ is $k\lambda L/(x\sqrt{x^2 + L^2/4})$, as in @eq:efl-rod. It uses the derivative of $y/(x^2\sqrt{x^2 + y^2})$. Lean also checks @der:efl-ring for $R \ne 0$, with the charge $Q/(2\pi)$ for each unit of angle. Over the ring, it shows that the integrals of the parts across the axis, which go as $\cos\theta$ and $\sin\theta$, are $0$, and that the parts along the axis add to $kQz/(z^2 + R^2)^{3/2}$, as in @eq:efl-ring. It checks @der:efl-disc for $z > 0$: the integral of the rings from $0$ to $R$ is $2\pi k\sigma(1 - z/\sqrt{z^2 + R^2})$, and $2\pi k = 1/(2\varepsilon_0)$ for $k = 1/(4\pi\varepsilon_0)$ and $\varepsilon_0 \ne 0$. The fields of the pieces are assumptions in Lean.
:::

Step 5 checks the result. Far from the rod, at $x \gg L$, the square root is close to $x$, and $E \approx kQ/x^2$: the rod looks like a point charge, as it must. Close to the rod, at $x \ll L$, the square root is close to $L/2$, and
$$ E \approx \frac{2k\lambda}{x} . $$ {#eq:efl-line}
This is the field of an [infinite line of charge]{.idx key="line of charge!infinite"}. It falls only as $1/x$: as you move away, the field of each piece falls, but more of the line is at a small angle to the bisector and adds to the field. Close to a long rod, the far ends hardly matter, and the rod acts as if it had no ends.

::: example ex:efl-rod (A charged rod)
A plastic rod \qty{20}{cm} long carries \qty{10}{nC}, spread evenly. Find the field \qty{5.0}{cm} from its middle, on its bisector, and compare it with the two limits.

<!-- phb:allow N001 L/2 is the half length that the sentence gives, not a result -->
By @eq:efl-rod with $Q = \qty{1.0e-8}{C}$, $x = \qty{0.050}{m}$ and $L/2 = \qty{0.10}{m}$,
$$ E = \frac{8.99 \times 10^9 \times 1.0 \times 10^{-8}}{0.050 \times \sqrt{0.050^2 + 0.10^2}}\ \mathrm{N/C} = \qty{1.61e4}{N/C} . $$
<!-- phb:allow N001 k is the Coulomb constant of the chapter, 8.99e9 N m^2/C^2, and lambda, Q and x have their values in the example -->
The infinite line, with $\lambda = \qty{5.0e-8}{C/m}$, gives $2k\lambda/x = \qty{1.80e4}{N/C}$, 12 % too much. A point charge gives $kQ/x^2 = \qty{3.6e4}{N/C}$, more than twice too much. At this distance, a quarter of the length of the rod, the rod is closer to an infinite line than to a point. @fig:efl-rod-field compares the three formulas at all distances.
:::

::: figure fig:efl-rod-field {fig=e1-02-rod-field width=0.8}
The field of a rod on its bisector, in units of $kQ/L^2$, against $x/L$ on log-log axes. Near the rod it follows the field of an infinite line (dashed, slope $-1$); far away, the field of a point charge (dotted, slope $-2$). The point marks @ex:efl-rod.
:::

## A ring

A thin [ring]{.idx key="ring of charge"} of radius $R$ carries the charge $Q$, spread evenly. We want the field at P on its axis, at the distance $z$ from its centre (@fig:efl-ring-axis).

::: figure fig:efl-ring-axis {fig=e1-02-ring-axis width=0.8}
A ring of radius $R$ seen at a slant, and the point P on its axis. The pieces of the ring at the top and at the bottom give fields $\mathrm{d}\mathbf{E}$ at the same angle $\alpha$ to the axis. Their parts across the axis cancel, and their parts along the axis add.
:::

::: derivation der:efl-ring (The field on the axis of a ring)
Each piece $\mathrm{d}q$ of the ring is at the same distance $r = \sqrt{z^2 + R^2}$ from P, and its field $\mathrm{d}\mathbf{E}$ makes the same angle $\alpha$ with the axis, with $\cos\alpha = z/r$. The piece on the opposite side of the ring gives a field with the opposite part across the axis, so the parts across the axis cancel in pairs. The parts along the axis are all equal to $k\,\mathrm{d}q\cos\alpha/r^2$, and they add. Since $r$ and $\alpha$ are the same for all pieces, the integral over the ring is the sum of the charges, $\int \mathrm{d}q = Q$:
$$ E_z = \frac{k\cos\alpha}{r^2}\int \mathrm{d}q = \frac{kQz}{(z^2 + R^2)^{3/2}} . $$ {#eq:efl-ring}
:::

At the centre, $z = 0$, the field is zero: each piece of the ring has its partner on the other side, and their fields cancel. Far away, at $z \gg R$, $(z^2 + R^2)^{3/2} \approx z^3$, and $E_z \approx kQ/z^2$, the field of a point charge. Between these limits the field has a largest value. @exr:efl-ring-max shows that it is at $z = R/\sqrt2$, where $E_z = 2kQ/(3\sqrt3 R^2) = 0.385\,kQ/R^2$ (@fig:efl-ring-field).

::: figure fig:efl-ring-field {fig=e1-02-ring-field width=0.8 interactive=ring-disc-axis}
The field on the axis of a ring, in units of $kQ/R^2$, against $z/R$. It is zero at the centre, largest at $z = R/\sqrt2$, and close to the field $kQ/z^2$ of a point charge (dashed) far away. The black point marks @ex:efl-ring.
:::

::: example ex:efl-ring (The field of a ring)
A ring of radius \qty{5.0}{cm} carries \qty{10}{nC}. Find the field on its axis \qty{10}{cm} from its centre, and compare it with the field of a point charge of \qty{10}{nC} at the centre.

By @eq:efl-ring with $z = \qty{0.10}{m}$ and $R = \qty{0.050}{m}$,
$$ E_z = \frac{8.99 \times 10^9 \times 1.0 \times 10^{-8} \times 0.10}{(0.10^2 + 0.050^2)^{3/2}}\ \mathrm{N/C} = \qty{6.43e3}{N/C} . $$
<!-- phb:allow N001 k is the Coulomb constant of the chapter, 8.99e9 N m^2/C^2, and Q and z have their values in the example -->
The point charge gives $kQ/z^2 = \qty{8.99e3}{N/C}$. At $z = 2R$ the ring gives 0.72 of the field of the point charge: its charge is spread over a ring, and the fields of its pieces do not point straight along the axis.
:::

## A disc and a plane

A thin [disc]{.idx key="disc of charge"} of radius $R$ carries a charge spread evenly with the surface density $\sigma$. Cut the disc into thin rings, as in @fig:efl-disc-rings, and add the fields of the rings with @eq:efl-ring.

::: figure fig:efl-disc-rings {fig=e1-02-disc-rings width=0.8}
A disc cut into thin rings. The ring of radius $s$ and width $\mathrm{d}s$ carries $\mathrm{d}q = \sigma\,2\pi s\,\mathrm{d}s$, and it gives the field $\mathrm{d}E_z$ of a ring at P on the axis.
:::

::: derivation der:efl-disc (The field on the axis of a disc)
<!-- phb:allow U003 u = z^2 + s^2 is the variable of the substitution, an area, and d is a differential -->
The ring of radius $s$ and width $\mathrm{d}s$ has the area $2\pi s\,\mathrm{d}s$ and the charge $\mathrm{d}q = 2\pi\sigma s\,\mathrm{d}s$. By @eq:efl-ring it gives the field $\mathrm{d}E_z = kz\,\mathrm{d}q/(z^2 + s^2)^{3/2}$ along the axis. All the rings give fields along the axis, so the fields add as numbers. With the substitution $u = z^2 + s^2$, $\mathrm{d}u = 2s\,\mathrm{d}s$,
$$ E_z = \int_0^R \frac{2\pi k\sigma z s\,\mathrm{d}s}{(z^2 + s^2)^{3/2}} = 2\pi k\sigma z\left[-\frac{1}{\sqrt{z^2 + s^2}}\right]_0^R = 2\pi k\sigma\left(1 - \frac{z}{\sqrt{z^2 + R^2}}\right) . $$
With $k = 1/(4\pi\varepsilon_0)$, $2\pi k = 1/(2\varepsilon_0)$, and for $z > 0$
$$ E_z = \frac{\sigma}{2\varepsilon_0}\left(1 - \frac{z}{\sqrt{z^2 + R^2}}\right) . $$ {#eq:efl-disc}
:::

Check the limits. Far away, at $z \gg R$, write $z/\sqrt{z^2 + R^2} = (1 + R^2/z^2)^{-1/2} \approx 1 - R^2/(2z^2)$. Then $E_z \approx \sigma R^2/(4\varepsilon_0 z^2) = k\,\sigma\pi R^2/z^2 = kQ/z^2$, the field of a point charge $Q = \sigma\pi R^2$. Close to the disc, or for a disc so large that $R \gg z$, the fraction $z/\sqrt{z^2 + R^2}$ goes to zero, and
$$ E = \frac{\sigma}{2\varepsilon_0} . $$ {#eq:efl-plane}
This is the field of an [infinite plane of charge]{.idx key="plane of charge!infinite"}. It does not depend on the distance from the plane at all (@fig:efl-disc-field). As you move away from the plane, the field of each piece falls, but a larger part of the plane is at a small angle to the axis and pushes along it. For the plane the two effects cancel.

::: figure fig:efl-disc-field {fig=e1-02-disc-field width=0.8}
The field on the axis of a disc, in units of $\sigma/2\varepsilon_0$, against $z/R$. Near the disc it is close to the field of an infinite plane (dashed); far away, close to the field $kQ/z^2$ of a point charge (dotted). At $z = R/10$ it is 0.900 of the plane value.
:::

::: example ex:efl-disc (A disc and its plane limit)
A plastic disc of radius \qty{10}{cm} carries \qty{10}{nC}, spread evenly over one face. Find the field on its axis \qty{1.0}{cm} from its centre, and the error of the plane formula there.

<!-- phb:allow U003 the numbers of the quotient carry the units that the text gives: Q in coulombs and R in metres -->
The surface density is $\sigma = Q/(\pi R^2) = 1.0 \times 10^{-8}/(\pi \times 0.10^2)\ \mathrm{C/m^2} = \qty{3.18e-7}{C/m^2}$, and
<!-- phb:allow U008 the chain of numbers uses the rounded value of epsilon_0, with the unit at the end -->
$$ \frac{\sigma}{2\varepsilon_0} = \frac{3.18 \times 10^{-7}}{2 \times 8.85 \times 10^{-12}}\ \mathrm{N/C} = \qty{1.80e4}{N/C} . $$
At $z = \qty{1.0}{cm} = R/10$, the bracket of @eq:efl-disc is $1 - 0.1/\sqrt{1.01} = 0.900$, so $E_z = \qty{1.62e4}{N/C}$. The plane formula gives 11 % too much. Even at a tenth of the radius, the edge of the disc matters: the part of the plane beyond the edge would give a tenth of the field of the plane.
:::

Put a second plane with the density $-\sigma$ parallel to the first (@fig:efl-plane, b). Between the planes the two fields point the same way, from the positive to the negative plane, and they add to $\sigma/\varepsilon_0$. Outside they point opposite ways and cancel. Two large parallel plates with opposite charges give a strong field between them, the same at every point, and almost no field outside. This is the [capacitor]{.idx} of Chapter 5, and the deflection plates of a [cathode-ray tube]{.idx} later in this chapter.

::: figure fig:efl-plane {fig=e1-02-plane width=0.8}
(a) An infinite plane with the density $\sigma$, seen edge on. The field lines leave it at right angles on both sides, evenly spaced at every distance: $E = \sigma/2\varepsilon_0$ on each side. (b) Two planes with $+\sigma$ and $-\sigma$: the field is $\sigma/\varepsilon_0$ between them and zero outside. The lines between them are twice as close as in (a), because the field is twice as strong.
:::

::: check chk:efl-continuous
1. A wire \qty{2.0}{m} long carries $-\qty{4.0}{nC}$, spread evenly. What is $\lambda$?
2. Use @eq:efl-line to find the field \qty{2.0}{cm} from a long straight wire with $\lambda = \qty{1.0}{nC/m}$.
3. What is the field at the centre of a ring of charge? Explain without the formula.
4. You move from \qty{1}{cm} to \qty{2}{cm} away from the centre of a large charged sheet. By what factor does the field change? And for a long charged wire? And for a point charge?
:::
