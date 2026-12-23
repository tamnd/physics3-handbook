---
title: Young's slits
---

Cut two slits close together in a piece of foil and shine a laser pointer through them. A row of red bars crosses a far wall, bright and dark in turn. In 1804 Young split one beam of sunlight with a thin card, and later forms of his experiment use two slits (@sec:itf-split). How far apart are the bars, and what does their spacing tell us about the light? This section finds the spacing and looks at the fringes in white light and with a mirror. Then it follows Young as he turns old measurements into wavelengths.

::: safety
Use a laser pointer of class 2 or lower, with a power of less than \qty{1}{mW}. Never look into the beam, and never point it at a person, an animal or a vehicle. Watch the spot on the wall, not the pointer, and keep mirrors and glass out of the beam.
:::

## Two slits

The two slits of @fig:ifr-young are lit by one wave that comes from a single narrow slit S. Each of them lets through a part of the same wavefront. The two parts come from one source, so their phases jump together, and their phase difference stays fixed. Splitting one wave across its front in this way is **wavefront division**. Each slit then sends light to all parts of the screen, where the two beams overlap.

::: figure fig:ifr-young {fig=e3-07-young width=1}
Young's two slits. (a) The layout, not to scale. Light from the slit S reaches the slits $S_1$ and $S_2$, a distance $d$ apart, in step, and the screen is at the distance $L$. Light that reaches the point P at the height $y$ and the angle $\theta$ has the path difference $d\sin\theta$, which the small right triangle shows. (b) The fringes for $d = \qty{0.25}{mm}$, $L = \qty{2.0}{m}$ and $\lambda = \qty{632.8}{nm}$, as a strip and as a curve of the irradiance, with the spacing \qty{5.06}{mm}.
:::

