---
title: The potential of any charge
---

In space the point load is a point charge, and its tent is the potential $1/r$. Chapter 4 showed that $1/r$ answers a delta, and its example of a ring added point charges into the potential of the ring. This section reads that sum as a Green's function, and then asks what changes when a sheet of metal is nearby. The metal adds a condition on a boundary, as the posts did for the cord, and the Green's function must meet it. For a flat sheet one extra charge, placed behind the sheet, does it. That gives the force with which a speck of toner clings to the drum of a laser printer.

## The point charge as a Green's function

The potential of a charge density $\rho$ obeys the Poisson equation $-\nabla^2\phi = \rho/\varepsilon_0$. Its Green's function in all of space is the answer to a unit point source at $\mathbf{r}'$ that goes to zero far away. By @eq:dlt-laplacian, moved to the point $\mathbf{r}'$,
$$ G(\mathbf{r}, \mathbf{r}') = \frac{1}{4\pi\lvert\mathbf{r} - \mathbf{r}'\rvert} , \qquad -\nabla^2 G = \delta^3(\mathbf{r} - \mathbf{r}') . $$ {#eq:grn-poisson-green}
Cut the charge into small pieces, as the load on the cord was cut into slices. The piece in the volume $\mathrm{d}V'$ round $\mathbf{r}'$ is a point charge $\rho(\mathbf{r}')\,\mathrm{d}V'$, and its potential is $\rho(\mathbf{r}')\,\mathrm{d}V'\,G(\mathbf{r}, \mathbf{r}')/\varepsilon_0$. The equation is linear, so the potentials add (@fig:grn-charges):
$$ \phi(\mathbf{r}) = \frac{1}{\varepsilon_0}\int G(\mathbf{r}, \mathbf{r}')\,\rho(\mathbf{r}')\,\mathrm{d}V' = \frac{1}{4\pi\varepsilon_0}\int\frac{\rho(\mathbf{r}')}{\lvert\mathbf{r} - \mathbf{r}'\rvert}\,\mathrm{d}V' . $$ {#eq:grn-poisson}
This is Coulomb's law summed over the charge, and the ring of @ex:dlt-ring was one case of it. The form is the one of the cord, @eq:grn-string-response, with $1/\varepsilon_0$ in place of $1/F_\mathrm{T}$. Here $G$ depends only on $\mathbf{r} - \mathbf{r}'$, and only on its length. Empty space is the same everywhere and in every direction, as the oscillator was the same at every moment. And $G$ is symmetric, as reciprocity says it must be: the potential at $\mathbf{r}$ of a charge at $\mathbf{r}'$ is the potential at $\mathbf{r}'$ of the same charge at $\mathbf{r}$.

::: figure fig:grn-charges {fig=f4-11-charges width=1}
The potential of a charged rod as a sum of point charges. A rod \qty{10}{cm} long carries \qty{1.0}{nC} spread evenly. (a) The rod cut into five pieces, each a point charge of \qty{0.2}{nC} at its centre, with the distance from each to a point P \qty{5}{cm} from the middle of the rod. (b) The potential along the line through P parallel to the rod: the sum of the five point charges (dots) and the integral @eq:grn-poisson (accent). At P the five charges give \qty{158.9}{V} and the integral \qty{158.4}{V}, ten pieces give \qty{158.5}{V}, and each doubling of the pieces cuts the error to a quarter.
:::

## A charge in front of a grounded sheet

Put a point charge $q$ at the height $z_0$ above a large flat sheet of metal that is joined to the earth. The metal holds the potential zero, so now the answer must meet a condition at $z = 0$ as well as far away. The potential $q/(4\pi\varepsilon_0 r)$ of the charge by itself does not: it is positive all over the sheet. What should be added?

The addition must have no charge in the space above the sheet, where $-\nabla^2\phi = \rho/\varepsilon_0$ must hold with only the real charge in it. Below the sheet nothing is asked of it, since that space is not part of the problem. So put a second charge there, $-q$ at the depth $z_0$ below the sheet, the mirror image of the first. Every point of the plane $z = 0$ is equally far from the two charges, so their potentials cancel there:
$$ \phi(\mathbf{r}) = \frac{q}{4\pi\varepsilon_0}\left(\frac{1}{\lvert\mathbf{r} - \mathbf{r}_0\rvert} - \frac{1}{\lvert\mathbf{r} - \mathbf{r}_0^*\rvert}\right) , \qquad \mathbf{r}_0 = (0, 0, z_0) , \quad \mathbf{r}_0^* = (0, 0, -z_0) . $$ {#eq:grn-image}
Above the sheet this potential has the right charge, it is zero on the sheet, and it goes to zero far away. Can another potential do the same? The difference of two such potentials would have no charge above the sheet and be zero on the sheet and far away. A potential with no charge has no highest or lowest point inside its region (@sec:pde-laplace), so the difference lies between its values on the edges, which are zero. So @eq:grn-image is the answer. The charge $-q$ is the image of $q$. It is not there; the field above the sheet is what it would be if it were. Below the sheet the metal screens the space, and the real potential there is zero.

With the unit charge and $\varepsilon_0$ taken out, @eq:grn-image is the Green's function of the space above a grounded sheet, $G(\mathbf{r}, \mathbf{r}') = \bigl(1/\lvert\mathbf{r} - \mathbf{r}'\rvert - 1/\lvert\mathbf{r} - \mathbf{r}'^*\rvert\bigr)/4\pi$, where $\mathbf{r}'^*$ is the mirror point of $\mathbf{r}'$. It is a free Green's function plus a potential with no charge in the region, chosen to meet the boundary, as the tent was a straight line chosen to meet each post. It is symmetric as well, since the distance from $\mathbf{r}$ to the mirror of $\mathbf{r}'$ is the distance from $\mathbf{r}'$ to the mirror of $\mathbf{r}$.

The field just above the metal is $E_z = -\partial\phi/\partial z$, and Gauss's law puts the charge $\sigma = \varepsilon_0E_z$ on each square metre of the metal. Taking the derivative of @eq:grn-image at $z = 0$, at the distance $s$ from the foot of the charge,
$$ \sigma(s) = -\frac{q\,z_0}{2\pi\,(s^2 + z_0^2)^{3/2}} . $$ {#eq:grn-surface-charge}
This charge is real. The charge $q$ draws electrons from the earth into the sheet, and they gather below it. They are densest at the foot, $-q/(2\pi z_0^2)$, and spread over a patch of a few times $z_0$. The share within the distance $s$ is $1 - z_0/\sqrt{s^2 + z_0^2}$: half of it within $\sqrt{3}\,z_0$, \qty{90}{\%} within $10\,z_0$, and all of it, $-q$, in the end (@fig:grn-image, @exr:grn-surface-total). The force on $q$ comes from that charge, and it is the force of the image, $q$ times $-q$ at the distance $2z_0$:
$$ F = \frac{q^2}{4\pi\varepsilon_0\,(2z_0)^2} = \frac{q^2}{16\pi\varepsilon_0\,z_0^2} , $$ {#eq:grn-image-force}
toward the sheet.

::: figure fig:grn-image {fig=f4-11-image width=1 interactive=grn-image}
A charge $q$ at the height $z_0$ above a grounded sheet. (a) The lines of equal potential above the sheet (thin) and the image $-q$ at the depth $z_0$ (dashed circle), which is not there. The potential is zero on the sheet. (b) The charge on the sheet, $-\sigma$ in units of $q/z_0^2$, against the distance $s$ from the foot: $1/2\pi = 0.159$ at the foot, and half of the total $-q$ within $s = \sqrt{3}\,z_0$ (shaded). In the moving figure, set the height of the charge. The image moves with it, and the patch of charge on the sheet spreads as the charge rises.
:::

::: example ex:grn-toner (A speck of toner on the drum)
A laser printer lays the image of a page in charge on a drum and dusts the drum with toner. Each speck of toner is a ball of plastic about \qty{8}{\micro m} across, with the density \qty{1100}{kg/m^3}, and it carries the charge \qty{20}{\micro C} on each gram. Treat the drum as a flat grounded sheet, and the charge of the speck as a point at its centre. With what force does the speck cling to the metal, and how does that compare with its weight?

*Estimate.* The image sits \qty{8}{\micro m} from the speck. For a charge near $q \approx \qty{6e-15}{C}$ the force is about $9\times 10^9\times(6\times 10^{-15})^2/(8\times 10^{-6})^2$ newtons, near \qty{5e-9}{N}. The speck weighs about \qty{3e-12}{N}, so the image force should win by some thousands.

*Solution.* The speck has the radius $z_0 = \qty{4}{\micro m}$ and the mass $\tfrac{4}{3}\pi z_0^3\times\qty{1100}{kg/m^3} = \qty{2.95e-13}{kg}$, so it carries $q = \qty{20}{\micro C/g}\times\qty{2.95e-10}{g} = \qty{5.90e-15}{C}$. By @eq:grn-image-force
$$ F = \frac{(\qty{5.90e-15}{C})^2}{16\pi\times\qty{8.854e-12}{F/m}\times(\qty{4.0e-6}{m})^2} = \qty{4.9e-9}{N} . $$
The weight is $mg = \qty{2.89e-12}{N}$, so the speck clings with about $1700$ times its weight. Gravity cannot shake it off, and turning the drum over does nothing.

*Check.* The force is that of two charges $q$ and $-q$ at \qty{8}{\micro m}, the estimate. Another check is the work. Pulling the speck from the drum to far away takes the integral of @eq:grn-image-force over $z_0$, which is $q^2/(16\pi\varepsilon_0 z_0) = \qty{1.95e-14}{J}$. Lifting it by \qty{1}{mm} against gravity takes $mgh = \qty{2.9e-15}{J}$, so getting it off the metal is like lifting it by \qty{7}{mm}.
:::

So the printer moves its toner with fields, not with gravity or air. A field $E$ pulls the speck with $qE$, and to beat the image force it needs $E > F/q = \qty{8.3e5}{V/m}$, \qty{0.83}{V} on each micrometre. The printer moves toner onto the paper with a field of that order or stronger. Measured forces of toner on metal are often several times the image force, because the charge sits in patches near the point of contact and not at the centre [@schein1992]. The image model gives the order of the force and how it grows as the speck shrinks: $q$ goes as $z_0^3$ at a fixed charge per gram, so the force goes as $z_0^4$, the weight as $z_0^3$, and their ratio as $z_0$. Halving the size of the speck halves how many times its weight it clings with (@fig:grn-toner).

::: figure fig:grn-toner {fig=f4-11-toner width=1}
The speck of @ex:grn-toner. (a) The speck on the drum, its image $-q$ inside the metal (dashed), the charge on the metal (accent dots), and the force of the image, \qty{4.9e-9}{N}, against the weight, \qty{2.9e-12}{N}, drawn far too long. (b) The image force and the weight in newtons against the diameter of the speck, from \qty{2}{\micro m} to \qty{20}{\micro m}, at \qty{20}{\micro C/g}, on scales of powers of ten. Both lines rise, the image force as $d^4$ and the weight as $d^3$; at \qty{8}{\micro m} their ratio is $1700$ (dots).
:::

::: check chk:grn-poisson
1. Why must the extra potential added to meet the sheet have no charge above the sheet?
2. A charge $q$ sits \qty{1.0}{cm} above a grounded sheet. Within what distance of its foot lies half of the charge drawn into the sheet?
3. The speck of @ex:grn-toner is twice as far from the metal, its charge unchanged. How do the force and the work to pull it off change?
:::
