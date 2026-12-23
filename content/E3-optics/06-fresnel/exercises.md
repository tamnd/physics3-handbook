---
title: Exercises
---

## Fields at a boundary

::: exercise exr:frs-sp-sort {level=1 kind=context}
Say whether each beam is s or p polarized at the surface that it meets. (a) Light from the sky reflects from a still, horizontal lake, and its field $\mathbf{E}$ is horizontal. (b) A laser beam moves in a horizontal plane and meets a vertical window, with $\mathbf{E}$ vertical. (c) The same beam with $\mathbf{E}$ horizontal. (d) A beam meets a window along its normal. What changes in this case?
:::

::: exercise exr:frs-trace {level=2 kind=computation}
Green light of \qty{532}{nm} in air meets water with $n = 1.3334$ at $30^\circ$. (a) Find the trace $\Lambda$ of the crests on the surface. (b) Find the angle $\theta_2$ and the wavelength in the water. (c) Show that the crests in the water keep in step with those in the air on the surface. (d) Show that the trace can never be shorter than the wavelength in air.
:::

::: exercise exr:frs-h-field {level=1 kind=computation}
Sunlight with $E_0 = \qty{1.01}{kV/m}$ falls along the normal on glass with $n = 1.5168$. (a) Find $H_0$ of the incident wave. (b) Find the amplitudes of $\mathbf{E}$ in the reflected and the transmitted waves. (c) At the instant when the incident field is largest, find the total fields $E$ and $H$ on each side of the surface. Check that both conditions of @eq:frs-boundary hold.
:::

## The coefficients

::: exercise exr:frs-diamond {level=1 kind=computation}
Diamond has $n = 2.417$. (a) Find $r$ and $R$ at normal incidence for light from air, and compare them with glass, $n = 1.5168$. (b) Explain why a cut diamond sparkles more than a glass copy. Use your answer to (a) and the critical angle of Chapter 2 (@sec:rfr-tir).
:::

::: exercise exr:frs-stokes {level=3 kind=derivation}
Let $r$ and $t$ be the coefficients for light from material 1 into material 2 at the angle $\theta_1$. Let $r'$ and $t'$ be those for light from 2 into 1 at the angle $\theta_2$ of Snell's law. (a) Use @eq:frs-normal to show that $r' = -r$ and $tt' + r^2 = 1$ at normal incidence. Check both with the numbers of @ex:frs-normal. (b) Stokes found the same relations without Maxwell's equations. Reverse the directions of the reflected and the transmitted waves of @fig:frs-exr-stokes. Each reversed wave meets the surface and splits again. Show that the reversed waves rebuild the reversed incident wave only if $r' = -r$ and $tt' + r^2 = 1$. (c) Check the relations with @eq:frs-s at an angle.

::: figure fig:frs-exr-stokes {fig=e3-06-exr-stokes width=1}
Stokes's argument. (a) An incident wave of amplitude 1 splits into a reflected wave $r$ and a transmitted wave $t$. (b) The same waves with their directions reversed. The reversed wave $r$ splits into $r^2$ and $rt$, and the reversed wave $t$ splits into $tt'$ and $tr'$. Time reversal asks for the reversed incident wave and nothing else.
:::
:::

::: exercise exr:frs-45 {level=3 kind=derivation}
(a) Show that $r_\mathrm{p} = -r_\mathrm{s}^2$ at $\theta_1 = 45^\circ$, for any two materials and with $\theta_2$ from Snell's law. So $R_\mathrm{p} = R_\mathrm{s}^2$ at this angle. (b) Check this with glass, $n = 1.5168$, where $\theta_2 = 27.787^\circ$. (c) A student measures $R_\mathrm{s}$ and $R_\mathrm{p}$ at $45^\circ$ to test her detector. Explain why the test works for any glass, even when she does not know $n$.
:::

## Reflectance and transmittance

::: exercise exr:frs-energy-p {level=2 kind=derivation}
Use @eq:frs-p and @eq:frs-rt to show that $R_\mathrm{p} + T_\mathrm{p} = 1$. Check it for glass at $60^\circ$, where $\theta_2 = 34.817^\circ$, $r_\mathrm{p} = 0.03962$ and $t_\mathrm{p} = 0.63316$.
:::

::: exercise exr:frs-t-large {level=1 kind=computation}
Light in glass, $n = 1.5168$, meets the surface to air along the normal. (a) Find $t'$ and explain why the field in the air is larger than the field in the glass. (b) Find $T'$ and show that it equals $T$ for light from air into glass. (c) At $40^\circ$ in the glass, $\theta_2 = 77.156^\circ$ and $t'_\mathrm{p} = 2.10645$. Find $T'_\mathrm{p}$.
:::

