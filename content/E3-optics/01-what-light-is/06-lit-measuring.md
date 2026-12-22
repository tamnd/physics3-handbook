---
title: How much light
---

A lamp box says "800 lm", and the light sensor of a phone says "300 lx". Neither number is a power in watts. Both come from photometry, the measurement of light as the eye sees it. This section connects these units to the irradiance of @sec:lit-em-wave and gives the two laws that set how much light falls on a surface.

## Radiometry and photometry

Radiometry measures light as energy. Its quantities are the power of a source in watts, and the irradiance of @def:lit-irradiance in watts per square metre. A detector that responds equally to all wavelengths measures them.

The eye does not respond equally. A watt of green light looks much brighter than a watt of red light, and a watt of infrared light gives no sight at all. Photometry weights the power at each wavelength by the response of a standard eye. The **luminous efficiency function** $V(\lambda)$ gives this weight (@fig:lit-vlambda). It is 1 at \qty{555}{nm}, in the green, and it falls to 0.107 at \qty{650}{nm} and to 0.038 at \qty{450}{nm}. The function is a mean over many observers with normal vision in bright light, which the CIE set in 1924 [@cie2019].

::: figure fig:lit-vlambda {fig=e3-01-vlambda width=0.9}
The luminous efficiency function $V(\lambda)$ of the eye in bright light, from 360 to \qty{830}{nm} [@cie2019]. The points mark the wavelengths of a red pointer (\qty{650}{nm}), the yellow light of sodium (\qty{589}{nm}), a green pointer (\qty{532}{nm}) and the peak (\qty{555}{nm}). Each label gives the luminous efficacy $K_\mathrm{cd} V(\lambda)$ of light of that one wavelength.
:::

The photometric quantities match the radiometric ones, with the lumen in place of the watt:

- The **luminous flux** $\Phi_\mathrm{v}$ of a source, in lumens (lm), matches its power.
- The **illuminance** $E_\mathrm{v}$ on a surface, in lux ($\mathrm{lx} = \mathrm{lm/m^2}$), matches the irradiance.
- The **luminous intensity** $I_\mathrm{v}$ of a source in a direction, in candelas ($\mathrm{cd} = \mathrm{lm/sr}$), is the luminous flux in each unit of solid angle. A candle gives about one candela.

The index v, for visual, tells these quantities from the radiometric ones. The candela is one of the seven base units of the SI [@bipm2019]. Its definition fixes the link between the two systems at one frequency.

