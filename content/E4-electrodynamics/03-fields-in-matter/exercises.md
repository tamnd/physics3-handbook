---
title: Exercises
---

## Polarization and bound charge

::: exercise exr:fim-radial {level=1 kind=derivation}
A ball of radius $a$ has the radial polarization $\mathbf{P} = P_0(r/a)\,\hat{\mathbf{r}}$, and no free charge. (a) Find $\rho_\mathrm{b}$ inside and $\sigma_\mathrm{b}$ on the surface, and show that the total bound charge is zero. (b) Use Gauss's law to find $\mathbf{E}$ inside and outside. (c) Show that $\mathbf{D}$ is zero everywhere. Why does the symmetry give this here, when the uniformly polarized sphere has $\mathbf{D} \ne 0$?
:::

::: exercise exr:fim-bar {level=2 kind=computation}
A cylinder of length $L$ and radius $R$ has a uniform polarization $\mathbf{P}$ along its axis, with no free charge (@fig:fim-exr-bar). (a) Where is the bound charge? (b) Show that the field at the centre is $-(\mathbf{P}/\varepsilon_0)\bigl(1 - L/\sqrt{L^2 + 4R^2}\bigr)$, using the field on the axis of a charged disc. (c) Find the factor in brackets for $L = R/10$, $L = 2R$ and $L = 10R$, and compare it with the factor $\tfrac13$ of a sphere. (d) A disc of an electret, \qty{1}{mm} thick and \qty{10}{mm} across, has $P = \qty{10}{\micro C/m^2}$, and no charge has settled on its faces. Find the field at its centre, and $D$ there.
:::

::: figure fig:fim-exr-bar {fig=e4-03-exr-bar width=0.9}
A cylinder of length $L$ and radius $R$ polarized along its axis, seen from the side. (a) The bound charge $+P$ on the top face and $-P$ on the bottom face, none on the curved side. (b) The factor $1 - L/\sqrt{L^2 + 4R^2}$ of the field at the centre against $L/2R$ on a log scale. It is near 1 for a thin disc and near 0 for a long bar, and the sphere's $\tfrac13$ is drawn as a level line.
:::

## D and the boundary conditions

::: exercise exr:fim-air-gap {level=1 kind=computation}
A sheet of glass \qty{1.0}{mm} thick with $\varepsilon_\mathrm{r} = 6$ lies on the lower plate of a capacitor of area \qty{100}{cm^2}. A layer of air \qty{0.20}{mm} thick is left between the glass and the upper plate. The plates are at \qty{1000}{V}. (a) Find $D$, and $E$ in the glass and in the air. (b) Find the free charge on the plates, the bound charge on each face of the glass, and the capacitance. (c) Compare with the glass filling the whole gap of \qty{1.0}{mm}. Air breaks down at about \qty{3}{MV/m}. What does the layer of air risk, and what does this say about the straws between the plates of the oil capacitor?
:::

::: exercise exr:fim-cable {level=2 kind=computation}
A cable has a wire of radius $a = \qty{1}{mm}$ inside a metal tube of inner radius $b = \qty{5}{mm}$. Between them are two layers of insulation: $\varepsilon_\mathrm{r} = 4$ from $a$ to $c = \qty{2}{mm}$, and $\varepsilon_\mathrm{r} = 2$ from $c$ to $b$ (@fig:fim-exr-cable). The wire carries the free charge $\lambda$ per length. (a) Find $\mathbf{D}$ and $\mathbf{E}$ in each layer. (b) Find the bound charge per area on the wire's surface, at $r = c$ and at $r = b$. (c) At \qty{10}{kV} between wire and tube, find the largest field in each layer, and compare with a cable of one layer. (d) Find the capacitance per length. Why do makers of cables for high voltage grade their insulation in this way?
:::

::: figure fig:fim-exr-cable {fig=e4-03-exr-cable width=0.9}
(a) The cross-section of the cable: the wire of radius $a$, an inner layer with $\varepsilon_\mathrm{r} = 4$ out to $c$, an outer layer with $\varepsilon_\mathrm{r} = 2$ out to $b$, and the tube. (b) The field against $r$ at \qty{10}{kV}, for the cable of two layers (solid), which reaches the same peak at $r = a$ and $r = c$, and for a cable of one layer (dashed).
:::

## Linear dielectrics