::: exercise exr:frs-window {level=2 kind=computation}
Double glazing has two sheets of glass with $n = 1.5168$, with air between them (@fig:frs-exr-window). Light meets it along the normal. (a) Leave out the bounces between surfaces, and find the fraction that passes all four surfaces. (b) With all the bounces, $N$ sheets pass $T_N = (1 - R)/(1 + (2N - 1)R)$, where $R$ is the reflectance of one surface. Find $T_2$ and the fraction that the window reflects. (c) A room is lit at \qty{300}{lx}, and the street at night at \qty{2}{lx}. Compare the light of the image of the room on the window with the light that comes from the street.

::: figure fig:frs-exr-window {fig=e3-06-exr-window width=0.8}
Double glazing seen from the side: two sheets of glass with an air gap between them. A beam meets the first sheet along the normal, but the figure tilts it so that the beams stand apart. At each of the four surfaces part of the light reflects, and part of the reflected light bounces back again.
:::
:::

::: exercise exr:frs-sunset {level=2 kind=computation}
Sunlight falls on a calm lake, $n = 1.3334$. (a) With the Sun high, the light meets the water at $30^\circ$ from the normal, and $\theta_2 = 22.023^\circ$. Find $R_\mathrm{s}$, $R_\mathrm{p}$ and the reflectance for unpolarized light. (b) At sunset the light meets the water at $85^\circ$, and $\theta_2 = 48.341^\circ$. Do the same. (c) How many times brighter is the reflection at sunset, for the same sunlight on a surface facing the Sun? Find the degree of polarization of the reflected light in each case.
:::

::: exercise exr:frs-plates {level=2 kind=computation}
A stack of $N$ plates of glass, $n = 1.5168$, stands in a beam at normal incidence, with air between the plates (@fig:frs-exr-plates). (a) Sum the series of bounces inside one plate, and show that it passes $(1 - R)/(1 + R)$. (b) With all the bounces, the stack passes $T_N = (1 - R)/(1 + (2N - 1)R)$. Find $T_N$ for $N = 1$, 2, 4 and 8, and compare with $(1 - R)^{2N}$. (c) How many plates halve the light, with and without the bounces?

::: figure fig:frs-exr-plates {fig=e3-06-exr-plates width=0.8}
A stack of four glass plates in a beam. Each of the eight surfaces reflects part of the light. Some of the reflected light bounces back toward the sensor and adds to the light that passes. The figure tilts the beam so that the beams stand apart.
:::
:::

## Brewster's angle

::: exercise exr:frs-brewster-pairs {level=1 kind=computation}
(a) Find Brewster's angle for light from water, $n = 1.333$, into glass, $n = 1.517$, and for light from the glass into the water. Show that the two angles add to $90^\circ$. (b) Find Brewster's angle for light from air on diamond, $n = 2.417$. (c) Explain why no angle exists at which a surface reflects no s light.
:::

::: exercise exr:frs-brewster-proof {level=2 kind=derivation}
(a) Use Snell's law to show that $\sin\theta_2 = \cos\theta_1$ when $\tan\theta_1 = n_2/n_1$. Then show from @eq:frs-p, without the tangent law, that $r_\mathrm{p} = 0$ at this angle. (b) Show that $t_\mathrm{p} = n_1/n_2$ at Brewster's angle. (c) Use @eq:frs-rt to show that $T_\mathrm{p} = 1$, as it must be.
:::

::: exercise exr:frs-sunglasses {level=2 kind=context}
The Sun stands $20^\circ$ above the horizon over a calm lake, $n = 1.3334$, so its light meets the water at $70^\circ$ from the normal, and $\theta_2 = 44.808^\circ$. (a) Find $R_\mathrm{s}$, $R_\mathrm{p}$ and the degree of polarization of the glare. (b) Ideal polarized sunglasses pass the vertical field. What fraction of the glare do they remove? (c) Compare with the glare at Brewster's angle, and say at what height of the Sun the glasses work best.
:::

::: exercise exr:frs-brewster-window {level=2 kind=computation}
The window of a helium-neon laser is a plate of N-BK7, \qty{3.0}{mm} thick, with $n = 1.51509$ at \qty{632.8}{nm} (@fig:frs-exr-brewster-window). (a) Find Brewster's angle and the angle of the beam inside the plate. (b) Find $R_\mathrm{s}$ at each surface. The tube has two windows, and the light passes each window twice in a round trip. What fraction of the s light survives one round trip? (c) Use @eq:rfr-plate to find how far the plate shifts the beam sideways.

