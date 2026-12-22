---
title: Magnitudes
---

Astronomers seldom give the light of a star in watts per square metre. Instead they give a magnitude, on a scale older than the telescope. The scale runs backwards, and it is a logarithm, so it needs some care. Where does it come from, how do we compute with it, and how is it tied to the flux?

## Six classes

The scale began with the naked eye. About 150 CE Ptolemy listed more than a thousand stars in the *Almagest*, each with its place in the sky and its brightness [@ptolemy1998]. He sorted the stars into six classes, or magnitudes. The brightest stars were of the first magnitude, and the faintest that he could see were of the sixth. His list may go back to Hipparchus, three centuries earlier, but the catalogue of Hipparchus is lost.

@fig:tel-orion shows the stars of Orion with their modern magnitudes in the band $V$, which this section defines below. The figure has all the stars of the catalogue to magnitude 4.5 in the field. Rigel and Betelgeuse are near 0, the three stars of the belt near 2, and Meissa, the faintest named star, is at 3.54. The scale still runs backwards: the larger the magnitude, the fainter the star.

::: figure fig:tel-orion {fig=a1-04-orion width=0.7}
The bright stars of Orion as seen from the Earth, with east on the left. The area of each dot grows with the brightness of the star. The row of dots below the map gives the sizes for magnitudes 0 to 4. Nine stars carry their magnitudes in the band $V$ from the Bright Star Catalogue [@hoffleit1991]. All the stars of the catalogue to magnitude 4.5 in the field are drawn.
:::

But the classes of the old catalogues are not equal steps of flux. In the nineteenth century astronomers measured the light of stars of known class. They found that each class was fainter than the one before by a nearly fixed ratio, close to 2.5. In 1856 Norman Pogson proposed to fix the ratio, so that five magnitudes are exactly a factor of 100 in flux [@pogson1856]. His rule kept the old classes nearly where they were, and it holds today.

## Pogson's ratio

