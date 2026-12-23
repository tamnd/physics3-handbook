---
title: Reflectance and transmittance
---

A sheet of glass passes the field $t = 0.795$ of the incident light at normal incidence, and $t^2$ is only 0.63. Yet a window looks almost clear, and a light meter behind it reads about 92 percent. Where is the rest of the power? A detector and an eye respond to power, not to the field, and this section turns the Fresnel coefficients into fractions of power.

## Fractions of power

::: definition def:frs-reflectance (Reflectance and transmittance)
The **reflectance** $R$ of a surface is the fraction of the incident power that the reflected wave carries away. The **transmittance** $T$ is the fraction that the transmitted wave carries into the second material. For a surface that absorbs nothing, $R + T = 1$.
:::

The irradiance of a wave in a material follows from @eq:emw-intensity, $I = E_0B_0/(2\mu_0)$. With $B_0 = nE_0/c$ it is
$$ I = \tfrac{1}{2}\,n\,\varepsilon_0 c\,E_0^2 . $$ {#eq:frs-irradiance}
At equal fields, a wave in glass carries 1.5 times the power of a wave in air, because its magnetic field is 1.5 times stronger.

The irradiance is a power for each unit of area at a right angle to the beam, and a beam that meets the surface at a slant spreads over a larger patch of it (@fig:frs-beam-area). Take a patch of the surface with the area $A$. The incident and the reflected beams that use it have the width $A\cos\theta_1$ across the beam, and the transmitted beam has the width $A\cos\theta_2$.

::: figure fig:frs-beam-area {fig=e3-06-beam-area width=0.8}
A beam meets the boundary at $\theta_1$ and lights a patch of the area $A$. The incident and the reflected beams have the cross-section $A\cos\theta_1$, and the transmitted beam has $A\cos\theta_2$. In glass the transmitted beam is wider than the incident beam, because $\theta_2 < \theta_1$.
:::

::: derivation der:frs-energy (Reflectance and transmittance from the coefficients)
The power of each beam is its irradiance times its cross-section. With @eq:frs-irradiance,
$$ P_\mathrm{I} = \tfrac12 n_1\varepsilon_0 c\,E_\mathrm{I}^2\,A\cos\theta_1 , \quad P_\mathrm{R} = \tfrac12 n_1\varepsilon_0 c\,E_\mathrm{R}^2\,A\cos\theta_1 , \quad P_\mathrm{T} = \tfrac12 n_2\varepsilon_0 c\,E_\mathrm{T}^2\,A\cos\theta_2 . $$
Divide by $P_\mathrm{I}$. The factors $\tfrac12\varepsilon_0 cA$ cancel, and
$$ R = r^2 , \qquad T = \frac{n_2\cos\theta_2}{n_1\cos\theta_1}\,t^2 , $$ {#eq:frs-rt}
for each polarization. To check $R + T = 1$ for s light, write $a = n_1\cos\theta_1$ and $b = n_2\cos\theta_2$. Then $r_\mathrm{s} = (a - b)/(a + b)$, $t_\mathrm{s} = 2a/(a + b)$, and
$$ R_\mathrm{s} + T_\mathrm{s} = \frac{(a - b)^2 + (b/a)(2a)^2}{(a + b)^2} = \frac{a^2 - 2ab + b^2 + 4ab}{(a + b)^2} = 1 . $$
@exr:frs-energy-p does the same for p light.
:::

At normal incidence both polarizations give
$$ R = \left(\frac{n_1 - n_2}{n_1 + n_2}\right)^2 , \qquad T = \frac{4n_1n_2}{(n_1 + n_2)^2} . $$ {#eq:frs-normal-rt}
The reflectance does not change when $n_1$ and $n_2$ change places. Glass with $n = 1.5168$ reflects $0.20534^2 = 0.04216$ of the light at each face, from either side. Water with $n = 1.3334$ reflects 0.02042, and diamond with $n = 2.417$ reflects 0.172. The field $t' = 1.20534$ that leaves glass into air now gives $T' = 1.20534^2/1.5168 = 0.95784$, the same as from air into glass. The larger field in the air comes with a smaller index, so it carries no extra power.

## Reflectance against the angle

@fig:frs-reflectance draws $R_\mathrm{s}$ and $R_\mathrm{p}$ for glass and for water. Near the normal the two are close to each other, and they change little up to about $30^\circ$. Beyond that, $R_\mathrm{s}$ grows steadily, while $R_\mathrm{p}$ falls to zero and then rises. At grazing incidence both reach 1. Unpolarized light carries half of its power in each part, so its reflectance is the mean, $\tfrac12(R_\mathrm{s} + R_\mathrm{p})$.

::: figure fig:frs-reflectance {fig=e3-06-reflectance width=1}
The reflectances $R_\mathrm{s}$ and $R_\mathrm{p}$ and their mean for unpolarized light, against the angle of incidence $\theta_1$, for light from air. (a) Glass with $n = 1.5168$: 0.042 at normal incidence, $R_\mathrm{p} = 0$ at $56.6^\circ$, and 1 at grazing. (b) Water with $n = 1.3334$: 0.020 at normal incidence and $R_\mathrm{p} = 0$ at $53.1^\circ$. The dots mark the angles of the worked examples.
:::

The light that a surface reflects at a slant is therefore partly polarized, with more s than p. A horizontal surface has a vertical plane of incidence, and the field of s light is horizontal. So the glare from a road or a lake is mostly polarized along the horizontal, as @sec:pol-nature found.

::: example ex:frs-water60 (Sunlight on a lake at 60 degrees)
Unpolarized sunlight meets a lake with $n = 1.3334$ at $60^\circ$ from the normal. Find $R_\mathrm{s}$, $R_\mathrm{p}$ and the reflectance for unpolarized light, and the degree of polarization of the reflected light.

*Estimate.* $60^\circ$ is close to the angle at which $R_\mathrm{p}$ vanishes, so the glare should be almost all s light. At normal incidence water reflects 2 percent, so expect a few percent here.

*Solution.* Snell's law gives $\sin\theta_2 = 0.86603/1.3334$, so $\theta_2 = 40.503^\circ$. @eq:frs-s and @eq:frs-p give $r_\mathrm{s} = -0.33945$ and $r_\mathrm{p} = 0.06564$. So $R_\mathrm{s} = 0.11522$ and $R_\mathrm{p} = 0.00431$, and unpolarized light has $R = 0.0598$. The degree of polarization of @sec:pol-states is
$$ P = \frac{R_\mathrm{s} - R_\mathrm{p}}{R_\mathrm{s} + R_\mathrm{p}} = \frac{0.11091}{0.11953} = 0.928 . $$

*Check.* The answers agree with @fig:frs-reflectance (b). Sunglasses that pass only the vertical field remove 96 percent of this glare.
:::

## Windows by day and by night

A window has two faces, and light bounces between them. A pane is much thicker than the length over which sunlight or lamplight keeps its phase, so the powers of the bounced beams add, not their fields. Chapter 7 treats thin films, where the fields add. At normal incidence a fraction $(1 - R)^2$ passes both faces at once. A fraction $(1 - R)^2R^2$ passes after one bounce inside, and so on. The sum of this series is
$$ T_\text{sheet} = \frac{(1 - R)^2}{1 - R^2} = \frac{1 - R}{1 + R} , \qquad R_\text{sheet} = \frac{2R}{1 + R} . $$ {#eq:frs-sheet}
For glass, $T_\text{sheet} = 0.919$ and $R_\text{sheet} = 0.081$. A window passes about 92 percent of the light and reflects about 8 percent, by day and by night.

So why is a window a mirror at night? A lit room has an illuminance of a few hundred lux, and the window sends about 8 percent of its light back to you. By day the street outside is lit by some ten thousand lux, and 92 percent of its light comes through. The faint image of the room is lost in the bright street. But at night the street is dark, and the same 8 percent of the room is now the brightest thing on the glass. The reflection does not grow stronger, but the light that hid it is gone.

The sheet of @fig:frs-predict reflects $R_\text{sheet} = 0.081$ along the normal. At $85^\circ$ the first face on its own reflects 0.61 of unpolarized light, the mean of $R_\mathrm{s} = 0.737$ and $R_\mathrm{p} = 0.492$. With both faces and the bounces, @eq:frs-sheet for each polarization gives about 0.75. The image at grazing incidence is about nine times brighter than the image along the normal.

## Many surfaces

Every surface between air and glass costs about 4 percent of the light. A camera lens has many of them, and the losses multiply.

::: example ex:frs-lens (A camera lens of eight surfaces)
A camera lens has four glass elements in air, with $n = 1.5168$, so the light crosses eight surfaces near the normal. What fraction of the light reaches the sensor? Each surface of a coated lens reflects only 0.5 percent. What fraction passes then?

*Estimate.* Eight losses of 4 percent take away about a third of the light.

*Solution.* Each surface passes $1 - R = 0.95784$. Leave out the light that bounces back and forth between the surfaces, because little of it reaches the sensor in the right place. Then $(0.95784)^8 = 0.708$. With the coating, $(0.995)^8 = 0.961$.

*Check.* The uncoated lens loses about 29 percent, close to the estimate. The lost light does not vanish, since part of it bounces between the surfaces and reaches the sensor as a haze and as ghost images of bright lamps. Chapter 7 explains how a thin coating cuts the reflection of each surface.
:::

::: check chk:frs-energy
1. Find the reflectance at normal incidence of a surface between water, $n = 1.333$, and glass, $n = 1.517$.
2. At $45^\circ$ glass has $R_\mathrm{s} = 0.0960$ and $R_\mathrm{p} = 0.0092$. Find the reflectance for unpolarized light.
3. How can the transmission coefficient $t$ be larger than 1 while the transmittance $T$ stays below 1?
4. Double glazing has two sheets of glass. Estimate the fraction of the light that it reflects at normal incidence, and say why the image of a room is stronger in it at night.
:::