::: figure fig:frs-exr-brewster-window {fig=e3-06-exr-brewster-window width=0.8}
A plate of thickness $t$ in a laser beam at Brewster's angle. The beam refracts at $\theta_2$ inside, leaves parallel to its first direction, and is shifted sideways by $s$. The p light passes both surfaces in full, and part of the s light reflects at each.
:::
:::

::: exercise exr:frs-pile-derive {level=3 kind=derivation}
(a) Two layers that absorb nothing pass $T_1$ and $T_2$ and reflect $R_1 = 1 - T_1$ and $R_2 = 1 - T_2$. Add the powers of all the bounces between them, and show that together they pass $T_1T_2/(1 - R_1R_2)$. (b) Show that $m$ surfaces, each with the reflectance $R$, pass $(1 - R)/(1 + (m - 1)R)$. Use induction on $m$. With $m = 2N$ this is @eq:frs-pile. (c) How many plates at Brewster's angle for glass, with $R_\mathrm{s} = 0.1553$, give the transmitted light the degree of polarization 0.9?
:::

## Inside total reflection

::: exercise exr:frs-tir-water {level=1 kind=computation}
Light in water, $n = 1.3334$, meets the surface to air at $60^\circ$. (a) Check that the light reflects totally. (b) Find $\delta_\mathrm{s}$, $\delta_\mathrm{p}$ and their difference $\Delta$ from @eq:frs-tir-phase. (c) Check $\Delta$ with @eq:frs-tir-delta.
:::

::: exercise exr:frs-rhomb-silica {level=2 kind=computation}
A rhomb of fused silica, $n = 1.4570$, is meant to turn linear light into circular light. (a) Find the largest difference $\Delta$ that one total reflection can give, and the angle at which it occurs. (b) Explain why two reflections cannot give $90^\circ$. (c) Find the angles at which three reflections, each with $\Delta = 30^\circ$, give $90^\circ$. Which of the two would you choose for a short prism?
:::

::: exercise exr:frs-tirf {level=2 kind=context}
A microscope for total internal reflection fluorescence lights a cell from below through the cover glass, $n = 1.518$ (@fig:frs-exr-tirf). The cell lies in water, $n = 1.333$, and the light has \qty{488}{nm}. (a) Find the critical angle from the glass into the water. (b) At $65^\circ$, find the length in which the irradiance in the water falls by $e$. (c) What fraction of the irradiance at the glass is left \qty{100}{nm} and \qty{1}{\micro m} into the water? Explain why the microscope sees the base of the cell and not its inside.

::: figure fig:frs-exr-tirf {fig=e3-06-exr-tirf width=0.8}
A cell on a cover glass, seen from the side and not to scale. Light meets the surface from the glass to the water beyond the critical angle and reflects totally. The evanescent field lights only a thin layer of the water, in which the base of the cell lies.
:::
:::

::: exercise exr:frs-fingerprint {level=2 kind=context}
A fingerprint reader shines light through a glass prism, $n = 1.52$, at the face where the finger rests, at $45^\circ$ from the normal (@fig:frs-exr-fingerprint). A camera sees the reflected light. (a) Find the critical angle of the glass against air, and against skin with $n = 1.40$. Which parts of the face reflect totally? (b) Find the decay length of the field in the air for light of \qty{550}{nm}. (c) The valleys between the ridges are about \qty{50}{\micro m} deep. Use @eq:frs-ftir to show that no light crosses them. Explain why the ridges show dark in the picture.

::: figure fig:frs-exr-fingerprint {fig=e3-06-exr-fingerprint width=0.8}
A finger on the face of a prism, seen from the side and not to scale. Light meets the face at $45^\circ$. Under a valley of the skin it reflects totally toward the camera. Under a ridge the skin touches the glass, and the light enters the skin.
:::
:::

## Lab: Brewster's angle from a screen

::: exercise exr:frs-lab-height {level=2 kind=computation}
In the lab of @sec:frs-brewster-lab a reader stands at $x = \qty{50.0}{cm}$ and finds the reflection darkest at $h = \qty{33.0}{cm}$. (a) Find $n$ and $\theta_\mathrm{B}$. (b) Her heights scatter by \qty{2.0}{cm} from one reading to the next. How many readings does she need for an error of 0.02 in $n$? (c) Why should the readings come from above and from below in turn?
:::