::: derivation der:ifr-spacing (The spacing of the fringes)
Let the slits be narrow and lit in step, and let the screen be far away, $L \gg d$. The path difference to P is $\Delta = d\sin\theta$, as M2 found (@eq:itf-far-delta), and P is at the height $y = L\tan\theta$. For small angles $\sin\theta \approx \tan\theta \approx y/L$, so $\Delta \approx dy/L$, and in air @eq:ifr-phase gives
$$ \delta = \frac{2\pi d y}{\lambda L} . $$
The fringe is bright where $\Delta$ is a whole number $m$ of wavelengths, at $y_m = m\lambda L/d$. So neighbouring bright fringes are the distance
$$ \Delta y = \frac{\lambda L}{d} $$ {#eq:ifr-spacing}
apart, and the dark fringes lie halfway between them. With two equal beams, @eq:ifr-two-beam becomes
$$ I = 4I_1\cos^2\frac{\pi d y}{\lambda L} . $$ {#eq:ifr-young}
:::

The spacing grows with the wavelength and with the distance to the screen, and it shrinks as the slits move apart. Real slits have a width, and each slit by itself spreads its light by diffraction (@sec:itf-light). The fringes then fade away from the middle of the screen, inside the pattern of one slit, which Chapter 10 finds. Here we take the slits so narrow that each of them lights the whole region that we look at.

::: example ex:ifr-young-slits (Two slits 0.25 mm apart)
The light of a helium-neon laser, $\lambda = \qty{632.8}{nm}$, falls on two narrow slits $d = \qty{0.25}{mm}$ apart, and a screen is $L = \qty{2.0}{m}$ away. Find the spacing of the fringes and the angle between neighbouring bright fringes. Then find the spacing for a green laser of \qty{532}{nm}.

*Estimate.* The angle is about $\lambda/d \approx 0.6/250 \approx 2.5 \times 10^{-3}$, and at \qty{2}{m} this gives about \qty{5}{mm}.

*Solution.* @eq:ifr-spacing gives
$$ \Delta y = \frac{\qty{632.8e-9}{m} \times \qty{2.0}{m}}{\qty{0.25e-3}{m}} = \qty{5.06}{mm} . $$
The angle is $\lambda/d = \qty{2.53}{mrad}$, or $0.145^\circ$. For green light the spacing falls in proportion to the wavelength, to $\Delta y = \qty{4.26}{mm}$.

*Check.* The fifth bright fringe is at $y = \qty{25.3}{mm}$, where $\theta = 0.0127$. There $\sin\theta$ and $\tan\theta$ differ by less than one part in $10^4$, so the small angles do no harm.
:::

Now return to @fig:ifr-predict, where each beam by itself would give $I_1$ on the wall. With both slits open, the bright fringes have $4I_1$ and the dark fringes have zero. A card over one slit leaves $I_1$ everywhere near the middle of the wall. So the dark places get brighter, from zero to $I_1$, and the bright places fall to a quarter of their irradiance. Taking away the light of one slit makes some places brighter.

## Fringes in white light

A lamp sends out all colours at once, and each colour makes its own fringes, with its own spacing $\lambda L/d$. At $y = 0$ the two paths are equal, and every colour has a bright fringe there, so the central fringe is white. Beside it the fringes of blue light come first and those of red light come last. So the first bright fringe has a blue inner edge and a red outer edge (@fig:ifr-white-fringes).

::: figure fig:ifr-white-fringes {fig=e3-07-white-fringes width=1}
Young's fringes for $d = \qty{0.25}{mm}$ and $L = \qty{2.0}{m}$, with colours computed from the spectrum. (a) Red light of \qty{632.8}{nm} gives equal fringes \qty{5.06}{mm} apart. (b) White light with equal power from 380 to \qty{780}{nm} gives a white central fringe $m = 0$. A few strongly coloured fringes lie beside it, and farther out the colours grow pale.
:::

Farther out, the bright fringes of one colour fall on the dark fringes of another. After two or three fringes the colours mix and grow pale, and farther out the screen looks evenly lit. This fits the coherence length of white light, about \qty{1}{\micro m} (@sec:ifr-two-beams). The path difference $dy/L$ reaches \qty{1}{\micro m} at $y = \qty{8}{mm}$, less than two fringes from the middle. The white central fringe marks the place where the two paths are equal. The second half of the chapter uses it to set two paths equal in an interferometer.

## Lloyd's mirror

In 1834 Humphrey Lloyd made fringes with one slit and a mirror [@lloyd1837]. Light from a narrow slit S skims over a flat plate of glass and reflects at near grazing incidence (@fig:ifr-lloyd). The reflected light seems to come from the image S′ of the slit, as far below the surface as S is above it. So the direct and the reflected light act as two slits a distance $2h$ apart. They come from one slit, so @eq:ifr-spacing gives the spacing
$$ \Delta y = \frac{\lambda L}{2h} . $$ {#eq:ifr-lloyd}

::: figure fig:ifr-lloyd {fig=e3-07-lloyd width=1}
Lloyd's mirror. (a) The layout, not to scale. The slit S is at the height $h$ above a flat glass mirror, and its image S′ is at the depth $h$ below it. The direct and the reflected rays meet at P on the screen. (b) The irradiance above the plane of the mirror for $h = \qty{0.50}{mm}$, $L = \qty{1.0}{m}$ and $\lambda = \qty{632.8}{nm}$. The fringe at the mirror, $y = 0$, is dark, and the spacing is \qty{0.633}{mm}.
:::

At the plane of the mirror the two paths are equal, so we expect a bright fringe there, but Lloyd found a dark one. The reason is the reflection: near grazing incidence the reflection coefficient $r_\mathrm{s}$ goes to $-1$ (@sec:frs-coefficients), so the reflected field is turned over. S′ then acts as a source half a turn out of step with S. Light with p-polarization behaves the same way here, because its two reference arrows point in nearly opposite directions at grazing incidence. So the phase difference at the height $y$ is
$$ \delta = \frac{2\pi\,(2h)\,y}{\lambda L} + \pi , $$
and the fringes are dark at $y = 0$, $\lambda L/(2h)$, $2\lambda L/(2h)$ and so on. For $h = \qty{0.50}{mm}$, $L = \qty{1.0}{m}$ and red light of \qty{632.8}{nm}, the dark fringes are at $y = 0$, 0.633 and \qty{1.27}{mm}. Lloyd's dark fringe shows the half turn of a reflection directly, and @sec:ifr-films uses the same half turn for thin films.

## Young's measurement of the wavelength

How could anyone measure a length of half a micrometre in 1801? Young did not use slits for this. In his Bakerian Lecture of 1801 he took Newton's measurements of the colours of thin layers of air between two glasses [@young1802]. Newton had found how thick the layer was where each colour was brightest. Young read these thicknesses as interference, and from them he computed the length of an undulation of each colour.

@sec:ifr-films finds that the first bright ring of a colour lies where the air is a quarter of its wavelength thick. Newton gave $1/178000$ inch for the thickness of the air at the brightest part of the first ring [@newton1704]. Four times this is $1/44500$ inch, or \qty{571}{nm}. Young's table gives 0.0000227 inch for yellow, which is \qty{577}{nm}. His red is \qty{650}{nm}, his green \qty{536}{nm} and his violet \qty{442}{nm}. The two ends of his table, which he called the extreme red and the extreme violet, are at 676 and \qty{424}{nm}.

@fig:ifr-young-table puts Young's numbers on the modern curve of the sensitivity of the eye. At \qty{424.2}{nm} the eye has 0.7 percent of its peak sensitivity, and at \qty{675.6}{nm} it has 2.2 percent. So Young's extremes lie where the eye can barely see the colour. With two glasses and a ruler, Newton and Young had found the lengths of light waves, close to the values of today.

::: figure fig:ifr-young-table {fig=e3-07-young-table width=1}
Young's wavelengths of 1802 against the sensitivity of the eye. The curve is the luminous efficiency $V(\lambda)$ of the CIE standard observer, from the data set `cie-vlambda`. The dots are the 15 lengths of Young's table, converted from inches to nanometres, with his named colours. The dotted lines mark his two extremes, 424.2 and \qty{675.6}{nm}.
:::

::: check chk:ifr-young
1. Two slits $\qty{0.50}{mm}$ apart are lit by green light of \qty{532}{nm}. Find the spacing of the fringes on a screen \qty{1.5}{m} away.
2. You move the two slits closer together. Do the fringes move closer together or farther apart?
3. In white light, what is the colour of the central fringe, and which colour lies on the inner edge of the first bright fringe?
4. The two paths in Lloyd's mirror are equal at the plane of the mirror. Why is the fringe there dark?
5. Convert Young's violet, 0.0000174 inch, to nanometres.
:::
