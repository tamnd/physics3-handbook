---
title: Forcing and the logarithm
---

Section 3 found that the centre of the band of carbon dioxide is already black. The infrared there leaves from high, cold air. So why should one more molecule matter? This section answers in two steps. The air gets colder with height, and more gas moves the place where the infrared escapes higher up. Then we measure the push this gives and see why it grows as a logarithm.

## The emission height

Section 2 left out the smooth fall of temperature with height. B1 found that rising dry air cools by $\qty{9.76}{K/km}$ (B1, @eq:wth-dry-lapse). The mean air cools more slowly, since water vapour gives up heat as it condenses. The standard atmosphere takes the fall as $\Gamma = \qty{6.5}{K/km}$ from the ground up to $\qty{11}{km}$ [@ussa1976]. With the surface at $T_\mathrm{s}$, the air at the height $z$ is at
$$ T(z) = T_\mathrm{s} - \Gamma z . $$ {#eq:ghg-profile}
Above $\qty{11}{km}$ the standard air stays at $\qty{216.65}{K}$ up to $\qty{20}{km}$, then warms again. This layer is the lower stratosphere, near $\qty{217}{K}$, and it is the air that CrIS saw in the band of carbon dioxide (@fig:ghg-cris).

A photon of infrared that leaves the air near the ground is soon absorbed. One that leaves near the top escapes to space. In between lies a height above which the gas is thin enough for most photons to get out. Pierrehumbert puts it this way. The infrared seen at one wave number comes from the deepest layer that is thin enough for many photons to escape [@pierrehumbert2011]. In the window that layer is the ground. In the centre of the band of carbon dioxide it lies in the stratosphere.

::: definition def:ghg-emission-height (Emission height)
The **emission height** $z_\mathrm{e}$ of a planet is the mean height from which its infrared leaves to space. It is the height at which the air has the emission temperature $T_\mathrm{e}$ of Chapter 2.
:::

Put $T(z_\mathrm{e}) = T_\mathrm{e}$ into @eq:ghg-profile. The surface is then warmer than the emission temperature by the fall over the emission height:
$$ T_\mathrm{s} = T_\mathrm{e} + \Gamma z_\mathrm{e} . $$ {#eq:ghg-emission-height}
For the Earth, $z_\mathrm{e} = (\qty{288}{K} - \qty{255.4}{K})/\qty{6.5}{K/km} = \qty{5.02}{km}$. The infrared of the Earth leaves on average from about $\qty{5}{km}$ up, where the standard air is near $\qty{255}{K}$.

@eq:ghg-emission-height is a second picture of the greenhouse effect. The gases set the height $z_\mathrm{e}$, and the fall of temperature turns that height into a warm surface. Both are needed. Air that absorbed infrared but had the same temperature at every height would send out $\sigma T_\mathrm{s}^4$ from any height. The surface would then sit at $T_\mathrm{e}$ (@exr:ghg-dry-lapse).

::: figure fig:ghg-emission-height {fig=b2-03-emission-height width=0.85 interactive=ghg-emission-height}
The temperature of the air against height, by @eq:ghg-profile with $\Gamma = \qty{6.5}{K/km}$. The solid line is the profile of today, which meets $T_\mathrm{e} = \qty{255.4}{K}$ at the emission height $z_\mathrm{e}$. More carbon dioxide lifts the emission height by $\Delta z$, into air that is colder by $\Gamma\Delta z$. The dashed line is the profile after the surface and the air have warmed by $\Gamma\Delta z$, which brings the new emission height back to $T_\mathrm{e}$. The lift is drawn ten times larger than the $\qty{151}{m}$ of a doubling. In the moving figure a slider adds carbon dioxide, and a second one lets the planet warm.
:::

## More gas, a higher emission

Add carbon dioxide. At each height there is now more gas above, so the height from which photons escape moves up. Say it moves up by $\Delta z$. The new emission height lies in air that is colder by $\Gamma\Delta z$, and colder air sends out less.

::: derivation der:ghg-lift (The push of a higher emission height)
Before the change, the planet sends out $\sigma T_\mathrm{e}^4$, the absorbed sunlight $F$. Just after it, the surface and the air have not yet warmed. The infrared now leaves from air at $T_\mathrm{e} - \Gamma\Delta z$, so the planet sends out $\sigma(T_\mathrm{e} - \Gamma\Delta z)^4$. For a small change, the slope of $\sigma T^4$ is $4\sigma T^3$ (@eq:ebl-lambda), so
$$ \sigma(T_\mathrm{e} - \Gamma\Delta z)^4 \approx \sigma T_\mathrm{e}^4 - 4\sigma T_\mathrm{e}^3\,\Gamma\Delta z . $$
The sunlight that is absorbed has not changed. The planet takes in more than it sends out, by
$$ \Delta F = 4\sigma T_\mathrm{e}^3\,\Gamma\,\Delta z . $$ {#eq:ghg-lift}
The planet warms until the output is back at $F$. If the profile keeps its slope $\Gamma$, the whole air must warm by $\Gamma\Delta z$, so that the new emission height is again at $T_\mathrm{e}$.
:::

With $4\sigma T_\mathrm{e}^3 = \qty{3.78}{W/(m^2 K)}$, a lift of $\qty{151}{m}$ cuts the output by $\qty{3.78}{W/(m^2 K)} \times \qty{6.5}{K/km} \times \qty{0.151}{km} = \qty{3.7}{W/m^2}$. That is the cut of a doubling in the Predict question. A rise of the mean emission height by only $\qty{151}{m}$ out of $\qty{5}{km}$ is enough. This is why a gas that is already black at the centre of its band still counts.

## Radiative forcing

The cut in the output is the push that drives the warming. Climate science gives it a careful name, and its definition fixes what is held still while it is measured.

::: definition def:ghg-radiative-forcing (Radiative forcing)
The **radiative forcing** $\Delta F$ of a change, such as more carbon dioxide, is the change it makes in the net flow of energy in. The net flow is sunlight plus infrared, down minus up. It is counted before the surface warms in reply. A positive forcing warms the planet. Its unit is $\mathrm{W/m^2}$.
:::

The IPCC's report of 2001 makes this exact. It counts the net flow at the tropopause, the top of the lower air. It lets the stratosphere settle to its new temperature first. The surface and the lower air keep their temperature and their state [@ramaswamy2001, p. 353]. With this rule it gives $\qty{3.7}{W/m^2}$ for a doubling of carbon dioxide [@ramaswamy2001, p. 357].

The IPCC's report of 2021 uses the *effective radiative forcing* (ERF). It counts the net flow at the top of the air after the air, the clouds and the land have adjusted to the change. It still leaves out the reply to the warming of the surface [@forster2021, p. 941]. These fast adjustments take hours to months. For a doubling of carbon dioxide the report gives $\qty{3.75}{W/m^2}$ by the older rule, and adds $\qty{0.18}{W/m^2}$ for the adjustments of the lower air. The ERF is $\qty{3.93}{W/m^2}$, with the range 3.46 to 4.40 [@forster2021, p. 945]. This book quotes $\qty{3.7}{W/m^2}$ when it uses the formula of 2001, and $\qty{3.93}{W/m^2}$ with the feedbacks of 2021.

Neither number contains the feedbacks. A forcing is the push measured with the surface held at its old temperature. The reply of the planet as it warms, with more water vapour and less ice, comes in Section 5.

## Why a logarithm

The IPCC's report of 2001 gives a simple formula for the forcing of carbon dioxide [@ramaswamy2001, p. 358]:
$$ \Delta F = \qty{5.35}{W/m^2} \times \ln\frac{C}{C_0} . $$ {#eq:ghg-forcing-log}
Here $C$ is the amount of carbon dioxide in dry air and $C_0 = \qty{278}{µmol/mol}$ is its value in 1750 [@ramaswamy2001, p. 358]. The report bases the constant on computations of radiative transfer through the air of the whole globe by Myhre and others in 1998. For a doubling, $\Delta F = \qty{5.35}{W/m^2} \times \ln 2 = \qty{3.71}{W/m^2}$.

A logarithm turns a product into a sum (math3:S18). Each doubling of $C$ adds the same $\qty{3.71}{W/m^2}$, whatever $C$ was before, since $\ln(2C/C_0) - \ln(C/C_0) = \ln 2$. This answers the Predict question. By @eq:ghg-forcing-log a second doubling, to four times $C_0$, adds $\qty{3.7}{W/m^2}$ more, the same as the first. @fig:ghg-forcing-log compares the logarithm with a straight line that agrees at one doubling. The straight line would make the second doubling count twice as much as the first.

::: figure fig:ghg-forcing-log {fig=b2-03-forcing-log width=0.85 interactive=ghg-forcing}
The forcing of carbon dioxide against its amount, from $\qty{180}{µmol/mol}$ to $\qty{1120}{µmol/mol}$. The solid curve is @eq:ghg-forcing-log with $C_0 = \qty{278}{µmol/mol}$. The dashed line is a straight line through the same forcing at one doubling, $\qty{556}{µmol/mol}$. The dots mark 1750, the means of 1959 and 2024 at Mauna Loa, and one and two doublings. In the moving figure a slider sets the amount, and a second slider sets the climate feedback parameter of Section 5 to show the warming.
:::

Why does the band behave like this? Let the mass attenuation coefficient of @eq:ghg-beam peak at the centre $\tilde\nu_0$ of the band and fall off on each side. For the band of carbon dioxide at $\qty{15}{µm}$, a simple model of its many lines is an exponential [@pierrehumbert2011]:
$$ \kappa(\tilde\nu) = \kappa_0\, e^{-|\tilde\nu - \tilde\nu_0|/\ell} , $$
where $\ell$ is the width over which $\kappa$ falls to $1/e$ of its value.

::: derivation der:ghg-wings (Each doubling widens the band by the same amount)
Call a wave number black if the column of gas above the emission height absorbs it strongly, $\kappa\Sigma > 1$ in @eq:ghg-beam. With the model above this holds where
$$ \kappa_0\Sigma\, e^{-|\tilde\nu - \tilde\nu_0|/\ell} > 1 , \qquad\text{so}\qquad |\tilde\nu - \tilde\nu_0| < \ell \ln(\kappa_0\Sigma) . $$
The black part of the band runs from $\tilde\nu_0 - \ell\ln(\kappa_0\Sigma)$ to $\tilde\nu_0 + \ell\ln(\kappa_0\Sigma)$, so its width is
$$ w = 2\ell\ln(\kappa_0\Sigma) . $$ {#eq:ghg-black-width}
Double the gas, $\Sigma \to 2\Sigma$. Then $\ln(2\kappa_0\Sigma) = \ln(\kappa_0\Sigma) + \ln 2$, and the width grows by $2\ell\ln 2$, whatever $\Sigma$ was. Inside the black part the infrared leaves from the cold upper air. Just outside it, it still leaves from the warm lower air. Each doubling moves a strip of width $2\ell\ln 2$ from warm to cold emission. So each doubling cuts the output by the same amount, and the forcing is a logarithm of $\Sigma$.
:::

@fig:ghg-wings shows this. The centre of the band is black at both amounts and does not change. The whole change is at the two edges, in the wings of the band. Pierrehumbert names the growth of the width in the wings as the origin of the logarithm [@pierrehumbert2011].

::: figure fig:ghg-wings {fig=b2-03-wings width=1}
Left: the model $\kappa\Sigma$ of the band of carbon dioxide against wave number, on a scale of logarithms. It is drawn for one amount of gas and for twice that. The line $\kappa\Sigma = 1$ cuts each curve at the edges of the black part. Right: the infrared that leaves, in the same model. Inside the black part it comes from the air at $\qty{216.65}{K}$, outside it from the ground at $\qty{288}{K}$. Doubling the gas widens the cold part by $2\ell\ln 2$, shaded, and leaves the centre as it was. The width $\ell = \qty{10}{cm^-1}$ is a model value.
:::

How large is the cut? Take $\ell = \qty{10}{cm^-1}$, a model value, so each doubling widens the cold part by $2\ell\ln 2 = \qty{13.86}{cm^-1}$. In @fig:ghg-wings the edges lie near $\qty{598}{cm^-1}$ and $\qty{736}{cm^-1}$. Take a strip at the lower edge that leaves from the ground at $\qty{288}{K}$. By Planck's law (Q1, @law:bbr-planck), it sends out $\qty{0.271}{W/m^2}$ more for each $\mathrm{cm^{-1}}$ than a strip that leaves from air at $\qty{216.65}{K}$. At the upper edge the gap is $\qty{0.274}{W/m^2}$, so take the mean, $\qty{0.273}{W/m^2}$. The cut is about $\qty{13.86}{cm^-1} \times \qty{0.273}{W/(m^2 cm^-1)} = \qty{3.8}{W/m^2}$. The crude model lands close to the $\qty{3.7}{W/m^2}$ of the full computation.

The logarithm is not a law of nature. In the model it needs an exponential fall of $\kappa$ in the wings. A band whose wings fall off more slowly widens faster, as a square root (@exr:ghg-square-root). For carbon dioxide on the Earth the logarithm fits the computations well over the range of this chapter.

## The Keeling curve fitted

::: definition def:ghg-keeling-curve (Keeling curve)
The **Keeling curve** is the record of carbon dioxide in dry air measured at Mauna Loa, Hawaii, each month since March 1958. It is named after Charles David Keeling, who began it.
:::

The forcing needs $C$, and the Keeling curve of @fig:ghg-opening gives it. To read its trend and its cycle apart, fit the 814 monthly means from March 1958 to December 2025 by least squares (math3:C5) with
$$ C(t) = a + b\tau + c\tau^2 + \sum_{k=1}^{2}\left[A_k\cos(2\pi k t) + B_k\sin(2\pi k t)\right] , $$ {#eq:ghg-keeling-fit}
where $t$ is the date in years and $\tau = t - 2000$. The first three terms are a smooth trend that can bend. The sines and cosines give a cycle that repeats each year, with a second harmonic to let its shape differ from a pure sine.

The fit gives $a = \qty{369.52}{µmol/mol}$, $b = \qty{1.873}{µmol/mol}$ a year and $c = \qty{0.01345}{µmol/mol}$ a year squared. The cycle has the amplitudes $\qty{2.83}{µmol/mol}$ and $\qty{0.80}{µmol/mol}$ in its two harmonics. It is highest in mid-May and lowest near 1 October, $\qty{6.35}{µmol/mol}$ apart. The misfits of the 814 months have a root mean square of $\qty{0.81}{µmol/mol}$. They wander slowly over a few years, and the largest is $\qty{2.4}{µmol/mol}$. @fig:ghg-keeling-fit shows the fit and the misfits.

::: figure fig:ghg-keeling-fit {fig=b2-03-keeling-fit width=1}
Top: the monthly means at Mauna Loa, March 1958 to December 2025, with the fit of @eq:ghg-keeling-fit and its smooth trend [@noaagml2026]. Bottom: the misfit of each month, data minus fit. Look at how the misfits stay above or below zero for years at a time: the trend is smooth, the real rise is not. The uncertainty of a monthly mean is $\qty{0.12}{µmol/mol}$ or less where NOAA gives one, too small to draw.
:::

The rate of rise of the trend is its slope, $\mathrm{d}C/\mathrm{d}t = b + 2c\tau$. It was $\qty{0.77}{µmol/mol}$ a year in 1959 and $\qty{2.546}{µmol/mol}$ a year in 2025. The rise has more than tripled. The trend in 2025 is $a + 25b + 625c = \qty{424.75}{µmol/mol}$. By @eq:ghg-forcing-log, the forcing grows at
$$ \frac{\mathrm{d}\Delta F}{\mathrm{d}t} = \qty{5.35}{W/m^2} \times \frac{1}{C}\frac{\mathrm{d}C}{\mathrm{d}t} = \qty{5.35}{W/m^2} \times \frac{2.546}{424.75} = \qty{0.0321}{W/m^2} $$
a year, about $\qty{0.32}{W/m^2}$ each decade.

::: example ex:ghg-forcing-2024 (The forcing of carbon dioxide in 2024)
The yearly mean at Mauna Loa in 2024 was $\qty{424.61}{µmol/mol}$ [@noaagml2026]. Find the forcing since 1750 by @eq:ghg-forcing-log, and say what share of a doubling it is.

*Estimate.* The ratio is about 1.5, and $\ln 1.5 \approx 0.4$. The forcing is near $5 \times 0.4 = \qty{2}{W/m^2}$, a little more than half a doubling.

*Solution.* The ratio is $C/C_0 = 424.61/278 = 1.5274$, and $\ln 1.5274 = 0.4235$. So
$$ \Delta F = \qty{5.35}{W/m^2} \times 0.4235 = \qty{2.27}{W/m^2} . $$
As a share of a doubling it is $0.4235/\ln 2 = 0.611$.

*Check.* The report of 2001 gives $\qty{1.46}{W/m^2}$ for $\qty{365}{µmol/mol}$ in 1998 [@ramaswamy2001, p. 358]. The formula gives $5.35 \times \ln(365/278) = \qty{1.46}{W/m^2}$, the same. The forcing of 2024 is half as large again.
:::

## Older air in the ice

The Keeling curve starts in 1958. To go back further we need air from before, and the ice of Antarctica keeps it. Snow that falls on the ice sheet is pressed into ice, and the air between the grains is shut into bubbles. The air in a bubble is younger than the ice around it, since it mixes with the air above until the bubble closes.

Etheridge and his colleagues measured the air of three ice cores from Law Dome, a high coastal dome of the ice of East Antarctica [@etheridge1996]. Their record holds 84 samples, with dates of the air from 1006 to 1978 [@etheridge2001]. Before 1800 the 27 samples lie between $\qty{274.3}{µmol/mol}$ and $\qty{283.9}{µmol/mol}$. The samples nearest 1750 give $\qty{276.9}{µmol/mol}$ for 1747 and $\qty{277.2}{µmol/mol}$ for 1749. The $C_0 = \qty{278}{µmol/mol}$ of @eq:ghg-forcing-log lies in this band. After 1800 the record climbs, and the youngest samples meet the Keeling curve.

::: figure fig:ghg-ice-cores {fig=b2-03-ice-cores width=1}
Carbon dioxide over a thousand years. The dots are the air of the Law Dome ice cores, dated by the age of the air [@etheridge2001]. The line gives the yearly means at Mauna Loa from 1959 [@noaagml2026]. The bars on the ice samples show the uncertainty of $\qty{1.2}{µmol/mol}$ that the record gives. Look at how flat the record lies for eight hundred years before the climb.
:::

## Methane and the other gases

Carbon dioxide is not the only gas that grows. The report of 2001 gives the amount of methane as $\qty{700}{nmol/mol}$ in 1750 and $\qty{1745}{nmol/mol}$ in 1998 [@ramaswamy2001, p. 358]. Its formula for methane, with $M$ in $\mathrm{nmol/mol}$, is
$$ \Delta F = \qty{0.036}{W/m^2} \times \left(\sqrt{M} - \sqrt{M_0}\right) - (\text{overlap}) . $$ {#eq:ghg-methane}
The overlap term takes away the part of the band of methane near $\qty{7.7}{µm}$ that a band of nitrous oxide already covers [@ramaswamy2001, p. 358]. The root by itself gives $0.036 \times (41.773 - 26.458) = \qty{0.551}{W/m^2}$. The overlap takes $\qty{0.068}{W/m^2}$ away, which leaves the $\qty{0.48}{W/m^2}$ of the report.

Methane follows a square root, not a logarithm. Its bands are far from black, so added gas still finds wave numbers that are not yet covered. This also makes each added molecule count more. In 1998 one more $\mathrm{nmol/mol}$ of methane gave about 29 times the forcing of one more $\mathrm{nmol/mol}$ of carbon dioxide (@exr:ghg-methane).

The report of 2021 adds up all the forcings from 1750 to 2019 as effective radiative forcings, shown in @fig:ghg-forcings [@forster2021, p. 926]. Carbon dioxide gives $\qty{2.16}{W/m^2}$, with the range 1.90 to 2.41. Methane gives $\qty{0.54}{W/m^2}$, nitrous oxide $\qty{0.21}{W/m^2}$, and the gases made by industry with halogens $\qty{0.41}{W/m^2}$. Ozone adds $\qty{0.47}{W/m^2}$. Small particles in the air, the aerosols, push the other way. They reflect sunlight and make clouds brighter, about $\qty{-1.06}{W/m^2}$ in all. The sum of all the changes made by people is $\qty{2.72}{W/m^2}$, with the range 1.96 to 3.48. The aerosols are the least certain part of it.

::: figure fig:ghg-forcings {fig=b2-03-forcings width=1}
The effective radiative forcing of each cause from 1750 to 2019, from the data of the report of 2021 [@forster2021; @smith2021]. The thin lines run from the 5th to the 95th percentile. Look at how the bar of the aerosols is the widest. The sum of the changes made by people is near the bar of carbon dioxide by itself.
:::

The formula of 2001 at the Mauna Loa mean of 2019, $\qty{411.65}{µmol/mol}$ [@noaagml2026], gives $5.35 \times \ln(411.65/278) = \qty{2.10}{W/m^2}$. The ERF of 2021 is a little larger, $\qty{2.16}{W/m^2}$, as it is for a doubling. The two numbers measure different things, and both are forcings without feedbacks.

::: check chk:ghg-forcing
1. Find the emission height of a planet with $T_\mathrm{e} = \qty{255.4}{K}$, a surface at $\qty{290}{K}$ and $\Gamma = \qty{6.5}{K/km}$.
2. By @eq:ghg-forcing-log, what forcing does a rise of carbon dioxide from $C_0$ to $4C_0$ give?
3. In the model of @der:ghg-wings, which part of the band changes when the gas doubles, the centre or the wings?
4. Is a radiative forcing counted before or after the surface warms?
:::
