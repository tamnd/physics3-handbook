---
title: The Hertzsprung-Russell diagram
---

Each star now carries two numbers that we can measure without seeing its disk. Its parallax and its magnitude give its luminosity, as in @ex:hrd-betelgeuse-luminosity, and its colour or its spectrum gives the temperature of its surface. Two numbers for each star invite a graph, with one number on each axis. This section draws that graph and reads it: which stars are common, which are rare, and how large each one is.

## Two numbers on two axes

In 1913 the American astronomer Henry Norris Russell plotted the luminosities of stars against their spectral classes. The Danish astronomer Ejnar Hertzsprung had made a similar study in 1911, independently [@fraknoi2022, Section 18.4]. Both found the same pattern, and Russell printed his graph in Nature in 1914 [@russell1914].

The **Hertzsprung-Russell diagram**, or HR diagram, is a graph of the luminosity of stars against the temperature of their surfaces. Each axis can take several forms. Up the page runs the luminosity, the absolute magnitude $M_V$ or $M_G$, or the bolometric magnitude $M_\mathrm{bol}$. Along the page runs the effective temperature, the spectral class or a colour index. Two habits come from Russell's graph and still hold. The temperature grows to the left, in the order O B A F G K M of @sec:hrd-spectral-classes. Bright stars sit at the top, so the scale of magnitude runs downwards, from large numbers at the bottom to small ones at the top.

@fig:hrd-russell is a diagram in Russell's manner, absolute magnitude against spectral class, that joins two groups of stars. The filled dots are the stars within $\qty{10}{pc}$ of the Sun, all the stars of a small volume [@reyle2021]. The hollow circles are the brightest stars of the sky, with those of Orion and the Big Dipper, from Hipparcos [@vanleeuwen2007].

::: figure fig:hrd-russell {fig=a1-08-russell width=0.8}
Absolute magnitude $M_V$ against spectral class, in the manner of Russell [@russell1914]. Filled dots: the 237 stars within $\qty{10}{pc}$ of the Sun [@reyle2021] that have a $V$ magnitude and a class from O to M. Hollow circles: 34 bright stars of the sky, of Orion and of the Big Dipper, with the types and parallaxes of Hipparcos [@vanleeuwen2007]. $M_V$ is found from $V$ and the parallax with no correction for dust. The line is the main sequence of the mean dwarfs [@pecaut2013]. The brightest star of the graph is Alnilam, at $M_V = -7.2$.
:::

The two groups look different. Of the 237 near stars, 172 are of class M, and all of these are fainter than $M_V = 8$. Of all 237, 226 lie within 2 magnitudes of the line, so the near stars form one narrow band. The bright stars spread far above that band. The brightest, Alnilam in the belt of Orion, sends out about 65 000 times the light of the Sun in $V$.

Why do the two groups differ? The near stars are a census: every star in a small sphere, faint or not. A bright star of the sky is a different sample. A luminous star looks bright from far away, so it enters the list from a huge volume. The bright stars of the sky are therefore mostly rare, luminous stars, seen across hundreds of parsecs. To learn which stars are common, count all the stars in a volume, and to see the rare kinds, look far.

## The main sequence and the rest

@fig:hrd-gaia-100pc counts the stars of a volume a thousand times larger, the sphere of $\qty{100}{pc}$ around the Sun. Gaia measured the parallax, the magnitude $G$ and the colour $G_\mathrm{BP} - G_\mathrm{RP}$ of each star (@sec:hrd-colour-temperature). The diagram holds 227 629 stars with good measures [@vallenari2023; @babusiaux2018], so it shows the density of stars, not single dots. Three groups stand out.

