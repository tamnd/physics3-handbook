---
title: Two spectra
---

The Earth takes in energy as sunlight and loses it as infrared (@sec:ebl-balance). Chapter 2 counted only the power of each flow, and this section looks at their spectra, the power at each wavelength. The two spectra hardly overlap, which lets the air treat them in different ways.

## Where each spectrum peaks

Every body sends out thermal radiation (T1, @def:htr-radiation). A black body at the temperature $T$ sends out a spectrum of a fixed shape, given by Planck's law, whose home is Q1 (@law:bbr-planck). The law of Wien gives the wavelength at which this spectrum has its peak (Q1, @law:bbr-wien),
$$ \lambda_\text{max} = \frac{b}{T} , \qquad b = \qty{2.898e-3}{m.K} . $$ {#eq:ghg-wien}
A hotter body peaks at a shorter wavelength. On a logarithmic axis of wavelength the shape of the spectrum does not change with $T$; it only slides along and grows in height. On a plain axis the curve also stretches.

The surface of the Sun radiates almost like a black body at $\qty{5772}{K}$ (Q1, @ex:bbr-sun-temperature). The Earth sends infrared to space like a black body at its emission temperature, $T_\mathrm{e} = \qty{255.4}{K}$ (@eq:ebl-te). These two temperatures differ by a factor of 22.6, so by @eq:ghg-wien the peaks differ by the same factor.

::: example ex:ghg-peaks (The peaks of the Sun and of the Earth)
Find the peak wavelength of a black body at $\qty{5772}{K}$, at $\qty{255.4}{K}$ and at $\qty{288}{K}$. Find also the ratio of the power that each square metre of the first two sends out.

*Estimate.* The Sun is about 20 times hotter than the Earth, so its peak is about 20 times shorter. The power goes as $T^4$, so the ratio is near $20^4 = 160\,000$.

*Solution.* By @eq:ghg-wien,
$$ \lambda_\text{max} = \frac{\qty{2.898e-3}{m.K}}{\qty{5772}{K}} = \qty{0.502}{µm} , \qquad \lambda_\text{max} = \frac{\qty{2.898e-3}{m.K}}{\qty{255.4}{K}} = \qty{11.35}{µm} . $$
At $\qty{288}{K}$ the peak is at $\qty{10.06}{µm}$. The ratio of the powers per square metre is $(5772/255.4)^4 = 22.60^4 = 2.61 \times 10^{5}$.

*Check.* The Sun peaks in the green part of visible light, which spans about $\qty{0.4}{µm}$ to $\qty{0.7}{µm}$. The Earth peaks in the thermal infrared, where an infrared thermometer works.
:::

## The curves side by side

@fig:ghg-two-spectra draws the two spectra of Planck on one axis. A square metre of the Sun sends out $2.61 \times 10^{5}$ times the power of one of the Earth, so the plot scales both to one peak. The axis of wavelength is logarithmic, since the two peaks lie a factor of 22.6 apart.

::: figure fig:ghg-two-spectra {fig=b2-03-two-spectra width=1}
The spectra of black bodies at $\qty{5772}{K}$, like the Sun, and at $\qty{255.4}{K}$, the emission temperature of the Earth. Each is scaled to a peak of 1. The axis of wavelength is logarithmic. The peaks lie at $\qty{0.502}{µm}$ and $\qty{11.35}{µm}$. The dashed line at $\qty{4}{µm}$ splits the two. 99.0 percent of the power of the first curve lies to its left, and 99.96 percent of the second to its right.
:::

The two curves barely touch, as the integral of each curve of Planck on either side of $\qty{4}{µm}$ shows. A black body at $\qty{5772}{K}$ sends out 99.0 percent of its power at shorter wavelengths. A black body at $\qty{255.4}{K}$ sends out 99.96 percent at longer ones, and at $\qty{288}{K}$ the share is 99.86 percent. So we can speak of two separate flows: *shortwave* sunlight below $\qty{4}{µm}$, and *longwave* infrared above it. A gas can then treat the two flows in different ways, since they lie at different wavelengths.

Nearly a third of the infrared of a black body at the temperature of the Earth falls between $\qty{8}{µm}$ and $\qty{13}{µm}$. The share is 27.1 percent at $\qty{255.4}{K}$ and 31.2 percent at $\qty{288}{K}$. Section 3 shows that the air lets much of this band through to space, which is why A1 calls it the atmospheric window.

## Clear to sunlight

How much sunlight does the air let through? @fig:ghg-sunlight-air shows the spectrum of sunlight above the air and at the ground. Both come from a standard table of the solar industry, computed for a clear sky with a standard amount of water vapour and ozone [@astm2003].

::: figure fig:ghg-sunlight-air {fig=b2-03-sunlight-air width=1}
The spectrum of sunlight above the air (upper curve) and at the ground (lower curve), from the standard table ASTM G173 [@astm2003]. At the ground the Sun shines through 1.5 times the air above, on a surface that faces it at a tilt of $\qty{37}{°}$. Ozone takes the light below $\qty{0.3}{µm}$. Oxygen takes a narrow line at $\qty{0.76}{µm}$. Mostly water vapour takes the bands near $\qty{0.93}{µm}$, $\qty{1.13}{µm}$, $\qty{1.37}{µm}$, $\qty{1.87}{µm}$ and $\qty{2.67}{µm}$.
:::

From $\qty{0.28}{µm}$ to $\qty{4}{µm}$ the curve above the air holds $\qty{1347.9}{W/m^2}$, and the curve at the ground $\qty{1000.4}{W/m^2}$. Through 1.5 times the depth of the air, 74 percent of the sunlight reaches the ground. Part of the rest comes back to space from the air, and part is absorbed in it.

The dips in the lower curve show where gases absorb. At $\qty{1.37}{µm}$, $\qty{1.87}{µm}$ and $\qty{2.67}{µm}$ the gases, mostly water vapour, take the sunlight right down to zero. These bands lie in the near infrared, where the Sun sends only a small part of its power. In the visible, where the Sun is brightest, the air is nearly clear.

The CERES record gives the same picture for the whole Earth, as a mean over 2001 to 2022 (@sec:ebl-balance) [@loeb2018; @kato2018]. Of the $\qty{340.5}{W/m^2}$ that arrives at the top of the air, $\qty{99.0}{W/m^2}$ goes back to space. At the surface $\qty{187.3}{W/m^2}$ arrives and $\qty{23.4}{W/m^2}$ is reflected, so the surface absorbs $\qty{163.9}{W/m^2}$. The air with its clouds absorbs the rest,
$$ \qty{340.5}{W/m^2} - \qty{99.0}{W/m^2} - \qty{163.9}{W/m^2} = \qty{77.6}{W/m^2} , $$
which is 22.8 percent of the sunlight that arrives. Twice as much sunlight is absorbed by the ground as by the air.

## Dark to infrared

The infrared tells a different story. The surface sends $\qty{398.8}{W/m^2}$ of infrared up, by the CERES record, yet only $\qty{240.5}{W/m^2}$ leaves the top of the air [@kato2018]. And the air sends $\qty{346.4}{W/m^2}$ of infrared down to the ground, as a mean over day and night.

That downward flow tells us something. A body that absorbs well at a wavelength also emits well at it; this is Kirchhoff's law of thermal radiation (Q1, @law:bbr-kirchhoff). A gas that let all infrared through would therefore send none out. The air sends down nearly as much infrared as the ground sends up, so the air must absorb most of the infrared of the ground.

So the air is mostly clear to the sunlight that heats the ground, and mostly dark to the infrared by which the ground cools. The opening figure of Chapter 2 shows all these flows (@fig:ebl-opening). The next section turns the picture into a model and finds the temperature of the ground.

::: check chk:ghg-spectra
1. A star has a surface temperature of $\qty{3000}{K}$. Where does its spectrum peak?
2. The ground at $\qty{288}{K}$ sends out 99.86 percent of its infrared above $\qty{4}{µm}$. What share lies below?
3. Why does the downward infrared at the ground show that the air absorbs infrared?
:::
