---
title: Triple integrals
---

Half fill a glass with strong salt water, and pour fresh water slowly on top. An egg sinks through the fresh water and stops halfway, because the salt water below is denser. No single density describes what is in the glass, so its mass is not a density times a volume. You must cut the water into small pieces and add their masses. A plate had two directions, and a solid has three: the element gets one more side, and the sum gets one more integral sign. This section sets up the triple integral for a mass and reads its limits from a picture. It then finds the centre of mass of a cone from its slices.

## The mass of a block

The density $\rho$ of a body, in $\mathrm{kg/m^3}$, can change from point to point. Air is denser at the floor than at the ceiling, and the rock of the Earth is denser at depth. Cut the solid into small boxes with sides $\mathrm{d}x$, $\mathrm{d}y$ and $\mathrm{d}z$ (@fig:mul-block-box). The volume of one box is the **volume element**
$$ \mathrm{d}V = \mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z , $$ {#eq:mul-volume-element}
the volume of one small piece of a solid, written in the coordinates that describe the solid. The mass of the box is $\mathrm{d}m = \rho\,\mathrm{d}V$. The mass of the solid is the sum over all boxes, the triple integral over the region $W$ that the solid fills:
$$ M = \iiint_W \rho\,\mathrm{d}V . $$ {#eq:mul-solid-mass}
The centre of mass and the moment of inertia follow as on a plate. The height of the centre of mass is $z_\mathrm{cm} = (1/M)\iiint_W z\,\rho\,\mathrm{d}V$, and the same with $x$ and $y$. For the moment of inertia about the $z$ axis, each box counts with the square of its distance from the axis. That square is $x^2 + y^2$, whatever the height of the box:
$$ I = \iiint_W \left(x^2 + y^2\right) \rho\,\mathrm{d}V . $$ {#eq:mul-solid-inertia}

::: figure fig:mul-block-box {fig=f3-04-block-box width=0.85}
A block cut into small boxes. One box at $(x, y, z)$ with the sides $\mathrm{d}x$, $\mathrm{d}y$ and $\mathrm{d}z$ is the volume element $\mathrm{d}V$ (accent). Its distance from the $z$ axis is $\sqrt{x^2 + y^2}$ (dashed), whatever its height.
:::

## Three integrals in a row

Count the sugar cubes in a full box: so many in a column, so many columns in a slab, so many slabs. A triple integral does the same with three integrals of one variable, one inside the other. For the block $0 \le x \le a$, $0 \le y \le b$, $0 \le z \le H$:
$$ M = \int_0^a \int_0^b \int_0^H \rho(x, y, z)\,\mathrm{d}z\,\mathrm{d}y\,\mathrm{d}x . $$
The inner integral adds the boxes of one thin column at fixed $x$ and $y$. The middle one adds the columns of one slab at fixed $x$. The outer one adds the slabs. For a body of finite mass the six possible orders give the same result, as in two dimensions. Choose the one that makes the work short.

::: example ex:mul-brine-tank (Salt water in a tank)
A tank with a base of $a = \qty{2.0}{m}$ by $b = \qty{1.0}{m}$ holds salt water to the depth $H = \qty{1.5}{m}$. The salt has settled. The density grows evenly with the depth $z$ below the surface, from $\rho_0 = \qty{1000}{kg/m^3}$ at the top to $\rho_1 = \qty{1100}{kg/m^3}$ at the bottom: $\rho = \rho_0 + (\rho_1 - \rho_0)\,z/H$. Find the mass of the water and the depth of its centre of mass (@fig:mul-brine-tank).

*Estimate.* The mean density is near \qty{1050}{kg/m^3} and the volume is \qty{3}{m^3}, so the mass is near \qty{3000}{kg}. The heavier water at the bottom puts the centre of mass a little below the middle depth, \qty{0.75}{m}.

*Mass.* The density depends only on $z$, so the two outer integrals give the area $ab$ of the base, and
$$ M = ab \int_0^H \left(\rho_0 + (\rho_1 - \rho_0)\frac{z}{H}\right) \mathrm{d}z = ab H \frac{\rho_0 + \rho_1}{2} , $$
so $M = ab H (\rho_0 + \rho_1)/2 = \qty{3150}{kg}$.

*Centre of mass.* The integral of $z\rho$ over the volume is $ab \int_0^H \left(\rho_0 z + (\rho_1 - \rho_0) z^2/H\right) \mathrm{d}z = ab H^2 \left(\rho_0/2 + (\rho_1 - \rho_0)/3\right)$. Divide by $M$:
$$ z_\mathrm{cm} = H\,\frac{\rho_0/2 + (\rho_1 - \rho_0)/3}{(\rho_0 + \rho_1)/2} = \qty{0.762}{m} . $$

*Check.* For a uniform density the formula gives $H/2$. The settled salt moves the centre of mass \qty{0.012}{m} down, less than 1 percent of the depth, because the density changes by only 10 percent. The two outer integrals gave only the area of the base. When the integrand depends on one coordinate, a triple integral is a sum over slabs, with one variable.
:::

::: figure fig:mul-brine-tank {fig=f3-04-brine-tank width=1}
(a) The tank of @ex:mul-brine-tank, with a thin slab at the depth $z$ and the thickness $\mathrm{d}z$ (accent), shaded darker where the water is denser. (b) The density against the depth, a straight line from \qty{1000}{kg/m^3} to \qty{1100}{kg/m^3}. The centre of mass is at \qty{0.762}{m} (accent dot), below the middle depth of \qty{0.75}{m} (dashed).
:::

## Limits in three dimensions

When the region is not a box, the limits come from the picture, one integral at a time. Take the corner of a cube cut off by a slanted plane: the tetrahedron $x \ge 0$, $y \ge 0$, $z \ge 0$, $x + y + z \le a$ (@fig:mul-tetrahedron). Choose the order $z$, then $y$, then $x$. A column at fixed $x$ and $y$ starts on the floor, $z = 0$, and ends on the slanted face, $z = a - x - y$. The slab at fixed $x$ stands on a strip of the floor. The strip runs from $y = 0$ to the line where the slanted face meets the floor, $y = a - x$. The slabs go from $x = 0$ to $x = a$. So
$$ V = \int_0^a \int_0^{a - x} \int_0^{a - x - y} \mathrm{d}z\,\mathrm{d}y\,\mathrm{d}x = \int_0^a \int_0^{a - x} (a - x - y)\,\mathrm{d}y\,\mathrm{d}x = \int_0^a \frac{(a - x)^2}{2}\,\mathrm{d}x = \frac{a^3}{6} . $$ {#eq:mul-tetrahedron}
The rule is the one of @sec:mul-double, with one more level. The innermost limits may contain the two outer variables, the middle limits only the outer variable, and the outer limits are numbers. The tetrahedron has a sixth of the volume of the cube of side $a$ round it.

::: figure fig:mul-tetrahedron {fig=f3-04-tetrahedron width=0.85}
The tetrahedron $x + y + z \le a$ in the first corner of space. A column at fixed $x$ and $y$ (accent) runs from the floor to the slanted face, $z = a - x - y$. Its foot lies in the triangle of the floor under the line $y = a - x$ (dashed). The centre of mass is at $(a/4, a/4, a/4)$ (dot).
:::

The centre of mass of this tetrahedron needs only one integral. The slice at the height $z$ is a right triangle with both legs $a - z$, so its area is $(a - z)^2/2$, and
$$ \iiint_W z\,\mathrm{d}V = \int_0^a z\,\frac{(a - z)^2}{2}\,\mathrm{d}z = \frac{a^4}{24} . $$
Divide by the volume $a^3/6$: $z_\mathrm{cm} = a/4$. The tetrahedron looks the same from each of the three axes, so its centre of mass is at $(a/4, a/4, a/4)$. School geometry gave the area of the slice, and only one integral was left. This is often the shortest way through a triple integral: find the area of the slice, then add the slices.

## Slices of a cone

Hold an ice cream cone, filled to its rim and cut flat, with its point down. How high up is its centre of mass? Slices answer this too. The cone has the height $h$ and a base of radius $R$. Put the $z$ axis along its axis, with the apex at $z = 0$ and the base at $z = h$ (@fig:mul-cone-slices). The slice at the height $z$ is a disc of radius $Rz/h$, so the volume of the slice of thickness $\mathrm{d}z$ is $\pi (Rz/h)^2\,\mathrm{d}z$. The double integral over the slice is the area of a disc, which @sec:mul-polar found. Chapter 3 used the same slices (@sec:itg-elements), with their area from school geometry. Here each slice is itself a double integral.

::: example ex:mul-cone (The centre of mass of a cone)
A uniform solid cone has the height $h = \qty{0.30}{m}$ and a base of radius $R = \qty{0.10}{m}$. Find its volume and the height of its centre of mass above the apex.

*Estimate.* The cone is narrow at the apex and wide at the base, so most of its volume is near the base. The centre of mass is above the middle height, $h/2 = \qty{0.15}{m}$.

*Volume.* Add the slices:
$$ V = \int_0^h \pi \frac{R^2 z^2}{h^2}\,\mathrm{d}z = \frac{\pi R^2 h}{3} , $$
so $V = \pi R^2 h/3 = \qty{3.14e-3}{m^3}$, a third of the cylinder round the cone.

*Centre of mass.* The integral of $z$ over the volume is $\int_0^h z\,\pi R^2 z^2/h^2\,\mathrm{d}z = \pi R^2 h^2/4$. Divide by the volume:
$$ z_\mathrm{cm} = \frac{\pi R^2 h^2/4}{\pi R^2 h/3} = \frac{3h}{4} = \qty{0.225}{m} . $$

*Check.* The centre of mass is \qty{0.225}{m} above the apex, which is \qty{0.075}{m} below the base, a quarter of the height. It does not depend on $R$: to make a cone wider stretches every slice by the same factor, and the balance along the axis stays as it was. The area of the slice grows as $z^2$, so the wide slices near the base count most. That is why $3h/4$ is above the middle, as the estimate said.
:::

::: figure fig:mul-cone-slices {fig=f3-04-cone-slices width=0.85}
A solid cone of height $h$ standing on its apex, cut into discs. The disc at the height $z$ has the radius $Rz/h$ and the thickness $\mathrm{d}z$ (accent). The centre of mass is at $3h/4$ above the apex (accent dot), above the middle height $h/2$ (dashed).
:::

The slices also give the moment of inertia of the cone about its axis. A thin disc of mass $\mathrm{d}m$ and radius $s$ has the moment of inertia $\tfrac12 s^2\,\mathrm{d}m$, from @ex:mul-disc-ring. With $s = Rz/h$ and $\mathrm{d}m = \rho\pi s^2\,\mathrm{d}z$, the sum of the slices is $\tfrac12\rho\pi R^4 h/5$, and with the mass $M = \rho\pi R^2 h/3$ it becomes $I = \tfrac{3}{10} MR^2$. A cylinder of the same mass and radius has $\tfrac12 MR^2$. The cone turns more easily, because more of its mass is near the axis.

## What a grid costs

A cone has slices of known area. A bone or an engine block has not, and there a computer adds the boxes one by one. A grid with 100 boxes along each side has $10^6$ boxes, and one with 1000 has $10^9$. Each time you halve the size of the box, the work grows eight times. So use any symmetry that the body has. In coordinates that fit it, the triple integral falls to one or two integrals, and the computer is needed only for the density. @sec:mul-cylindrical-spherical brings in those coordinates.

::: check chk:mul-triple
1. A cube of side $a$ has the density $\rho = \rho_0 (1 + z/a)$. Find its mass and $z_\mathrm{cm}$.
2. Write the volume of the tetrahedron of @eq:mul-tetrahedron in the order $x$, then $y$, then $z$, with the limits of each integral.
3. A cone stands on its base, apex up. How high is its centre of mass above the base? Then cut a uniform half ball of radius $R$ into slices parallel to its flat face, and show that its centre of mass is $3R/8$ above that face.
:::