The **main sequence** is the band of the HR diagram from hot, luminous stars at the upper left down to cool, faint ones. About 94 percent of the stars of @fig:hrd-gaia-100pc lie on it, the Sun among them. A G2 V star has $G_\mathrm{BP} - G_\mathrm{RP} = 0.82$ and $M_G = 4.64$ [@pecaut2013], in the middle of the band. Is the main sequence a path that a star travels as it ages? It is not. Its stars differ in mass, from the light ones at the lower right to the heavy ones at the upper left [@fraknoi2022, Section 18.4]. The rest of this chapter shows how the mass sets the place.

A **giant star** is a star far more luminous than a main-sequence star of the same temperature, so it lies above the main sequence. The giants of @fig:hrd-gaia-100pc sit to the upper right, cool and luminous, with a dense knot near $G_\mathrm{BP} - G_\mathrm{RP} = 1.2$ and $M_G = 0.5$. They make up fewer than 1 percent of the stars within $\qty{100}{pc}$. The supergiants, the luminosity class I of @sec:hrd-spectral-classes, lie higher still. They are so rare that the sphere of $\qty{100}{pc}$ holds almost none, but Rigel and Betelgeuse in @fig:hrd-russell are two of them.

The third group lies at the lower left, below the main sequence. At the same magnitude they are far bluer than the stars of the main sequence, so far hotter. Yet in the band $G$ they are about a hundred to ten thousand times fainter than the Sun. They are the white dwarfs, between 5 and 6 percent of the stars of the figure. Chapter 9 explains what they are, and here we ask only how large they must be.

The shares are close to those of a larger census [@fraknoi2022, Section 18.4]. It puts 90 percent of stars on the main sequence, about 10 percent among the white dwarfs and under 1 percent among the giants. The exact numbers depend on where the borders between the groups are drawn and on which faint stars a survey can see. The common star near the Sun is a cool, faint dwarf of the main sequence, and not a star like Sirius or Rigel.

## Lines of equal radius