::: definition def:lit-luminous-efficacy (Luminous efficacy)
The **luminous efficacy** of light is the ratio of its luminous flux to its power, in lumens per watt. For light of one wavelength $\lambda$ it is
$$ K = K_\mathrm{cd}\,V(\lambda) , \qquad K_\mathrm{cd} = \qty{683}{lm/W} , $$ {#eq:lit-efficacy}
where $K_\mathrm{cd}$ is the luminous efficacy of light of the frequency \qty{540}{THz}, fixed by the SI. The illuminance of light of one wavelength is then $E_\mathrm{v} = K_\mathrm{cd} V(\lambda)\, I$.
:::

The frequency \qty{540}{THz} is a wavelength of \qty{555.0}{nm} in air, where $V = 1$. For light of many wavelengths, the luminous flux is the sum of the powers at each wavelength, each weighted by $K_\mathrm{cd} V(\lambda)$. White light from the Sun has a luminous efficacy of about \qty{93}{lm/W}, because much of its power is infrared. The light of a white LED has about \qty{300}{lm/W}. Do not confuse these numbers with the efficacy of a lamp, which divides the lumens by the electric power: a good LED lamp gives about \qty{100}{lm} for each electric watt.

::: example ex:lit-pointer-lux (A red and a green pointer)
A red pointer of \qty{650}{nm} and a green pointer of \qty{532}{nm} each send \qty{1.0}{mW}. Find the luminous flux of each. $V(650) = 0.107$ and $V(532) = 0.885$ [@cie2019].

*Estimate.* The weight of green is about eight times that of red, so the green beam looks about eight times brighter.

*Solution.* By @eq:lit-efficacy, the red beam has $\Phi_\mathrm{v} = \qty{683}{lm/W} \times 0.107 \times \qty{1.0e-3}{W} = \qty{0.073}{lm}$. The green beam has $\qty{683}{lm/W} \times 0.885 \times \qty{1.0e-3}{W} = \qty{0.60}{lm}$.

*Check.* The ratio $0.60/0.073 = 8.3$ agrees with the estimate. A green pointer of the same power is much brighter to the eye, so its glare reaches farther, for example to the pilot of an aircraft. Cheap green pointers can also send out infrared light that the eye does not see. This volume does not use green pointers.
:::

## The inverse square and the cosine laws

A small lamp that sends its light equally in all directions has the luminous intensity $I_\mathrm{v} = \Phi_\mathrm{v}/(4\pi)$. At the distance $r$ its flux falls on a sphere of the area $4\pi r^2$. On a surface that faces the lamp, the illuminance is $I_\mathrm{v}/r^2$. If the surface is turned by the angle $\theta$ from the direction of the lamp, it takes the light of a smaller cross-section, and the illuminance falls by $\cos\theta$ (@fig:lit-inverse-square):
$$ E_\mathrm{v} = \frac{I_\mathrm{v}\cos\theta}{r^2} . $$ {#eq:lit-inverse-square}
M2 found the inverse square law for sound, and A1 uses it for stars. It holds for each direction of a lamp that is not the same in all directions, such as a torch, with the luminous intensity in that direction. It holds only far from the lamp, where the lamp looks like a point. The same equation holds for the irradiance, with the radiant intensity in watts per steradian.

::: figure fig:lit-inverse-square {fig=e3-01-inverse-square width=1}
(a) The light of a small lamp in a cone of a fixed solid angle falls on an area that grows as $r^2$, so the illuminance falls as $1/r^2$. (b) A surface turned by the angle $\theta$ from the direction of the light takes the light of the cross-section $A\cos\theta$, so the illuminance falls by $\cos\theta$.
:::

::: example ex:lit-lamp (A lamp above a table)
A small lamp of \qty{800}{lm} sends its light equally in all directions. It hangs \qty{2.0}{m} above a table. Find the illuminance on the table under the lamp, and the irradiance there. The light of the lamp has the luminous efficacy \qty{300}{lm/W}.

*Estimate.* A sphere of radius \qty{2}{m} has an area of about \qty{50}{m^2}, so about $800/50 = 16$ lx reach the table.

*Solution.* The luminous intensity is $I_\mathrm{v} = \qty{800}{lm}/(4\pi) = \qty{63.7}{cd}$. Under the lamp $\theta = 0$, so by @eq:lit-inverse-square $E_\mathrm{v} = \qty{63.7}{cd}/(\qty{2.0}{m})^2 = \qty{15.9}{lx}$. The irradiance is $I = E_\mathrm{v}/K = \qty{15.9}{lx}/\qty{300}{lm/W} = \qty{0.053}{W/m^2}$.

*Check.* The unit $\mathrm{cd/m^2}$ is $\mathrm{lm\,sr^{-1}\,m^{-2}}$, and the steradian is a ratio, so it is $\mathrm{lm/m^2}$, the lux. The illuminance is low for reading, which needs about 300 lx: a reading lamp is much closer to the page. The irradiance is $4 \times 10^{-5}$ of sunlight, and its field is $E_0 = \qty{6.3}{V/m}$ by @eq:lit-irradiance.
:::

Some typical illuminances: direct sunlight about \qty{100000}{lx}, an overcast day some thousands of lux, an office about \qty{500}{lx}, a room at night about \qty{100}{lx}, a street at night about \qty{10}{lx}, and a full Moon about \qty{0.2}{lx}. The eye works over all these values, a range of $10^{6}$, and it does not notice how large the range is.

## The light sensor of a phone

Most phones have a light sensor near the front camera, which sets the brightness of the screen. It is a small photodiode with a filter that gives it a response close to $V(\lambda)$, and the phone reports its reading in lux. The phyphox app shows this reading [@staacks2018]. The sensor is a square-law detector: its current is proportional to the illuminance, averaged over some tens of milliseconds.

A sensor behind a flat window would follow the cosine law of @eq:lit-inverse-square. A real sensor has a small window and a diffuser, and its response falls faster than $\cos\theta$ at large angles. Its calibration is good to about 10 to 20 percent. For the lab of @sec:lit-torch-lab this does not matter much, because the lab uses ratios of readings of the same sensor.

::: check chk:lit-measuring
1. Which of the quantities power, luminous flux, irradiance and illuminance does a phone light sensor measure? Give its unit.
2. Find the luminous efficacy of light of \qty{600}{nm}, where $V = 0.631$.
3. A lamp of \qty{20}{cd} hangs \qty{1.5}{m} above a table. Find the illuminance on the table under the lamp, and at the place where the light arrives at \qty{30}{°} from the vertical, if the lamp is the same in all directions.
4. Why do \qty{1}{W} of red light and \qty{1}{W} of green light give different readings in lux?
:::
