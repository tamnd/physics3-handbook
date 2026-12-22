---
title: The surface and the cycle
---

The Sun is a ball of gas, yet it has a sharp edge. Seen through a pinhole or in a photo from space, @fig:str-opening, its disk ends cleanly against the black sky. This section asks what that edge is, and what we can learn from the light that leaves it. The spots on the disk then lead to the magnetic field of the Sun and to a cycle of eleven years. Above the surface lies a thin hot gas that only an eclipse shows to the eye.

## The photosphere

Why does a ball of gas show a surface at all? The light we see leaves the Sun from a thin layer, the **photosphere**. Below it the gas is so dense that light cannot pass, and above it the gas is so thin that light streams out freely. The change from opaque to transparent takes a little over 400 km [@fraknoi2022, Section 15.1]. From the Earth, 400 km on the Sun spans $\qty{400}{km}/\qty{1.496e8}{km} = \qty{2.7e-6}{rad}$, or $\qty{0.55}{″}$. That is a hundred times finer than the eye can split, so the edge looks sharp. The temperature of the photosphere is about $\qty{5800}{K}$, close to the effective temperature $\qty{5772}{K}$ of @eq:str-teff.

## Darker at the edge

Look closely at an image of the Sun that keeps its true brightness. The disk is not evenly bright: it fades towards the edge, @fig:str-limb. This **limb darkening** shows that the temperature falls with height in the photosphere. At the centre of the disk we look straight down, and the light that reaches us comes from deep, hot gas. Near the edge, or limb, we look in at a slant. Our line of sight then reaches the same thickness of gas higher up, where the gas is cooler and sends out less light.

::: figure fig:str-limb {fig=a1-07-limb width=1}
(a) The Sun on 8 May 2024 by the HMI of SDO, with the darkening towards the edge kept, in eight shades of grey [@jsoc2026]. The shades show only the order of brightness, as the grey values of this image are not a calibrated intensity. (b) The brightness across the disk by the Eddington approximation, @eq:str-limb, as a fraction of the brightness at the centre. Courtesy of NASA/SDO and the AIA, EVE, and HMI science teams.
:::

