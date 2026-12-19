---
title: Exercises
---

::: exercise exr:gau-window {level=1 kind=computation}
A flat window of \qty{0.50}{m} by \qty{0.40}{m} is in a uniform field of \qty{150}{N/C}. The normal of the window makes an angle of \qty{35}{°} with the field. Find the flux through the window. At which angle is the flux largest, and at which angle is it zero?
:::

::: exercise exr:gau-sphere-inward {level=1 kind=computation}
On a sphere of radius \qty{0.25}{m} the field points straight toward the centre and has the size \qty{2.0e3}{N/C} at each point. Find the flux through the sphere and the charge inside it.
:::

::: exercise exr:gau-count-lines {level=1 kind=context}
You draw field lines as in @fig:gau-lines-count, with 12 lines for each nanocoulomb of charge. A closed curve round part of a drawing is crossed by 30 lines going out and 6 lines coming in. How much charge does it enclose? Could it enclose a charge of \qty{-1.0}{nC} as well as positive charges?
:::

::: exercise exr:gau-can {level=1 kind=computation}
A closed cylinder of radius \qty{0.10}{m} stands in a uniform field of \qty{300}{N/C}, with its axis along the field. Find the flux through each end and through the curved side, and the total flux.
:::

::: exercise exr:gau-off-centre {level=1 kind=context}
A point charge is at the centre of a sphere, and then you move it to a point halfway to the surface. Does the flux through the sphere change? Does the field on the sphere change? Can you still find the field on the sphere from Gauss's law with no other information?
:::

::: exercise exr:gau-edge-charge {level=2 kind=derivation}
A point charge $q$ sits at the middle of one edge of a cube, @fig:gau-exr-edge-charge. Find the flux through the whole surface of the cube. What is the flux through each of the two faces that contain the edge? Use the method of @ex:gau-cube-charge.
:::

::: figure fig:gau-exr-edge-charge {fig=e1-03-exr-edge-charge width=0.6}
A charge at the middle of an edge, shared by four cubes.
:::

::: exercise exr:gau-rho-r {level=2 kind=derivation}
The charge density of a ball of radius $R$ grows in proportion to the distance from the centre, $\rho = \rho_0 r/R$. (a) Find the total charge $Q$ by adding thin shells of area $4\pi r^2$ and thickness $\mathrm{d}r$. (b) Use Gauss's law to show that the field inside is $kQr^2/R^4$, and outside $kQ/r^2$, as in @fig:gau-ball-slab (a). (c) Take $\rho_0 = \qty{2.0e-6}{C/m^3}$ and $R = \qty{0.10}{m}$. Find $Q$ and the field at $r = R/2$ and at the surface.
:::

::: exercise exr:gau-thick-shell {level=2 kind=computation}
A thick shell has inner radius $a = \qty{0.10}{m}$ and outer radius $b = \qty{0.20}{m}$. A charge $Q = \qty{14}{nC}$ is spread evenly through its material, @fig:gau-exr-thick-shell. Find the field at the points $P_1$, $P_2$ and $P_3$, at $r = \qty{0.05}{m}$, \qty{0.15}{m} and \qty{0.30}{m}.
:::

::: figure fig:gau-exr-thick-shell {fig=e1-03-exr-thick-shell width=0.55}
A thick shell of charge and three points.
:::

::: exercise exr:gau-two-sheets {level=2 kind=computation}
Two large parallel sheets carry $\sigma_1 = \qty{3.0}{nC/m^2}$ and $\sigma_2 = \qty{-1.0}{nC/m^2}$, @fig:gau-exr-two-sheets. Use @eq:gau-plane and superposition to find the size and direction of the field in the regions I, II and III.
:::

::: figure fig:gau-exr-two-sheets {fig=e1-03-exr-two-sheets width=0.6}
Two charged sheets seen edge on.
:::

::: exercise exr:gau-wire-breakdown {level=2 kind=computation}
Air breaks down in a field of about \qty{3e6}{N/C} (Chapter 2). A long straight wire of radius \qty{1.0}{mm} is far from other bodies. What is the largest charge per length that the wire can hold before the air at its surface breaks down? Why do the wires of high voltage lines have a large diameter?
:::

::: exercise exr:gau-linear-field {level=2 kind=computation}
A cube of side $a = \qty{0.10}{m}$ has one face on the plane $x = 0$. In the region of the cube the field is $\mathbf{E} = E_1 (x/a)\,\hat{\mathbf{x}}$, with $E_1 = \qty{200}{N/C}$, @fig:gau-exr-linear-field. Find the flux through the cube and the charge inside it. Is the charge in one place, or spread out? Find the charge per volume.
:::

::: figure fig:gau-exr-linear-field {fig=e1-03-exr-linear-field width=0.6}
A field that grows along $x$, and a cube.
:::

::: exercise exr:gau-carnegie-day {level=2 kind=data}
Read the Table 5 values of the Carnegie curve, @fig:gau-carnegie: the lowest hourly mean is \qty{111.4}{V/m}, near 3 hours UT, and the highest is \qty{156.1}{V/m}, near 19 hours UT. Find the charge per area on the sea and the total charge of the Earth at each time, as in @est:gau-earth-charge. By how much does the charge of the Earth change during the day? The curve has its peak at the same universal time at every place on the oceans. What does that tell you about its cause?
:::

::: exercise exr:gau-mine-gravity {level=3 kind=derivation}
(a) Use the uniform Earth of @eq:gau-gravity to find by how much $g$ falls at the bottom of a mine with a depth of \qty{3.9}{km}. (b) In real mines $g$ grows a little with depth. Write $g(r) = GM(r)/r^2$, where $M(r)$ is the mass inside $r$, and show that $\mathrm{d}g/\mathrm{d}r = 4\pi G(\rho - \tfrac{2}{3}\bar\rho)$, where $\rho$ is the density at $r$ and $\bar\rho$ is the mean density inside $r$. (c) The rock near the surface has $\rho = \qty{2700}{kg/m^3}$, and the mean density of the Earth is \qty{5510}{kg/m^3}. Does $g$ grow or fall as you go down? By how much does it change in \qty{3.9}{km}? Compare with @fig:gau-earth-g.
:::

::: exercise exr:gau-disc-cone {level=3 kind=derivation}
A point charge $q$ is on the axis of a disc of radius $a$, at the distance $d$ from its centre, @fig:gau-exr-disc-cone. (a) Show that the solid angle of a cone with half angle $\theta$ is $\Omega = 2\pi(1 - \cos\theta)$, by adding thin rings on a sphere of radius 1. (b) Use @eq:gau-solid-angle to show that the flux through the disc is $\frac{q}{2\varepsilon_0}\left(1 - \frac{d}{\sqrt{d^2 + a^2}}\right)$. (c) What fraction of the total flux $q/\varepsilon_0$ goes through the disc when $d = a$? What happens when $d \to 0$, and why?
:::

::: figure fig:gau-exr-disc-cone {fig=e1-03-exr-disc-cone width=0.6}
A charge on the axis of a disc. The flux through the disc equals the flux through the cap of the sphere (dashed).
:::

## Talk about it

1. Gauss's law and Coulomb's law contain the same physics for charges at rest. Why does a book state both? When is each one the better tool?
2. A friend says: "Gauss's law shows that the field inside a closed surface with no charge inside is zero." Find the mistake. Which statement about the field does the law make, and which does it not make?
3. The Earth carries about \qty{6e5}{C} of negative charge, and yet a compass, a clock and your hair do not notice it. Why not?