::: derivation der:tel-magnitude-difference (The magnitude difference of two stars)
Let two stars give the fluxes $F_{X,1}$ and $F_{X,2}$ at the Earth in the same band $X$, and have the magnitudes $m_{X,1}$ and $m_{X,2}$. Pogson's rule asks that each step of one magnitude be the same factor of flux, and that five steps make a factor of 100. One magnitude is then the factor $100^{1/5} = 10^{0.4} = 2.512$. A difference of $m_{X,1} - m_{X,2}$ magnitudes is that many steps, and the fainter star has the larger magnitude, so
$$ \frac{F_{X,2}}{F_{X,1}} = 10^{0.4 (m_{X,1} - m_{X,2})} . $$ {#eq:tel-flux-ratio}
Take the logarithm to base 10 of both sides, and multiply by $-2.5$:
$$ m_{X,1} - m_{X,2} = -2.5 \log_{10} \frac{F_{X,1}}{F_{X,2}} . $$ {#eq:tel-magnitude-difference}
:::

The number $m_X$ is the **apparent magnitude** of a star in the band $X$. It measures the flux at the Earth on a log scale, and it is larger for a fainter star. The word "apparent" says that it measures the light that arrives here, not the light that the star sends out. The index $X$ names the band of wavelengths in which the flux is measured, and this section comes back to it below. A star brighter than magnitude 0 has a negative magnitude: Sirius, the brightest star of the night sky, has $m_V = -1.46$.

@fig:tel-magnitude-ratio plots @eq:tel-flux-ratio, and on a log scale of flux the line is straight. A difference of 2.5 magnitudes is a factor of 10, five magnitudes are a factor of 100, and ten magnitudes a factor of $10^4$. Two numbers are worth keeping in mind: one magnitude is a factor of about 2.5, and a factor of 2 in flux is $2.5 \log_{10} 2 = 0.75$ magnitude.

::: figure fig:tel-magnitude-ratio {fig=a1-04-magnitude-ratio width=0.8 interactive=tel-magnitudes}
The ratio of the fluxes of two stars against their difference in magnitude, @eq:tel-flux-ratio, on a log scale. One magnitude is a factor of 2.512, and each 2.5 magnitudes is a factor of 10. The point marks Sirius against Polaris (@ex:tel-sirius-polaris).
:::

::: example ex:tel-sirius-polaris (Sirius and Polaris)
In the band $V$, Sirius gives the flux $F_{V,1} = \qty{1.24e-8}{W/m^2}$ at the Earth, and Polaris gives $F_{V,2} = \qty{5.04e-10}{W/m^2}$. Find the difference of their magnitudes. Which star looks brighter?

By @eq:tel-magnitude-difference,
$$ m_{V,1} - m_{V,2} = -2.5 \log_{10} \frac{\qty{1.24e-8}{W/m^2}}{\qty{5.04e-10}{W/m^2}} = -2.5 \log_{10} 24.6 = -3.48 . $$
Sirius has the smaller magnitude, so it looks brighter, by 3.48 magnitudes. The Bright Star Catalogue gives $m_V = -1.46$ for Sirius and $m_V = 2.02$ for Polaris [@hoffleit1991], which differ by the same 3.48. The two fluxes come from these magnitudes by the zero point of @eq:tel-zero-point below. Polaris is famous for its place near the pole, not for its brightness.
:::

## Adding the light of two stars

Magnitudes do not add; fluxes do. Two stars too close to be seen apart give the sum of their fluxes. To find the magnitude of the pair, turn each magnitude into a flux, add the fluxes, and turn the sum back into a magnitude. By @eq:tel-flux-ratio, a star of magnitude $m_X$ gives $10^{-0.4 m_X}$ times the flux of a star of magnitude 0. So two stars of magnitudes $m_{X,1}$ and $m_{X,2}$ together have the magnitude
$$ m_X = -2.5 \log_{10} \left( 10^{-0.4 m_{X,1}} + 10^{-0.4 m_{X,2}} \right) . $$ {#eq:tel-sum}

::: example ex:tel-double-star (The two stars of Alpha Centauri)
To the eye, Alpha Centauri is one star. A small telescope splits it into A, with $m_{V,1} = -0.01$, and B, with $m_{V,2} = 1.33$ [@hoffleit1991]. Find the magnitude of the pair.

In units of the flux of a star of magnitude 0, the two fluxes are
$$ 10^{-0.4 \times (-0.01)} = 1.009 , \qquad 10^{-0.4 \times 1.33} = 0.294 , $$
and their sum is 1.303. By @eq:tel-sum,
<!-- phb:allow N002 the check reads log_10 as the natural log here; -2.5 log_10 1.303 is -0.29 -->
$$ m_V = -2.5 \log_{10} 1.303 = -0.29 . $$
The pair is 0.28 magnitude brighter than A. Star B adds 29 percent to the light of A, @fig:tel-double-star, but less than a third of a magnitude.
:::

::: figure fig:tel-double-star {fig=a1-04-double-star width=0.5}
The light of Alpha Centauri A and B and of the pair (@ex:tel-double-star). It is shown as fluxes in units of the flux of a star of magnitude 0. The fluxes add, $1.009 + 0.294 = 1.303$. The scale of magnitudes on the right is not even, and the pair is at $-0.29$.
:::

Two equal stars together are $2.5 \log_{10} 2 = 0.75$ magnitude brighter than either. A faint companion changes the magnitude little: a star 5 magnitudes fainter adds 1 percent of the light, and 0.01 magnitude.

## Bands and filters

A magnitude depends on the colours of light that the detector counts. The eye, a photographic plate and a CCD each respond to a different range of wavelengths. So a red star can look brighter to one than to another. Each magnitude is therefore measured through a filter that passes a fixed range of wavelengths, a **photometric band**. The index $X$ of $m_X$ names the band.

@fig:tel-passbands shows the bands $U$, $B$, $V$, $R$ and $I$ of the Johnson and Cousins system, as Bessell defined them [@bessell1990]. It also shows the wide band $G$ of the Gaia spacecraft [@riello2021]. The band $V$, for visual, follows the eye. At half its peak it passes light from about 510 to 580 nm, and its pivot wavelength is 548 nm. $U$ lies in the near ultraviolet, $B$ in the blue, $R$ in the red and $I$ in the near infrared. The curve of $G$ is the response of the whole instrument, with a peak of 0.72. At half its peak it passes light from about 400 to 860 nm, so it collects more light than any of the narrow bands.

::: figure fig:tel-passbands {fig=a1-04-passbands width=1}
The transmission of the bands $U$, $B$, $V$, $R$ and $I$ of Bessell [@bessell1990], against the wavelength, each scaled to a peak of 1. The dashed curve is the response of the band $G$ of Gaia, with a peak of 0.72 [@riello2021]. The curves come from the SVO Filter Profile Service [@svo2026].
:::

The same star has a different magnitude in each band. The difference $m_B - m_V$, the colour index $B - V$, tells a blue star from a red one. A red star gives less light in $B$ than in $V$, so its $B - V$ is larger. Rigel has $B - V = -0.03$ and Betelgeuse $1.85$ [@hoffleit1991]. Chapter 8 uses the colour index as a thermometer of the stars.

## The zero point

@eq:tel-magnitude-difference fixes only differences. To give each star its own magnitude, each band needs a zero point, the flux $F_{X,0}$ of a star of magnitude 0 in the band. Then
$$ m_X = -2.5 \log_{10} \frac{F_X}{F_{X,0}} . $$ {#eq:tel-zero-point}
In the Johnson and Cousins system the zero point is set, near enough, by the star Vega, which has $m_V = 0.03$ [@hoffleit1991]. For the band $V$ the SVO gives the zero point as $\qty{3.63e-11}{W/m^2}$ for each nanometre of wavelength, over an effective width of 89.3 nm [@svo2026]. A star of magnitude 0 thus gives about $F_{V,0} = \qty{3.24e-9}{W/m^2}$ in the band $V$.

The Sun gives about $\qty{164}{W/m^2}$ in the band $V$ at 1 au, 12 percent of its whole flux [@svo2026]. Then @eq:tel-zero-point gives $m_V = -2.5 \log_{10}(\qty{164}{W/m^2} / \qty{3.24e-9}{W/m^2}) = -26.76$ for the Sun. JPL Horizons gives a mean of $-26.74$ over 2027 [@horizons2026], close to it. But other systems, such as the AB system of many modern surveys, use other zero points. So a magnitude is complete only with its band and its system.

## From the Sun to the faintest galaxies

@fig:tel-ladder puts some magnitudes on one scale. The Sun, at $-26.7$, and the full Moon, at $-12.9$ at its brightest in 2027, are far brighter than any star. Venus reaches $-4.6$, brighter than Sirius at $-1.46$. In a dark sky the eye sees stars to about magnitude 6 [@fraknoi2022], and the lab of @sec:tel-dark-sky-lab measures the limit of your own sky. Pluto, at 14.5, needs a telescope. The longest exposures of the JWST reach galaxies of about magnitude 31, on the AB scale [@robertson2024].

::: figure fig:tel-ladder {fig=a1-04-ladder width=0.5}
Apparent magnitudes from the Sun to the faintest galaxies, with fainter down. The Sun (its mean over 2027), the full Moon, Venus, Jupiter and Pluto (at their brightest in 2027) are from JPL Horizons [@horizons2026], in $V$. Sirius, Vega and Polaris, also in $V$, are from the Bright Star Catalogue [@hoffleit1991]. The faintest stars that the eye sees in a dark sky are near 6. The faintest JWST galaxies are near 31 on the AB scale [@robertson2024].
:::

From the Sun to these galaxies is about 58 magnitudes, a factor of about $10^{23}$ in flux. A linear scale cannot show such a range on one page; the log scale of magnitudes can. The next section asks how a telescope reaches so far down the ladder.

::: check chk:tel-magnitudes
1. Two stars differ by 7.5 magnitudes in the same band. What is the ratio of their fluxes?
2. One star gives 50 times the flux of another in the same band. Find the difference of their magnitudes.
3. A star has $m_V = 5.0$ and $m_B = 6.2$. Is it bluer or redder than Vega, whose $B - V$ is near 0?
4. Ptolemy's scale starts at the first magnitude. Why do the Sun and Sirius have negative magnitudes on the modern scale?
:::