A simple model, the Eddington approximation, gives the brightness $I$ at a point of the disk as a fraction of the central brightness $I_\mathrm{c}$ [@carroll2007]:
$$ \frac{I}{I_\mathrm{c}} = \frac{2 + 3\cos\theta}{5} . $$ {#eq:str-limb}
Here $\theta$ is the angle between our line of sight and the vertical at that point of the surface. A point at the distance $r$ from the centre of the disk has $\cos\theta = \sqrt{1 - r^2/R_\odot^2}$. At half the radius the disk keeps 0.92 of the central brightness. At $0.8\,R_\odot$ it keeps 0.76, and at the edge only 0.4. Most of the fading happens in the last fifth of the radius.

## Granulation

At high resolution the photosphere is not smooth. It is covered with bright cells, the granules, with dark lanes between them, @fig:str-granulation. They are the tops of the convection of @sec:str-interior. Hot gas rises in the middle of each cell at 2 to 3 km/s, spreads out, cools and sinks again in the lanes. A granule is 700 to 1000 km across and lasts 5 to 10 minutes. Its middle is 50 to 100 K hotter than the lanes [@fraknoi2022, Section 15.1]. Larger cells, the supergranules, are about 35 000 km across and last about a day.

::: figure fig:str-granulation {fig=a1-07-granulation width=1}
Granulation, drawn, not an image. (a) A patch of the photosphere $\qty{8000}{km}$ by $\qty{4000}{km}$ seen from above: bright granules about $\qty{1000}{km}$ across, with dark lanes between them. (b) A cut through such cells: hot gas rises in the middle of each cell, spreads out at the surface, cools and sinks in the lanes. Not to scale in depth. Sizes after @fraknoi2022, Section 15.1.
:::

A granule of 1000 km spans about $\qty{1.4}{″}$ from the Earth, near the blur of the air. Good telescopes on the ground and in space resolve it, but the images of @fig:str-opening do not.

## Sunspots

The dark spots on the disk are the **sunspots**. @fig:str-sunspot shows the large group 13664 of May 2024. Each spot has a dark core, the umbra, inside a lighter grey rim, the penumbra. A large spot is wider than the Earth, and this group spanned more than 200 000 km. Spots last from hours to months [@fraknoi2022, Section 15.2].

::: figure fig:str-sunspot {fig=a1-07-sunspot width=1}
The group of spots 13664 on 8 May 2024 by the HMI of SDO [@jsoc2026], in a box of 325 by 195 arcseconds, north up and west to the right. (a) In visible light, drawn in levels: the umbrae darkest, the penumbrae in two shades of grey. The disk of the Earth and a bar of $\qty{50000}{km}$ give the scale. (b) The magnetic field along the line of sight over the same box: red where it points towards us, dark grey where it points away, white where it is weaker than $\qty{0.01}{T}$. Courtesy of NASA/SDO and the AIA, EVE, and HMI science teams.
:::

A spot is dark only beside the brighter photosphere around it. The umbra is at about $\qty{3800}{K}$, against $\qty{5800}{K}$ for the photosphere [@fraknoi2022, Section 15.2]. By the law of Stefan and Boltzmann, each square metre of the umbra sends out
$$ \left( \frac{\qty{3800}{K}}{\qty{5800}{K}} \right)^4 = 0.18 $$
of the power of the photosphere. Cut out and seen on its own, the umbra would still shine brightly.

The spots are cooler because of a magnetic field. In 1896 Pieter Zeeman found that a magnetic field splits a spectral line into several lines [@fraknoi2022, Section 15.2]. The size of the split gives the strength of the field, and the polarisation of the light shows its direction. Measured this way, every spot holds a strong magnetic field. The field slows the rising gas under the spot, so less heat reaches its surface. Panel (b) of @fig:str-sunspot shows this field. Over the umbrae of 13664 the field along the line of sight reaches $\qty{0.19}{T}$. Over most of the quiet photosphere it stays below $\qty{0.01}{T}$. The field points out of the Sun in some spots and into it in others, so a group holds patches of both signs.

## The eleven-year cycle

The number of spots is not steady. Heinrich Schwabe counted them from 1826 to 1850 and found that the number rises and falls over about ten years [@fraknoi2022, Section 15.2]. Today the World Data Center SILSO in Brussels keeps the record. Its sunspot number counts ten for each group and one for each spot, from many observers [@clette2016]. @fig:str-sunspot-number shows the record since 1749 [@silso2026].

::: figure fig:str-sunspot-number {fig=a1-07-sunspot-number width=1}
The sunspot number since 1749: the monthly mean (grey) and the mean over 13 months (red), with the number of each cycle at its maximum. Data: WDC-SILSO, Royal Observatory of Belgium, Brussels [@silso2026; @clette2016].
:::

The rise and fall is the **solar cycle**. Since 1755 the record holds 24 full cycles. They last from 9 to 13.7 years, 11.0 years on average. Their heights differ a great deal: the smoothed maximum of cycle 19, in 1958, reached 285, while cycle 24, in 2014, reached only 116. Cycle 25 peaked in October 2024 at 161.

The spots also move. At the start of a cycle they appear at latitudes of about 25 to 30 degrees, north and south. As the cycle goes on they appear closer to the equator, and the last spots of a cycle lie at about 5 to 10 degrees. Plotted as latitude against time, the spots of each cycle form a pair of wings, @fig:str-butterfly, and the plot is called the butterfly diagram [@hathaway2015]. In cycle 23 the mean latitude of the spots was 22 degrees in its first two years and 8 degrees in its last two.

::: figure fig:str-butterfly {fig=a1-07-butterfly width=1}
The butterfly diagram: the latitude $\phi$ of the sunspots against time since 1874. Each cell is four rotations of the Sun, about 0.3 year, by a band of 2 degrees. It is shaded where spots covered it, darker for a larger area. Data: Royal Greenwich Observatory and USAF/NOAA, compiled by NASA/MSFC [@hathaway2015; @msfc2026], and NOAA Solar Region Summaries from 2016 [@swpc2026srs].
:::

The magnetic field has a cycle of its own. Take the leading spot of a pair, the one ahead as the Sun turns. Its field has one sign in the north and the other in the south. At each new cycle the signs swap [@hathaway2015]. The field therefore comes back to its starting state only after two cycles, about 22 years [@fraknoi2022, Section 15.2].

## The corona and the solar wind

Above the photosphere the temperature first falls a little, and then it rises, @fig:str-atmosphere. In the chromosphere, a layer 2000 to 3000 km thick, the gas reaches about $\qty{10000}{K}$. Then, through a thin transition region, the temperature leaps to a million kelvin and more. This outer atmosphere is the **corona** [@fraknoi2022, Section 15.1].

::: figure fig:str-atmosphere {fig=a1-07-atmosphere width=0.8}
The temperature of the atmosphere of the Sun against the height above the visible surface, as a schematic after @fraknoi2022, Section 15.1. The temperature axis is logarithmic. The photosphere and the thin transition region are shaded.
:::

The corona is hot but thin. At its base it holds about $10^9$ atoms in each cubic centimetre, against $10^{16}$ in the upper photosphere [@fraknoi2022, Section 15.1]. So little gas sends out little light, about half as much as the full Moon [@fraknoi2022, Section 15.1]. The blue sky of the day hides it. When the Moon covers the photosphere in a total eclipse, the corona shines as a pale halo around the black disk. Such an eclipse crossed Greenland, Iceland and Spain on 12 August 2026. What keeps the corona so hot, above a surface of 5800 K, is still not fully known. Most answers point to the magnetic field, which carries energy up from the convection below.

The corona is too hot to stay bound to the Sun. Its gas streams out into space as the **solar wind**, at about 400 km/s near the Earth. The wind carries away one to two million tonnes each second [@fraknoi2022, Section 15.1]. At this speed it crosses the $\qty{1.496e8}{km}$ to the Earth in about four days. The wind takes less mass from the Sun than the light does: by @ex:str-mass-loss, the light carries off 4.26 million tonnes each second.

::: check chk:str-surface
1. Why does the edge of the Sun look sharp, although the Sun is a ball of gas?
2. By @eq:str-limb, what fraction of the central brightness does the disk keep at $0.9\,R_\odot$ from the centre?
3. An umbra has a temperature of $\qty{4300}{K}$. What fraction of the power of a square metre of the photosphere at $\qty{5800}{K}$ does a square metre of it send out?
4. At what latitudes do the spots appear at the start of a cycle, and at what latitudes at its end?
5. Why can we see the corona with the eye only during a total eclipse?
:::
