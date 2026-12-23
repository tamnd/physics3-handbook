---
title: Colour and temperature
---

On a clear evening from January to March, Orion stands high in the southern sky of Vietnam. Two of its stars differ at a glance. Seen from the north, Betelgeuse glows orange at the upper left of the constellation, and Rigel shines bluish white at the lower right. @sec:spc-blackbody gave the reason: a hotter body sends more of its light at short wavelengths, so it looks bluer. This section turns that impression into a number, measured with two filters, that works as a thermometer for bodies no probe can reach.

## A colour from two bands

The colour of a star is the ratio of its fluxes in a blue and a yellow-green band, larger for a bluer star. @sec:tel-magnitudes writes each flux as a magnitude, so the ratio becomes a difference. The **colour index** of a star is the difference of its magnitudes in two bands, with the band of shorter wavelength first. For the bands $B$ and $V$ of @fig:tel-passbands, @eq:tel-zero-point for each band gives
$$ B - V = m_B - m_V = -2.5 \log_{10} \frac{F_B}{F_V} + 2.5 \log_{10} \frac{F_{B,0}}{F_{V,0}} , $$ {#eq:hrd-colour-index}
where $F_B$ and $F_V$ are the fluxes of the star in the two bands and $F_{B,0}$ and $F_{V,0}$ the zero points. The zero points are chosen so that Vega, a white star, has $B - V$ close to 0 [@hoffleit1991]. A larger $B - V$ means less light in $B$ for each unit of light in $V$, so a redder star.

Does a far star look redder than a near one? The distance drops out of @eq:hrd-colour-index: both fluxes fall as $1/d^2$ by @eq:tel-inverse-square, so their ratio is the same at any distance. A colour index therefore belongs to the star, like its temperature, and needs no parallax. It carries one condition: dust between the stars dims blue light more than red, so it makes a star look redder than it is. Chapter 10 returns to this reddening, and this section takes stars near enough to neglect it, with one exception.

@fig:hrd-planck-bands shows why the ratio follows the temperature, with three black bodies at the temperatures of Betelgeuse, the Sun and Rigel. Each is scaled to the same height at $\qty{550}{nm}$, in the middle of the band $V$. Over the band $B$ the three curves part: Rigel's stands at 1.7 times its height at $\qty{550}{nm}$, the Sun's near 1 and Betelgeuse's near 0.5. So the ratio $F_B/F_V$ falls as the temperature falls, and $B - V$ rises.

::: figure fig:hrd-planck-bands {fig=a1-08-planck-bands width=0.8}
Planck's law, @eq:spc-planck, for black bodies at $\qty{12000}{K}$ (solid), $\qty{5772}{K}$ (dashed) and $\qty{3650}{K}$ (dotted), the temperatures of Rigel [@przybilla2006], the Sun and Betelgeuse [@levesque2005]. Each curve is divided by its value at $\qty{550}{nm}$. The grey shapes are the bands $B$ and $V$ of Bessell [@bessell1990], each drawn to a peak of 0.5. Over the band $B$, near $\qty{440}{nm}$, the curves stand at 1.7, 0.98 and 0.51.
:::

The Gaia spacecraft of @sec:dst-gaia measures colour in its own way. Two of its instruments spread the light of each star into a short spectrum, one in the blue and one in the red. The summed light of each gives the magnitudes $G_\mathrm{BP}$ and $G_\mathrm{RP}$ [@riello2021]. Their difference, $G_\mathrm{BP} - G_\mathrm{RP}$, is the colour of @fig:hrd-gaia-100pc. Both bands are wider than $B$ and $V$, and the red one reaches into the near infrared, where cool stars send much of their light.

## A thermometer for stars

@fig:hrd-colour-temperature sets both colours against the effective temperature of @eq:str-teff. Each dot is the mean star of one spectral type, from a table of stars like the Sun that @sec:hrd-the-diagram calls the main sequence [@pecaut2013]. $B - V$ falls as the temperature rises: 1.42 at $\qty{3850}{K}$, 0.65 at $\qty{5770}{K}$, 0 at $\qty{9700}{K}$ and $-0.33$ at $\qty{44900}{K}$.

::: figure fig:hrd-colour-temperature {fig=a1-08-colour-temperature width=0.8}
Colour against effective temperature, with the temperature on a log scale that grows to the left. Filled dots: $B - V$ of the mean dwarfs from class O3 to M8. Hollow circles: $G_\mathrm{BP} - G_\mathrm{RP}$ of the same dwarfs from class B9 down. Both are from the table of Pecaut and Mamajek [@pecaut2013]. Solid line: $B - V$ of a black body through the bands of @fig:tel-passbands. Dashed line: the fit of @eq:hrd-ballesteros [@ballesteros2012], from 3800 to $\qty{10500}{K}$.
:::

The solid line of @fig:hrd-colour-temperature is a black body seen through the two bands. At $\qty{5772}{K}$ it has $B - V = 0.60$, close to the 0.65 of the Sun. But a star is not a black body: its lines take light out of some wavelengths, and its atmosphere sends out more at others. Against the black body of the same temperature, the stars are bluer by 0.14 at $\qty{9700}{K}$ and redder by about 0.25 near $\qty{3800}{K}$.

So a thermometer for stars is calibrated on stars. A simple fit, built on a black body seen through two narrow bands with constants tuned to measured stars, is [@ballesteros2012]
$$ T_\mathrm{eff} = \qty{4600}{K} \left( \frac{1}{0.92\,(B - V) + 1.7} + \frac{1}{0.92\,(B - V) + 0.62} \right) . $$ {#eq:hrd-ballesteros}
For the Sun, $B - V = 0.65$ gives $\qty{5778}{K}$, within 6 kelvin of the nominal $\qty{5772}{K}$.

::: example ex:hrd-colour-temperature (Two temperatures from colours)
Find the effective temperatures of two stars of the main sequence with $B - V = 0.0$ and $B - V = 1.5$ from @eq:hrd-ballesteros. Compare them with the table of @fig:hrd-colour-temperature, which puts $B - V = 0.0$ at $\qty{9700}{K}$ and $B - V = 1.5$ between $\qty{3660}{K}$ (class M1, 1.485) and $\qty{3560}{K}$ (class M2, 1.505).

For $B - V = 0.0$ both terms have only their constants:
$$ T_\mathrm{eff} = \qty{4600}{K} \left( \frac{1}{1.7} + \frac{1}{0.62} \right) = \qty{4600}{K} \times (0.5882 + 1.6129) = \qty{10125}{K} . $$
For $B - V = 1.5$, $0.92 \times 1.5 = 1.38$, and
$$ T_\mathrm{eff} = \qty{4600}{K} \left( \frac{1}{3.08} + \frac{1}{2.00} \right) = \qty{4600}{K} \times (0.3247 + 0.5000) = \qty{3794}{K} . $$
The table gives $\qty{9700}{K}$ for the first star, so the fit is 4 percent too hot. For the second, a straight line between M1 and M2 gives $\qty{3585}{K}$, and the fit is 6 percent too hot. A white star near 0 and a red star near 1.5 differ by a factor of 2.7 in temperature.
:::

The fit and the table differ by a few percent, and that is about as well as one colour can do. Two more limits show at the ends of @fig:hrd-colour-temperature. At the hot end the dots flatten: from $\qty{26000}{K}$ to $\qty{44900}{K}$, $B - V$ changes by only 0.05. Both bands then lie far on the long side of the peak of the Planck curve, where its shape no longer changes with temperature. So $B - V$ cannot tell a hot star from a hotter one, and the classes of @sec:hrd-spectral-classes take over. At the cool end $B - V$ stalls near 1.5: from class M0 to M3 it grows by only 0.11. Over the same range $G_\mathrm{BP} - G_\mathrm{RP}$ grows by 0.66, because its red band reaches the infrared. The M dwarfs are the commonest stars near the Sun (@sec:dst-luminosity), and this is one reason why Gaia uses its own colour.

Does the fit also work for Rigel and Betelgeuse? Not well, because it belongs to dwarfs that no dust has reddened. Rigel has $B - V = -0.03$, which gives $\qty{10500}{K}$ by @eq:hrd-ballesteros, while a model of its spectrum gives $\qty{12000}{K}$ [@przybilla2006]. Betelgeuse has $B - V = 1.85$ [@hoffleit1991], which gives $\qty{3330}{K}$, against $\qty{3650}{K}$ from its spectrum [@levesque2005]. Both are supergiants, far larger than the dwarfs of the fit, with thinner atmospheres. Dust also dims Betelgeuse by $A_V = 0.62$ magnitudes [@levesque2005], and reddens it.

## The light outside the band

A magnitude in $V$ counts only the light that passes the band $V$, from about 510 to $\qty{580}{nm}$ at half its peak (@sec:tel-magnitudes). The luminosity of a star counts all of its light. The absolute bolometric magnitude $M_\mathrm{bol}$ is the absolute magnitude of the whole light, at all wavelengths. Since 2015 its zero point is fixed: $M_\mathrm{bol} = 0$ belongs to the luminosity $L_0 = \qty{3.0128e28}{W}$, so that $M_\mathrm{bol} = -2.5 \log_{10}(L/L_0)$ [@mamajek2015]. The nominal Sun, with $L_\odot = \qty{3.828e26}{W}$, then has $M_{\mathrm{bol},\odot} = 4.74$, and by @eq:tel-flux-ratio
$$ \frac{L}{L_\odot} = 10^{-0.4\,(M_\mathrm{bol} - 4.74)} . $$ {#eq:hrd-bol-luminosity}
This is @eq:dst-absolute-luminosity for the whole light, with no band left out.

The step from $M_V$ to $M_\mathrm{bol}$ is the **bolometric correction** $BC_V$, defined by
$$ M_\mathrm{bol} = M_V + BC_V . $$ {#eq:hrd-bc}
For the Sun, $M_V = 4.81$ by @ex:dst-sun-absolute, so $BC_{V,\odot} = 4.74 - 4.81 = -0.07$. A measurement in the band $V$ cannot give the correction. It comes from the light of the star in many bands, from the ultraviolet to the infrared, or from a model of its atmosphere.

@fig:hrd-bc shows the correction against the effective temperature. It is close to 0 between about 6000 and $\qty{8000}{K}$, and it falls steeply on both sides. Wien's law, @eq:spc-wien, tells why. A star at $\qty{40000}{K}$ has its peak at $b/T = \qty{72}{nm}$, far in the ultraviolet, and one at $\qty{3000}{K}$ at $\qty{966}{nm}$, in the infrared. Both send most of their light outside $V$, so their $M_V$ counts only a small part of their power and the correction is strongly negative.

::: figure fig:hrd-bc {fig=a1-08-bc width=0.8}
The bolometric correction $BC_V = M_\mathrm{bol} - M_V$ against the effective temperature, on a log scale that grows to the left. Filled dots: the mean dwarfs from class O3 to M8 [@pecaut2013]. Hollow circles: models of red supergiants at 3500 to $\qty{4000}{K}$ [@levesque2005]. The Sun has $-0.07$, Rigel $-0.78$ [@przybilla2006] and Betelgeuse $-1.57$ [@levesque2005]. The correction is near 0 for stars of 6000 to $\qty{8000}{K}$, which send much of their light in $V$. It reaches $-4$ for the hottest dwarfs and $-5.7$ for the coolest.
:::

With a parallax, a magnitude and a bolometric correction we can find the whole output of a star, and Betelgeuse shows how far this reaches.

::: example ex:hrd-betelgeuse-luminosity (The luminosity of Betelgeuse)
Betelgeuse has $m_V = 0.50$ [@hoffleit1991]. A model of its pulsation, matched to its angular size, puts it at $d = \qty{168}{pc}$ [@joyce2020]. Its light is dimmed by dust by $A_V = 0.62$, and its bolometric correction is $BC_V = -1.57$ [@levesque2005]. Find $M_V$, $M_\mathrm{bol}$ and $L/L_\odot$.

With the dust, the distance modulus of @sec:dst-luminosity is $m_V - M_V = 5 \log_{10}(d/\qty{10}{pc}) + A_V$. Here $5 \log_{10} 16.8 = 6.13$, so
$$ M_V = 0.50 - 6.13 - 0.62 = -6.25 . $$
By @eq:hrd-bc, $M_\mathrm{bol} = -6.25 - 1.57 = -7.82$. By @eq:hrd-bol-luminosity,
$$ \frac{L}{L_\odot} = 10^{-0.4\,(-7.82 - 4.74)} = 10^{5.02} = 1.05 \times 10^5 . $$
Betelgeuse sends out about a hundred thousand times the power of the Sun. Without the correction we would have found $10^{-0.4\,(-6.25 - 4.81)} = 2.7 \times 10^4$ times the Sun in $V$, four times too little.
:::

The answer is only as good as the distance. The model gives $\qty{168}{pc}$ with a range from 153 to $\qty{195}{pc}$ [@joyce2020], and $L$ grows as $d^2$. So the luminosity lies between about $0.87 \times 10^5$ and $1.42 \times 10^5 L_\odot$. Betelgeuse also varies in brightness, so $m_V = 0.50$ is one moment of a changing star. @sec:hrd-the-diagram uses this luminosity and its temperature to find its size.

## Colours you can see

The lab below makes the first measure of this section, with the eye and with a phone, on four bright stars of Orion and Taurus.

::: lab lab:hrd-orion-colours (The colours of Orion) {kind=home kit=phone}
*Goal.* Rank four stars by colour with the eye, and again from a photo with the stars out of focus. Compare the order with their $B - V$.

*Kit.* A phone whose camera app has a manual mode, with focus and exposure time. A tripod, or a wall to rest the phone on, and a program that shows the red, green and blue values of a pixel. A red torch, a notebook and a second person.

*Set-up.* Choose a clear evening from January to March, when Orion is high in the south. Betelgeuse and Rigel sit at two opposite corners of Orion, and Bellatrix at the other upper corner. Aldebaran, in Taurus, lies to the upper right of Orion. Their colour indices are $-0.22$ for Bellatrix, $-0.03$ for Rigel, 1.54 for Aldebaran and 1.85 for Betelgeuse [@hoffleit1991]. Do not look them up again until you have finished.

*The eye.*

1. Stay ten minutes in the dark so that your eyes adapt.
2. Look at each star for half a minute, and write down its colour in your own words.
3. Rank the four stars from the bluest to the reddest.

*The phone.*

1. Set the focus by hand to about $\qty{1}{m}$. Each star then spreads into a disk some 20 pixels wide. A sharp star fills a few pixels, which saturate and turn white. At the nearest distance the disk grows past 100 pixels, and each pixel gets too little light.
2. Set the exposure to about $\qty{1}{s}$ and the sensitivity to ISO 400 or 800, and keep them the same for all photos.
3. Take three photos of each star while it is more than $\qty{30}{°}$ above the horizon. Low down, the air reddens every star.

*Analysis.*

1. In each disk, read the red value $R$ and the blue value $B$ of ten pixels, and take their means. Use only pixels that are not saturated, below about 240 of 255.
2. Find the ratio $B/R$ for each star, as the mean of its three photos.
3. Rank the four stars by $B/R$, from the largest to the smallest, and compare with the order of the eye and of $B - V$.

The values in a photo are not proportional to the light, because the phone bends them to look good on a screen. So $B/R$ gives the order of the colours, not their $B - V$, and a larger ratio should belong to a smaller $B - V$.

::: safety
Go out with another person, to a safe open place such as a yard, a field or a beach that you know in daylight. Do not climb onto a roof, a wall or a water tank to get a better view. Keep away from roads and from the edge of water in the dark. Tell someone where you are, and observe only on land where you may be. Use a red torch and watch your step. Never point the camera of the phone at the Sun or near it. Do not leave the tripod where people may trip over it.
:::
:::

::: check chk:hrd-colour-temperature
1. Star P has $B - V = 0.2$ and star Q has $B - V = 1.1$. Which is hotter, and which sends more of its light in $V$ for each unit in $B$?
2. A star moves twice as far from us, with no dust on the way. What happens to its $m_V$, and what happens to its $B - V$?
3. Why is $B - V$ a poor thermometer for a star of $\qty{40000}{K}$?
4. A star has $M_V = 1.0$ and $BC_V = -2.0$. Find $M_\mathrm{bol}$ and $L/L_\odot$.
:::