The diagram also tells the size of a star. By @eq:str-luminosity-radius, $L = 4 \pi R^2 \sigma T_\mathrm{eff}^4$. Divide by the same law for the Sun, and the constants cancel:
$$ \frac{R}{R_\odot} = \sqrt{\frac{L}{L_\odot}} \left( \frac{T_\odot}{T_\mathrm{eff}} \right)^2 , $$ {#eq:hrd-radius}
with $T_\odot = \qty{5772}{K}$, the effective temperature of the Sun (@eq:str-teff). At a fixed temperature, a star a hundred times more luminous is ten times larger. At a fixed luminosity, a star twice as hot is four times smaller.

Take the logarithm of $L/L_\odot = (R/R_\odot)^2 (T_\mathrm{eff}/T_\odot)^4$:
$$ \log_{10} \frac{L}{L_\odot} = 2 \log_{10} \frac{R}{R_\odot} + 4 \log_{10} \frac{T_\mathrm{eff}}{T_\odot} . $$
On a diagram of $\log L$ against $\log T_\mathrm{eff}$, all the stars of one radius lie on a straight line. Each step of a factor 10 in radius moves the line up by 2 in $\log L$. @fig:hrd-radius-lines draws these lines from $0.001$ to $1000\,R_\odot$.

::: figure fig:hrd-radius-lines {fig=a1-08-radius-lines width=0.8 interactive=hrd-diagram}
Luminosity against effective temperature, both on log scales, with the temperature growing to the left. The grey lines join the points of equal radius by @eq:hrd-radius, from $0.001$ to $1000\,R_\odot$. The joined dots are the mean dwarfs of the main sequence [@pecaut2013]. The named stars are the Sun, Sirius A and B [@bond2017], Rigel [@przybilla2006] and Betelgeuse, with the luminosity of @ex:hrd-betelgeuse-luminosity and the temperature of [@levesque2005].
:::

The figure sorts the stars by size at a glance. The main sequence crosses the lines of radius slowly: its stars range from about a tenth of the Sun's radius to about ten times. Stars to the upper right are large, and stars to the lower left are small, hence the names of the groups: giants and dwarfs.

::: example ex:hrd-betelgeuse-radius (The radius of Betelgeuse)
@ex:hrd-betelgeuse-luminosity gave Betelgeuse $L = 1.05 \times 10^5 L_\odot$, and its spectrum gives $T_\mathrm{eff} = \qty{3650}{K}$ [@levesque2005]. Find its radius in solar radii and in astronomical units.

By @eq:hrd-radius,
$$ \frac{R}{R_\odot} = \sqrt{1.05 \times 10^5} \left( \frac{\qty{5772}{K}}{\qty{3650}{K}} \right)^2 = 324.0 \times 2.501 = 810 . $$
With $R_\odot = \const{R_sun}$ and $\qty{1}{au} = \const{au}$, one solar radius is $\qty{0.004651}{au}$, so $R = 810 \times \qty{0.004651}{au} = \qty{3.77}{au}$. Placed at the centre of the solar system, Betelgeuse would swallow the orbits of Mercury, Venus, the Earth and Mars.

The model of Joyce and others, which fits the pulsation and the measured angular size, gives $764^{+116}_{-62}\,R_\odot$ [@joyce2020]. Our value lies inside that range, and its own error comes mostly from the distance. The range of 153 to $\qty{195}{pc}$ changes $L$ as $d^2$, so $R$ as $d$: from 740 to $940\,R_\odot$.
:::

::: example ex:hrd-sirius-b-radius (The radius of Sirius B)
Sirius B, the faint companion of Sirius, has $T_\mathrm{eff} = \qty{25369}{K}$ and $L = 0.02448\,L_\odot$ [@bond2017]. Find its radius in solar radii, in kilometres and in radii of the Earth.

By @eq:hrd-radius,
$$ \frac{R}{R_\odot} = \sqrt{0.02448} \left( \frac{\qty{5772}{K}}{\qty{25369}{K}} \right)^2 = 0.1565 \times 0.05177 = 0.00810 . $$
Bond and others find $0.008098\,R_\odot$ from the same data [@bond2017]. With $R_\odot = \const{R_sun}$, the radius is $0.00810 \, R_\odot = \qty{5640}{km}$. The Earth has a mean radius of $\bar{R}_\oplus = \const{R_E_mean}$, so Sirius B is 0.88 times as large as the Earth.

The star is four times hotter than the Sun, so each square metre of it sends out $4.4^4 \approx 370$ times more power. Yet it sends out only 2.4 percent of the power of the Sun, so its area must be about 15 000 times smaller. Bond and others also weigh it at $1.018\,M_\odot$ [@bond2017]: the mass of the Sun in a ball the size of the Earth.
:::

@fig:hrd-to-scale draws these stars to scale. Sirius B is a little smaller than the Earth. Sirius A, a star of the main sequence, is 1.7 times wider than the Sun. Betelgeuse would reach past the orbit of Mars. The same law, @eq:str-luminosity-radius, gives all three sizes, and only the place of each star on the diagram differs.

::: figure fig:hrd-to-scale {fig=a1-08-to-scale width=1}
Three stars to scale, each panel with its own scale bar. (a) Sirius B, of radius $0.008098\,R_\odot$ [@bond2017], beside the Earth. (b) Sirius A, of radius $1.714\,R_\odot$ [@bond2017], beside the Sun. (c) Betelgeuse, of radius $764\,R_\odot$ [@joyce2020], with the Sun as a dot at its centre and the orbits of the Earth, Mars and Jupiter.
:::

::: check chk:hrd-the-diagram
1. On an HR diagram, where do you find a star that is cool and luminous? One that is hot and faint?
2. Why are most of the brightest stars of the night sky luminous stars, though such stars are rare?
3. Two stars have the same temperature, and one is 400 times more luminous. How many times larger is its radius?
4. A star has $T_\mathrm{eff} = \qty{11544}{K}$ and $L = 4 \times 10^{-4}\,L_\odot$. Find its radius. In which group of the diagram does it lie?
:::