::: exercise exr:fim-cavity {level=2 kind=derivation}
A spherical hole of radius $a$ sits in a large block of a linear material with $\varepsilon_\mathrm{r}$, in which the field far from the hole is $E_0\hat{\mathbf{z}}$. (a) Write $V$ inside and outside as in @der:fim-dielectric-sphere, apply @eq:fim-potential-boundary, and derive @eq:fim-cavity. (b) Find the bound charge on the wall, and show that it is negative where $\cos\theta > 0$. (c) Find the field in the material just outside the hole at its poles and on its equator, for $\varepsilon_\mathrm{r} = 3$. Where is the field in the material largest? (d) Show that the result is the sphere of @eq:fim-dielectric-sphere with $\varepsilon_\mathrm{r}$ replaced by $1/\varepsilon_\mathrm{r}$, and explain why.
:::

::: exercise exr:fim-half-filled {level=2 kind=derivation}
A spherical capacitor has an inner sphere of radius $a = \qty{1.0}{cm}$ and an outer shell of radius $b = \qty{2.0}{cm}$. The lower half of the space between them is filled with oil, $\varepsilon_\mathrm{r} = 3$, and the upper half with air. (a) Guess that $\mathbf{E}$ is radial with the same size in both halves at the same $r$. Show that this meets the condition at the flat surface of the oil and the conditions on the two spheres. Why is the guess then the answer? (b) Find the free charge per area on the inner sphere in each half, for the charge $Q$ in total. (c) Find the capacitance, and compare with the capacitor in air. (d) Is $\mathbf{D}$ fixed here by the free charge and the symmetry, with nothing else?
:::

## Molecules and the local field

::: exercise exr:fim-cubic {level=3 kind=derivation}
Equal dipoles $p\hat{\mathbf{z}}$ sit on the points of a lattice, and the chosen one is at the origin. (a) For a simple cubic lattice, show that the dipoles inside a sphere about the origin make no field there. Use the field of each dipole from @eq:mpl-dipole-field, the reflection $z \to -z$ for the parts across $z$, and the equal sums of $x^2/r^5$, $y^2/r^5$ and $z^2/r^5$ over a cube. (b) For dipoles placed at random, show that the mean field at the origin is zero, from the mean of $3\cos^2\theta - 1$ over all directions. (c) Squash the lattice along $z$, so that the spacing is $0.9a$ along $z$ and $a$ along $x$ and $y$ (@fig:fim-exr-cubic). Find the field at the origin from the six nearest neighbours, in units of $p/(4\pi\varepsilon_0a^3)$, and compare with the term $P/3\varepsilon_0$ of @eq:fim-local-field in the same units. (d) The sum over all the dipoles inside a large sphere is $1.55\,p/(4\pi\varepsilon_0a^3)$. Is the local field of a squashed lattice larger or smaller than @eq:fim-local-field gives, and by how much?
:::

::: figure fig:fim-exr-cubic {fig=e4-03-exr-cubic width=0.9}
Dipoles pointing up on a lattice, seen from the side, with the chosen one at the centre (accent). (a) A cubic lattice: the two neighbours above and below push the centre's field up, the four at the sides pull it down, and the sum is zero. (b) The lattice squashed to $0.9a$ along the dipoles: the neighbours above and below are nearer, and the sum points up.
:::

::: exercise exr:fim-optical {level=2 kind=computation}
Liquid carbon tetrachloride at \qty{20}{°C} has the refractive index 1.4601 for yellow light [@haynes2016], and the molar volume \qty{96.50}{cm^3/mol}. (a) Use the Lorentz-Lorenz form of @eq:fim-clausius-mossotti, with $\varepsilon_\mathrm{r} = n^2$, to find the molar polarization at the frequency of light. (b) Compare it with the static value \qty{28.14}{cm^3/mol} from the vapour, and the optical $\varepsilon_\mathrm{r} = n^2$ with the static 2.238. (c) The molecule has no dipole moment. Which part of its polarization does not follow a field at \qty{5e14}{Hz}, and why?
:::

::: exercise exr:fim-water-fit {level=2 kind=data}
Use the data set `malmberg-water`, the measured permittivity of water at 21 temperatures from \qty{0.1}{°C} to \qty{99}{°C} [@malmberg1956]. (a) Fit $\varepsilon_\mathrm{r} = a + b/T$ by least squares, and find $a$, $b$ and the largest misfit. (b) Fix $a = 1.78$, the square of the refractive index, and fit $b$ by itself. Find the largest misfit now, and say at which ends the data lie above and below the curve. (c) Find how much $(\varepsilon_\mathrm{r} - 1.78)T$ falls from the first point to the last. The density falls by 4 % over the same range. If the turning part goes as $ngp^2/T$, by how much does Kirkwood's factor $g$ fall? (d) What does the result of (a) mean for the use of a good fit as evidence for a model?
:::
